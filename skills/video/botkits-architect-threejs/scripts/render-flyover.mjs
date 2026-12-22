#!/usr/bin/env node
// Deterministic headless QA still + flyover MP4 renderer for Three.js architectural scenes.
// Usage:
//   node render-flyover.mjs <page_url> <out_dir> --qa [--width 1600] [--height 1000] [--gpu]
//   node render-flyover.mjs <page_url> <out_dir> --flyover [--fps 30] [--width 1920] [--height 1080] [--workers 3] [--gpu]
//
// Requires: Node 18+, Playwright Chromium (npm i playwright && npx playwright install chromium), and ffmpeg.

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import process from "node:process";

let chromium;
try {
  ({ chromium } = await import("playwright"));
} catch {
  console.error("Missing playwright. Install with: npm i playwright && npx playwright install chromium");
  process.exit(1);
}

function parseArgs(argv) {
  const args = argv.slice(2);
  if (args.length < 2 || args.includes("--help") || args.includes("-h")) {
    console.log("Usage:");
    console.log("  node render-flyover.mjs <page_url> <out_dir> --qa [--width 1600] [--height 1000] [--gpu]");
    console.log("  node render-flyover.mjs <page_url> <out_dir> --flyover [--fps 30] [--width 1920] [--height 1080] [--workers 3] [--gpu]");
    process.exit(args.length < 2 ? 1 : 0);
  }
  const opts = {
    url: args[0],
    outDir: args[1],
    mode: "qa",
    fps: 30,
    width: null,
    height: null,
    workers: 3,
    gpu: false
  };
  for (let i = 2; i < args.length; i++) {
    const a = args[i];
    if (a === "--qa") opts.mode = "qa";
    else if (a === "--flyover") opts.mode = "flyover";
    else if (a === "--gpu") opts.gpu = true;
    else if (a === "--fps") opts.fps = Number(args[++i]);
    else if (a === "--width") opts.width = Number(args[++i]);
    else if (a === "--height") opts.height = Number(args[++i]);
    else if (a === "--workers") opts.workers = Number(args[++i]);
    else {
      console.error("Unknown option:", a);
      process.exit(1);
    }
  }
  opts.width = opts.width ?? (opts.mode === "qa" ? 1600 : 1920);
  opts.height = opts.height ?? (opts.mode === "qa" ? 1000 : 1080);
  return opts;
}

function launchArgs(useGpu) {
  return useGpu
    ? ["--ignore-gpu-blocklist", "--enable-webgl"]
    : ["--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist"];
}

async function openPage(opts) {
  const browser = await chromium.launch({ args: launchArgs(opts.gpu) });
  const page = await browser.newPage({ viewport: { width: opts.width, height: opts.height } });
  const errors = [];
  page.on("pageerror", (e) => {
    errors.push(e.message);
    console.error("pageerror:", e.message);
  });
  await page.goto(opts.url, { waitUntil: "domcontentloaded", timeout: 120000 });
  await page.waitForFunction("window.ready === true", null, { timeout: 120000 });
  return { browser, page, errors };
}

async function runQa(opts) {
  const qaDir = path.join(opts.outDir, "qa");
  fs.mkdirSync(qaDir, { recursive: true });
  const { browser, page, errors } = await openPage(opts);

  const views = await page.evaluate(() =>
    Array.isArray(window.QA_VIEWS) && window.QA_VIEWS.length
      ? window.QA_VIEWS
      : ["plan-top", "hero-front", "hero-rear", "side-elevation", "entry-eye", "interior-main"]
  );

  for (const view of views) {
    await page.evaluate(async (v) => {
      if (typeof window.renderView !== "function") {
        throw new Error("window.renderView(name) is not defined");
      }
      window.renderView(v);
      await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
    }, view);
    const outPath = path.join(qaDir, `${view}.png`);
    await page.screenshot({ path: outPath, type: "png" });
    console.log("QA still:", outPath);
  }

  const clearance = await page.evaluate(() =>
    typeof window.checkCameraClearance === "function" ? window.checkCameraClearance() : null
  );
  if (clearance) {
    console.log("Camera clearance:", JSON.stringify(clearance));
  }

  await browser.close();
  if (errors.length) {
    console.error(`QA finished with ${errors.length} page error(s).`);
    process.exit(1);
  }
  console.log(`QA complete: ${views.length} stills saved in ${qaDir}`);
}

async function runFlyover(opts) {
  const framesDir = path.join(opts.outDir, "frames");
  fs.mkdirSync(framesDir, { recursive: true });

  const probe = await openPage(opts);
  const duration = await probe.page.evaluate(() => Number(window.FLYOVER_DURATION || 20));
  await probe.browser.close();

  const totalFrames = Math.max(1, Math.round(duration * opts.fps));
  const workerCount = Math.max(1, Math.min(opts.workers, totalFrames));
  const chunk = Math.ceil(totalFrames / workerCount);
  const t0 = Date.now();

  console.log(`Rendering ${totalFrames} frames (${duration}s @ ${opts.fps} fps, ${opts.width}x${opts.height}) with ${workerCount} worker(s)...`);

  await Promise.all(
    Array.from({ length: workerCount }, async (_, w) => {
      const start = w * chunk;
      const end = Math.min(totalFrames, (w + 1) * chunk);
      if (start >= end) return;
      const { browser, page, errors } = await openPage(opts);
      for (let f = start; f < end; f++) {
        const t = f / opts.fps;
        await page.evaluate(async (sec) => {
          if (typeof window.renderAt !== "function") {
            throw new Error("window.renderAt(t) is not defined");
          }
          window.renderAt(sec);
          await new Promise((r) => requestAnimationFrame(r));
        }, t);
        const frameFile = path.join(framesDir, `f${String(f).padStart(5, "0")}.jpg`);
        await page.screenshot({ path: frameFile, type: "jpeg", quality: 95 });
      }
      await browser.close();
      if (errors.length) {
        throw new Error(`Worker ${w} had ${errors.length} page error(s): ${errors[0]}`);
      }
    })
  );

  const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
  console.log(`Captured ${totalFrames} frames in ${elapsed}s. Encoding MP4...`);

  const mp4Path = path.join(opts.outDir, "flyover.mp4");
  execFileSync(
    "ffmpeg",
    [
      "-y",
      "-loglevel", "error",
      "-framerate", String(opts.fps),
      "-i", path.join(framesDir, "f%05d.jpg"),
      "-c:v", "libx264",
      "-pix_fmt", "yuv420p",
      "-crf", "17",
      "-preset", "medium",
      "-movflags", "+faststart",
      mp4Path
    ],
    { stdio: "inherit" }
  );
  console.log(`Flyover MP4 ready: ${mp4Path} (${duration}s, ${opts.width}x${opts.height}, ${opts.fps} fps)`);
}

const opts = parseArgs(process.argv);
if (opts.mode === "flyover") {
  await runFlyover(opts);
} else {
  await runQa(opts);
}
