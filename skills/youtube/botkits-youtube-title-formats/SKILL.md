---
name: botkits-youtube-title-formats
description: >-
  Use when writing, rewriting or testing a YouTube title: pick a format
  family, draft several original titles, then gate them against YouTube
  Help (accuracy, length, searchable vs intriguing) and, when the channel
  is eligible, Studio A/B tests scored by watch time.
license: MIT
---
# YouTube title formats

Write the title for one video from a format family, then check it against YouTube's own rules. A format is a reusable promise shape. It is not a line to copy.

## Scope

This skill is for ordinary videos, not made-for-kids videos. For a made-for-kids video, write a plain, accurate, searchable title only. Do not use curiosity-gap or warning formats. YouTube also blocks Studio A/B tests on made-for-kids videos.

## When to use

- Before you write the script, so the opening can match the title.
- When a working title is vague or too close to another channel's title.
- After a channel or niche scan finds a title shape that wins in the lane.
- To prepare 2 or 3 title options for a Studio A/B test.

To pick the title and thumbnail as a scored pair, hand the shortlist to [botkits-youtube-title-thumbnail-set](../botkits-youtube-title-thumbnail-set/). To make the thumbnail image, use [botkits-thumbnail-maker](../botkits-thumbnail-maker/). To find title shapes that already win on a channel, use [botkits-youtube-channel-analysis](../botkits-youtube-channel-analysis/).

## Step 1. Promise line

Write one line: "After this video the viewer knows or can do ___." Take it from the script or the plan, not from a wish. Every title must be true to this line in the first third of the video, or in the first seconds of a Short.

## Step 2. Pick the lane

YouTube Help describes two title types:

- Searchable: the title clearly outlines what to expect, for viewers already searching.
- Intriguing: the title sparks curiosity for viewers who were not looking for this topic.

Pick one primary lane. A search title stays close to the real query. A browse title may use a format family below. Do not mix a vague tease with a keyword list.

