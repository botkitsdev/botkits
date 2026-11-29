---
name: botkits-thumbnail-maker
description: >-
  Use this when you need to make or revise a YouTube thumbnail. It picks
  a composition, writes a tool-agnostic prompt, and renders 1280×720 with
  the first available image tool, plus one thumbnail (or an A/B pair only
  when Made for kids is no) and a pass/fail check. Text is 2 or 3 big
  words, never a "NO ___?" question.
license: MIT
---
# YouTube thumbnail maker

Make the thumbnail image for one YouTube video. Pick a composition first, then write a prompt any image tool can follow, then render at 1280×720. This skill makes the picture. It does not write the title. For titles and concepts, use [botkits-youtube-title-thumbnail-set](../botkits-youtube-title-thumbnail-set/).

## 1. Ask for the inputs

| Input | Default | Notes |
| --- | --- | --- |
| Topic, one sentence | none, ask | What the video is about |
| Promise | none, ask | The one thing the viewer gets, and that the video actually shows |
| Thumbnail concept | none | If a concept already exists from `botkits-youtube-title-thumbnail-set`, use it |
| On-image words | none | 2 or 3 words. Draft them in step 4 if the user has not set them |
| Brand lock | none | Fill the lock in step 2, or load a lock the bot already keeps for this channel |
| Proof in the video | none | A face, object, or result that is really on screen |

If the promise is unclear, stop and ask. Do not invent a hook the video does not deliver.

## 2. Fill the brand lock

The skill ships with no channel brand. Each bot fills this lock once per channel and reuses it. Keep it next to the channel's other notes, not inside this skill folder.

```md
# Brand lock
Channel:
Palette: background, accent, type (hex)
Type style: (for example, bold sans, no script, no outline)
Focal subject: who or what must appear, and what must stay consistent
Mood: (for example, calm, bright, high-energy)
Logo: yes or no, max size, placement (never in the timestamp zone)
Words we always use:
Words we never use:
Made for kids: yes or no
Other hard limits:
```

If any field is empty and it would change the picture, ask once, then continue with what you have. Do not borrow another channel's colours, face, or mascot. If Made for kids is empty or missing after that ask, make one thumbnail and do not run an A/B test. Make an A/B pair only when Made for kids is no.

## 3. Pick a composition

Make an A/B pair of patterns only when Made for kids is no. If the field is yes, empty, or missing, pick one pattern only. Pick from the list below. Name the pattern in the prompt and in the return file. Do not start from a vague "make a good thumbnail" request.

**Unlikely setup.** A familiar object or action sits in a situation that looks like it should not work. Use when the video shows a surprising feat or result.

**About to meet.** Two opposing things head toward each other, and the outcome is off the frame. Use when the video shows what happens when they meet.

**Type lockup.** The 2 or 3 words are the main design. One word is heavier, or a shape cuts through it. Use when a short label is the hook and the picture supports it.

**Hidden answer.** Blur, crop, or cover the one detail the eye wants, so the viewer cannot be sure yet. Use only when the video reveals that detail early.

**Mid-change.** The subject is in the middle of a change. Before and after are both readable in one frame. Use when the video is a process or a transformation.

**Two sides.** One face or figure in front, and two compared worlds (or two people) beside or behind it. Use for comparisons, guests, or two-path stories.

**One against many.** A single figure set against a crowd or a mass. Use when the video is about an underdog, a test, or a standout case.

**Detail callout.** A wide scene, plus a ring or inset on the one detail that matters. Use when the wide shot is too busy and one small thing is the point.

If a ready concept already names a picture, map it to the closest pattern. Do not force a pattern that fights the footage.

## 4. Write the on-image text

Write exactly 2 or 3 big words. Count them. That is the only on-image text.

Rules:

- Two words or three words. Not one. Not four or more. A hyphenated pair counts as two words.
- The words add something the title does not already say. If they only repeat the title, rewrite them.
- No sentence. No subtitle. No hashtag. No emoji unless the brand lock already uses it.
- Never a question of the form "NO ___?" and never a close variant ("NO ___", "NO MORE ___?"). This shape is banned even if it is short enough.
- Other short questions are allowed only if they are 2 or 3 words, true to the video, and not that banned shape.
- The words must be true to the promise.

## 5. Lay out the frame

Work at **1280×720**, 16:9, horizontal. YouTube's Help page on custom thumbnails (checked 29 Nov 2026) also accepts larger 16:9 files, with a minimum width of 640 px. This skill still ships 1280×720 so the phone check and the timestamp zone stay easy to measure. Source: [Add custom thumbnails on YouTube](https://support.google.com/youtube/answer/72431).

Layout rules:

- One focal subject. One background. The eye should land on the subject first, then the words.
- High contrast: light on dark or dark on light. The subject and the words must still read in grayscale.
- Word height: each letter is at least 80 px tall on the 1280×720 canvas (about one ninth of the frame height), so the words still read when the image is shown at 320×180.
- Keep a 48 px margin on all four edges, because some surfaces crop slightly.
- **Timestamp zone:** leave the bottom-right rectangle empty. On a 1280×720 canvas that is x=1024 to 1280 and y=590 to 720 (256×130 px). No text, no face, no logo, no ring in that corner. YouTube places the duration badge there.

## 6. Write the prompt spec

Fill this spec before you call any image tool. The spec is the source of truth. The tool only renders it.

