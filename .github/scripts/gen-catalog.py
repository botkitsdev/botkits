#!/usr/bin/env python3
"""Generate catalog.json and llms.txt from skills/**/SKILL.md and bots/*/PACK.md.

Usage:
  python3 .github/scripts/gen-catalog.py --write   # rewrite both files
  python3 .github/scripts/gen-catalog.py --check   # fail if either file is stale

Standard library only. Output is deterministic (sorted, no timestamps).
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPO = "botkitsdev/botkits"
BLOB = "https://github.com/%s/blob/main/" % REPO
PREMIUM_URL = "https://botkits.dev/premium"
INSTALL = "/plugin marketplace add %s" % REPO
SCHEMA_VERSION = "1.0"

CATEGORY_NAMES = {
    "ads": "Ads", "bots": "Bots", "design": "Design", "engineering": "Engineering",
    "images": "Images", "publishing": "Publishing", "seo": "SEO", "video": "Video",
    "writing": "Writing", "youtube": "YouTube",
}

# Tool keyword -> canonical requirement name. Scanned in compatibility, description
# and the README "Tool requirements" line for the skill.
REQUIRE_PATTERNS = [
    (r"\bGrok Bot\b", "Grok Bot"),
    (r"\bPython 3", "Python 3"),
    (r"\byt-dlp\b", "yt-dlp"),
    (r"\bffmpeg\b", "ffmpeg"),
    (r"\bffprobe\b", "ffprobe"),
    (r"\bPillow\b", "Pillow"),
    (r"\bnumpy\b", "numpy"),
    (r"\bOpenCV\b|opencv", "OpenCV"),
    (r"scikit-image", "scikit-image"),
    (r"\bsoundfile\b", "soundfile"),
    (r"kokoro-onnx", "kokoro-onnx"),
    (r"\bNode\b", "Node.js"),
    (r"\bPlaywright\b", "Playwright"),
    (r"three\.js", "three.js"),
    (r"pstack", "pstack"),
    (r"signed-in (ChatGPT|browser)|browser (it can drive|control)", "signed-in browser"),
    (r"image model|image tool", "image model"),
    (r"cloud agents?", "cloud agent"),
]


def parse_frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n?(.*)$", text, re.S)
    if not m:
        return {}, text
    raw, body = m.group(1), m.group(2)
    data, key, buf, mode = {}, None, [], None

    def flush():
        if key is None:
            return
        if mode == "list":
            data[key] = [b for b in buf if b]
        else:
            data[key] = " ".join(b.strip() for b in buf if b.strip()).strip()

    for line in raw.split("\n"):
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km and not line.startswith(" "):
            flush()
            key, val = km.group(1), km.group(2).strip()
            buf, mode = [], None
            if val in (">-", ">", "|", "|-"):
                mode = "block"
            elif val == "":
                mode = "list"
            else:
                buf = [val.strip("'\"")]
        elif key is not None:
            lm = re.match(r"^\s*-\s+(.*)$", line)
            if mode == "list" and lm:
                buf.append(lm.group(1).strip())
            else:
                buf.append(line)
    flush()
    return data, body


def clean(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s.rstrip(" .;:,")


def sentences(text):
    text = re.sub(r"^Needs Grok Bot\.\s*", "", text.strip())
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+(?=[A-Z\"(])", text) if p.strip()]


def sections(body):
    out, cur = {}, None
    for line in body.split("\n"):
        h = re.match(r"^##\s+(?:\d+\.\s*)?(.*)$", line)
        if h:
            cur = h.group(1).strip().lower()
            out.setdefault(cur, [])
        elif cur is not None:
            out[cur].append(line)
    return out


def items_from(lines, limit=8):
    """Bullets, numbered items or first table column."""
    res = []
    for line in lines:
        b = re.match(r"^\s*(?:[-*]|\d+\.)\s+(.*)$", line)
        t = re.match(r"^\|\s*([^|]+?)\s*\|", line)
        if b:
            txt = b.group(1)
            bold = re.match(r"^\*\*(.+?)\*\*", txt)
            txt = bold.group(1) if bold else re.split(r"(?<=[.!?:])\s", txt)[0]
            res.append(clean(txt))
        elif t and not re.match(r"^[-: ]+$", t.group(1)) and t.group(1).strip().lower() not in ("input", "field", "inputs", "output", "item", "what", "step", "file"):
            res.append(clean(t.group(1)))
    seen, outl = set(), []
    for r in res:
        if r and 12 <= len(r) <= 120 and r.lower() not in seen:
            seen.add(r.lower())
            outl.append(r)
    return outl[:limit]


def pick_section(secs, keys):
    for name, lines in secs.items():
        if any(name == k or name.startswith(k) for k in keys):
            it = items_from(lines)
            if it:
                return it
    return []


def triggers_for(fm, body):
    desc = fm.get("description", "")
    trig = []
    for q in re.findall(r'Say\s+((?:"[^"]+",?\s*)+)', desc + " " + body[:3000]):
        trig += re.findall(r'"([^"]+)"', q)
    for s in sentences(desc):
        if re.match(r"^(Needs Grok Bot\.\s*)?(Also )?(Use|Run|Read|Trigger)", s, re.I) or re.match(r"^(Use|Also use)", s):
            s = re.sub(r"^Needs Grok Bot\.\s*", "", s)
            if not s.lower().startswith("say "):
                trig.append(clean(s))
    if not trig:
        trig = [clean(sentences(desc)[0])] if desc else []
    seen, out = set(), []
    for t in trig:
        t = clean(t)
        if t and t.lower() not in seen:
            seen.add(t.lower())
            out.append(t)
    return out[:6]


def inputs_for(fm, secs):
    got = pick_section(secs, ["inputs", "ask for the inputs", "inputs to ask for", "input", "what to ask", "ask"])
    return got or ["A short task brief from the user"]


def outputs_for(fm, secs):
    got = pick_section(secs, ["output", "outputs", "deliverables", "report", "what you get", "what the page shows"])
    if got:
        return got
    for s in sentences(fm.get("description", "")):
        if re.match(r"^(Also )?use\b", s, re.I):
            continue
        if re.search(r"\b(returns?|writes?|produces?|outputs?|makes?|builds?|gives?|turns)\b", s, re.I):
            return [clean(s)]
    return ["Guidance applied to the task in chat"]


def readme_tool_lines():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"## Tool requirements\n(.*?)\n## ", text, re.S)
    return m.group(1).split("\n") if m else []


def premium_slugs():
    slugs = set()
    guard = (ROOT / ".github/scripts/paid-guard.sh").read_text(encoding="utf-8")
    slugs.update(re.findall(r"skills/[a-z]+/(botkits-[a-z0-9-]+)", guard))
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    m = re.search(r"## Premium\n(.*?)\n## ", readme, re.S)
    if m:
        slugs.update(re.findall(r"\(skills/[a-z]+/(botkits-[a-z0-9-]+)/?\)", m.group(1)))
    return slugs


def requires_for(slug, fm, tool_lines):
    hay = " ".join([fm.get("compatibility", ""), fm.get("description", "")])
    hay += " " + " ".join(l for l in tool_lines if ("`%s`" % slug) in l)
    found = []
    for pat, name in REQUIRE_PATTERNS:
        if re.search(pat, hay) and name not in found:
            found.append(name)
    return found


def title_of(body, slug):
    m = re.search(r"^#\s+(.+)$", body, re.M)
    return clean(m.group(1)) if m else slug


def short(desc):
    s = sentences(desc)
    first = s[0] if s else desc
    return clean(first) + "."


def build():
    tool_lines = readme_tool_lines()
    prem = premium_slugs()
    skills = []
    for p in sorted(ROOT.glob("skills/*/*/SKILL.md")):
        fm, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        slug = fm.get("name") or p.parent.name
        cat = p.parent.parent.name
        secs = sections(body)
        skills.append({
            "id": slug,
            "name": title_of(body, slug),
            "category": cat,
            "description": clean(fm.get("description", "")) + ".",
            "triggers": triggers_for(fm, body),
            "inputs": inputs_for(fm, secs),
            "outputs": outputs_for(fm, secs),
            "requires": requires_for(slug, fm, tool_lines),
            "tier": "free-with-premium-upgrade" if slug in prem else "free",
            "path": p.relative_to(ROOT).as_posix(),
        })
    packs = []
    for p in sorted(ROOT.glob("bots/*/PACK.md")):
        fm, body = parse_frontmatter(p.read_text(encoding="utf-8"))
        slug = fm.get("name") or p.parent.name
        packs.append({
            "id": slug,
            "name": title_of(body, slug),
            "description": clean(fm.get("description", "")) + ".",
            "skills": sorted(fm.get("skills", []) if isinstance(fm.get("skills"), list) else []),
            "tier": "free-with-premium-upgrade" if slug in prem or slug == "botkits-kdp-publisher" and "botkits-kdp-book" in prem else "free",
            "path": p.relative_to(ROOT).as_posix(),
        })
    catalog = {
        "schema_version": SCHEMA_VERSION,
        "name": "BotKits",
        "owner": "Dani Acosta",
        "homepage": "https://botkits.dev",
        "repository": "https://github.com/%s" % REPO,
        "license": "MIT",
        "generated_from": "skills/*/*/SKILL.md, bots/*/PACK.md (.github/scripts/gen-catalog.py)",
        "marketplace_install": INSTALL,
        "premium_url": PREMIUM_URL,
        "skill_count": len(skills),
        "pack_count": len(packs),
        "skills": skills,
        "packs": packs,
    }
    return catalog


def render_llms(c):
    L = ["# BotKits", "",
         "> Free, MIT-licensed SKILL.md skills by Dani Acosta for any agent that supports the Agent Skills format. %d skills in %d categories, plus %d bot packs." % (
             c["skill_count"], len({s["category"] for s in c["skills"]}), c["pack_count"]), "",
         "Install all skills in Claude Code with one command: `%s`. Each skill is one plain Markdown file. Nothing posts or spends without the owner's approval." % c["marketplace_install"], "",
         "- [catalog.json](%scatalog.json): machine-readable index (id, triggers, inputs, outputs, requires, tier)" % BLOB,
         "- [README](%sREADME.md): overview, tool requirements and credits" % BLOB,
         "- [BotKits Premium](%s): tested, ready-to-run kits for some free skills" % c["premium_url"], ""]
    by = {}
    for s in c["skills"]:
        by.setdefault(s["category"], []).append(s)
    for cat in sorted(by):
        L.append("## %s" % CATEGORY_NAMES.get(cat, cat.title()))
        L.append("")
        for s in sorted(by[cat], key=lambda x: x["id"]):
            L.append("- [%s](%s%s): %s" % (s["id"], BLOB, s["path"], short(s["description"])))
        L.append("")
    L.append("## Bot packs")
    L.append("")
    for p in c["packs"]:
        L.append("- [%s](%s%s): %s" % (p["id"], BLOB, p["path"], short(p["description"])))
    L.append("")
    return "\n".join(L)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    c = build()
    want = {
        ROOT / "catalog.json": json.dumps(c, indent=2, ensure_ascii=False) + "\n",
        ROOT / "llms.txt": render_llms(c),
    }
    if mode == "--write":
        for path, text in want.items():
            path.write_text(text, encoding="utf-8")
        print("Catalog: wrote %d skills, %d packs." % (c["skill_count"], c["pack_count"]))
        return 0
    if mode != "--check":
        print(__doc__)
        return 2
    stale = [p.name for p, t in want.items() if not p.exists() or p.read_text(encoding="utf-8") != t]
    if stale:
        print("Catalog: stale %s. Run: python3 .github/scripts/gen-catalog.py --write" % ", ".join(stale))
        return 1
    print("Catalog: clean (%d skills, %d packs)." % (c["skill_count"], c["pack_count"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