Source: [Thumbnail & title tips](https://support.google.com/youtube/answer/12340300).

## Step 3. Pick 2 or 3 families

Choose families that fit the promise. Skip a family if the video cannot deliver it.

| Family | What the title promises | Example shape (write your own words) |
| --- | --- | --- |
| Unexplained change | A familiar place, group or topic has changed. The title does not name the change. | "Something odd is going on in [place the viewer already knows]" |
| Honest trade | The method is hard or dull, and the result is still worth the effort. Or a short, exact time in exchange for a clear skill. | "It is hard. It still gets you [result]." / "Give me [short time] and you will be able to [skill]." |
| Timed test | A deadline or a fixed period, then the real result. | "I gave myself [deadline] to [goal]." / "I tried [thing] for [period]. Here is what happened." |
| Hindsight | An experienced person starts again, or names what they wish they knew before a milestone. | "How I would [goal] if I had to start again." / "[N] things I wish I knew before [milestone]." |
| Pre-decision warning | The viewer is about to buy, start or continue a habit. The video actually helps them decide. | "Do not buy [product] until you see this." / "Stop [habit]. Do this instead." |
| Full verdict | A ranking, a complete test or a head-to-head the video really finishes. | "Every [category] ranked from worst to best." / "I tested every [category]." |
| Hidden system | The real mechanism, cost or reason behind a familiar thing, when the video shows it. | "How [known company] actually makes money." / "The real reason [familiar event] happens." |
| Shift or end | A real change in a tool, rule or scene the viewer already follows. | "[Tool] just changed [topic]." / "The end of [familiar thing]." |

These shapes are starting points. After you log published titles and their Studio click-through rates on this channel, prefer families that already win there.

## Step 4. Draft 6 to 10 original titles

Write them from your own head. Spread them across the families you picked, plus one plain searchable title.

Rules:

- True. The video shows it early. Strike a title that promises a beat the video buries or never has.
- Specific. One concrete noun or number beats a general word. Do not use a number you cannot open and cite.
- Hard limit: 100 characters, and no invalid characters ([Edit video settings](https://support.google.com/youtube/answer/57404)).
- Short, with the most important words near the beginning. Viewers may only see part of the title ([Thumbnail & title tips](https://support.google.com/youtube/answer/12340300)). Check the cut in Studio. Do not invent an "ideal" character count.
- Limit ALL CAPS and emoji. YouTube also warns against loud titles that use ALL CAPS or "!!!!!" ([Performance FAQ](https://support.google.com/youtube/answer/141805)).
- Never copy another channel's title, or a light rewording of one.

## Step 5. Delivery and policy gate

All must pass:

1. Accuracy. YouTube Help: "Make sure your title accurately represents the video. If not, viewers may stop watching, which can impact discoverability." ([Thumbnail & title tips](https://support.google.com/youtube/answer/12340300))
2. No malicious clickbait. YouTube's spam policy bars "maliciously misleading titles, thumbnails, descriptions, or imagery to trick users into clicking on a video that does not deliver what was promised." ([Spam policy](https://support.google.com/youtube/answer/2801973))
3. The opening matches the title and the thumbnail. The MrBeast production memo states that the title and thumbnail set the viewer's expectations, and the start of the video must meet them ([PDF](https://sambharia.com/assets/mrbeast-production-memo.pdf)).
4. The thumbnail adds a fact the title does not already say. If it only repeats the title, rewrite one of them (same idea as [botkits-thumbnail-maker](../botkits-thumbnail-maker/) and Autonolab's packaging guide).
5. High-risk wording. Drop or rewrite titles that rely on "feels illegal", "they are lying to you", fake percentages, or a shock claim the video does not prove. These often fail the accuracy and spam tests.

## Step 6. Return a shortlist

Return:

1. The promise line and the lane (search or browse).
2. The families you used, and why the others do not fit.
3. The ranked titles, best first, each with character count and family.
4. The lead title, one spare, and one searchable alternate when the lead is a browse title.
5. One line on what the thumbnail must show so the pair is one promise.

Then write or revise the thumbnail with [botkits-thumbnail-maker](../botkits-thumbnail-maker/). You can also run [botkits-youtube-title-thumbnail-set](../botkits-youtube-title-thumbnail-set/) on the shortlist to score the pair.

## After upload

- For general audiences, read click-through rate on Home and Suggested in the first 24 hours, on videos with above-average impressions. For subscribers, read click-through rate in the Subscriptions feed in the first 24 hours. ([Thumbnail & title tips](https://support.google.com/youtube/answer/12340300))
- Changing a title or thumbnail can change how viewers interact with the video. YouTube's wording: "don't change what's working." ([Performance FAQ](https://support.google.com/youtube/answer/141805))

## Studio A/B tests (when eligible)

From [A/B test titles & thumbnails](https://support.google.com/youtube/answer/16391400), checked 29 Nov 2026:

- Test up to 3 titles, thumbnails, or title-and-thumbnail pairs.
- Desktop YouTube Studio only. The channel needs advanced features.
- Not available for Shorts, scheduled lives, or Premieres until the Premiere ends. Not available for made-for-kids, mature-audience, or private videos.
- The test should finish within two weeks. YouTube shows the option with the highest watch time to everyone. If there is no clear winner, the first option you uploaded stays.
- YouTube chooses the winner by watch time, not click-through rate. Quote: "Great titles and thumbnails serve an important purpose beyond getting viewers to click. They help a viewer understand what the video is about so that they don't waste their time clicking on the wrong videos."
- Use options that differ in meaning, not tiny wording tweaks. YouTube says tests that are too similar can run longer and may not produce a winner.
- If you change the title or thumbnail during the test, the test stops.
- For a new upload, YouTube recommends testing older videos first, to reduce the impact on the channel's overall views. That is a risk tip, not a rank rule.

If the channel is not eligible, publish the lead title and use the spare only after you read the first-24-hour click-through rate in Studio.

## Optional: harvest families from a niche

Do this when you want evidence that a family works in this niche, not as a global law.

1. Run [botkits-youtube-channel-analysis](../botkits-youtube-channel-analysis/) on several channels in the lane.
2. Group outlier titles that share a structure (the family), not the same words.
3. A family is worth a test when several recent outliers, on different channels, use that structure.
4. Copy the structure of the promise. Never copy the title or the thumbnail.

One viral video is not a family. A format can also go stale. Re-check with current outliers.

## Never

- Invent a number, a sample size or an "ideal" title length.
- Promise in the title a part the video does not have.
- Use a format that needs a visual or a result you cannot produce.
- Name or paste another channel's title into the published metadata.
- Add a curiosity-gap or warning title to kids content.

## Inspired by (what each lacks, what this skill adds)

| source | gives | lacks | this skill adds |
| --- | --- | --- | --- |
| YouTube Help, "Thumbnail & title tips" ([page](https://support.google.com/youtube/answer/12340300)) | Be accurate. Be succinct. Put important words first. Limit ALL CAPS and emoji. Two title types: searchable and intriguing. Measure click-through rate on Home and Suggested, and in the Subscriptions feed, in the first 24 hours. | No format families. No draft steps. No A/B rules. | The family list, the draft steps, and the after-upload checks tied to this wording. |
| YouTube Help, "Edit video settings" ([page](https://support.google.com/youtube/answer/57404)) | Titles have a 100-character limit and cannot include invalid characters. | No writing method. | The hard cap in the draft rules, with a Studio cut check instead of a made-up ideal length. |
| YouTube Help, "A/B test titles & thumbnails" ([page](https://support.google.com/youtube/answer/16391400)) | Up to 3 options. Winner is watch time. Up to two weeks. Desktop and advanced features. Not for Shorts, made-for-kids, private, mature-audience, or unfinished Premieres. | No help on what to test. | When to use a test, and the rule to test meanings rather than tiny tweaks. |
| YouTube Help, "Spam policy" ([page](https://support.google.com/youtube/answer/2801973)) | Bars maliciously misleading titles and thumbnails that do not deliver what was promised. | No writing method. | The delivery gate and the high-risk wording list. |
| YouTube Help, "YouTube performance FAQ" ([page](https://support.google.com/youtube/answer/141805)) | Changing a title or thumbnail can change how viewers interact. "Don't change what's working." Avoid deceiving or loud titles. | No format method. | The after-upload change rule, quoted. |
| MrBeast production memo, "How to succeed in MrBeast production" ([PDF](https://sambharia.com/assets/mrbeast-production-memo.pdf)) | The title and thumbnail set expectations. The start of the video must meet them. More extreme packaging can raise clicks, when it is true. | Big-budget challenge videos. No official limits. No A/B rules. | The match-the-opening gate, plus official limits that keep "extreme" titles honest. |
| Autonolab, "YouTube packaging" ([article](https://blog.autonolab.com/blog/2025-07-06-the-packaging-doctrine-thumbnail-title-systems-used-by-viral-operators/)) | Title and thumbnail are one promise. Split the work between them. Test different meanings, not tiny visual tweaks. | No official character limit. No format families. Thin on title wording. | Format families for the title side, tied to YouTube's own caps and tests. |
| The existing title-and-thumbnail set workflow (10 titles, 3 concepts, a score table) | A pair-picking process and a truth rule. | Only ten generic shapes. No official A/B or character-limit cites. No way to harvest families from a niche. | The eight families, the harvest step, and the official gates. |