```text
Canvas: 1280x720, 16:9, horizontal
Pattern: <pattern name>
Focal subject: <one subject, what we see, expression or pose>
Background: <place or surface, keep it simple>
Light and contrast: <where the light comes from, what is light, what is dark>
On-image text (exact): "<WORD> <WORD>" or "<WORD> <WORD> <WORD>"
Text placement: <region, not the timestamp zone>
Text style: <from the brand lock; large, high contrast>
Brand lock: <palette, type style, mood, logo rule>
Must include: <proof that is really in the video>
Must not include: extra people or objects, tiny type, watermarks, subtitles, the timestamp zone used, a "NO ___?" question, anything the brand lock bans
```

Do not paste tool-specific flags into the spec. Adapt the spec to the tool's input shape only when you call it.

## 7. Choose the image tool

Check in this order. Use the first one that is actually available in this session. Write its name in the return file.

1. The bot's own image tool (the image generator this agent already has).
2. ChatGPT Images in the signed-in browser (Create image, or the newest model the Images UI lists).
3. Codex image generation.
4. The Gemini API or the Gemini CLI.
5. The Grok / xAI image API.
6. Any connected image MCP (an image-generation connector already available to the bot).

If none of these are available, stop and tell the user which ones you looked for. Do not invent pixels and do not download a random image to stand in for a render.

Use each tool's normal, signed-in path. Do not scrape cookies. Do not lift API keys from files.

The method above does not change with the tool. Only the call does.

## 8. Render A and B

Make an A/B pair only when Made for kids is no. Read this from the brand lock, or from the YouTube setting if the user has already set it. If the field is yes, empty, or missing, render one thumbnail, not an A/B pair. Ask once if the field is empty. After that ask, an empty or missing field still means one thumbnail and no test. A test on a kids video can risk a ban. Skipping a test on a standard video only loses one comparison.

YouTube Studio's Test and compare is not available for made-for-kids videos, and kids channels do not swap thumbnails after publish. When you render one thumbnail, pick one pattern from step 3. Export one 1280×720 file. After the video is live, read the 7-day result in YouTube Studio once. Do not invent a target. Do not run a thumbnail test or prepare a swap.

When Made for kids is no, render two variants.

- A and B must use different patterns from step 3. A recolour, a crop, or a font swap of the same layout is not a second variant.
- Both keep the same promise and the same brand lock.
- Both follow the 2 or 3 word rule. The words may change if they still tell the truth.
- Export both as 1280×720 PNG or JPG.
- Record which generator produced each file.

After each render, read the words on the image and compare them to the planned words from step 4 (or the words in the prompt spec). If the tool garbles, misspells, drops, or adds letters, do not ship that file. Re-render the same prompt with no on-image text. Keep the subject, pattern, and brand lock. Then add the planned words in code, for example with Pillow, ImageMagick, or HTML-to-PNG. Use a bold font and a high-contrast stroke or shadow so the words still read in grayscale. Place them per the prompt spec, and keep the bottom-right timestamp zone empty. Then run the pass/fail check in step 9 again. Record that the words were added in code.

If Made for kids is no, after the video is live, compare click-through rate for A and B in YouTube Studio. Do not invent a target. Keep the winner. If both sit below the channel's usual rate for this type of video, try a third pattern rather than tweaking colour only.

## 9. Pass / fail check

Shrink each image to 320×180 (the size of a thumb on a phone) and also view it in grayscale. Then mark every line. If any line is fail, do not ship that image. Fix it and run the list again.

| Check | Pass | Fail |
| --- | --- | --- |
| Size and ratio | 1280×720, 16:9 | Any other size or ratio |
| Word count | Exactly 2 or 3 words | 0, 1, or 4+ words |
| Words match | Words on the image match the planned words exactly | Garbled, misspelled, missing, or extra letters |
| Banned question | No "NO ___?" shape | That shape, or a close variant |
| Focus | One clear subject | Two competing subjects, or a busy jumble |
| Contrast | Subject and words read in grayscale at 320×180 | They disappear or merge |
| Timestamp zone | The 256×130 bottom-right corner is empty | Text, face, logo, or ring in that corner |
| Phone read | Words are readable at 320×180 from arm's length | You have to zoom or guess |
| Brand lock | Palette, subject, and banned words are honoured | A lock field is broken |
| Promise | The picture is true to the video | It teases something the video does not show |
| Generator | The tool used is named | The tool is missing or guessed |
| A/B | Made for kids is no: A and B use different patterns. Made for kids is yes, empty, or missing: exactly one thumbnail | Made for kids is no: the same layout in a new coat. Made for kids is yes, empty, or missing: an A/B pair was made |

## 10. Return

Return, in this order:

1. The promise line.
2. The brand lock you used (or a note that it is still empty), including made for kids: yes, no, or empty.
3. If Made for kids is no: variant A (pattern, exact words, file path, generator, and whether the words were added in code). Otherwise the one thumbnail with those same fields.
4. If Made for kids is no: variant B with the same fields. Skip this line when the field is yes, empty, or missing.
5. The pass/fail table for each image.
6. If Made for kids is no, the one you recommend to upload first, in one line. Otherwise, say that this is the single thumbnail.
7. If Made for kids is no, a reminder to compare click-through rate for A and B in YouTube Studio after publish, and not to invent a target. Otherwise, a reminder to read the 7-day result once, and not to run a thumbnail test or swap the image.

## Limits

- It does not upload to YouTube, set a title, or write a description.
- It does not put one channel's brand in the skill. The bot fills the brand lock.
- It does not generate a full video, a Short, or a 9:16 cover. This is a 16:9 video thumbnail.
- A passing image does not rescue a video that breaks its own promise.
