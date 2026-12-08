---
name: botkits-youtube-search-catalog
description: >-
  Use when you plan, title or score a search-intent YouTube video on an adult
  channel. Use it when the viewer types a query and the title must match it,
  or when a day-7 view score would misread a slow start. Not for made-for-kids
  videos.
license: MIT
---
# YouTube search catalog

A search-intent video answers a query that a person types in YouTube or Google. The catalog is many short videos. Each one can earn a small, steady amount. Success is search traffic over time, not a viral spike.

This skill does not apply to made-for-kids videos.

## When to use this lane

Use this lane when all of these are true:

- The channel is an adult channel, not made for kids.
- A person types a question or task, then expects this video as the answer.
- The plan is a catalog of exact answers, not a browse or curiosity video.

If any box fails, stop. Use your browse-lane process for topics, angles, hooks and titles.

| Gate | Pass | Fail (use the browse lane) |
| --- | --- | --- |
| Channel | Adult channel | Made-for-kids channel or video |
| Intent | Viewer types the query | Viewer browses Home or Suggested |
| Title job | Match the query | Spark curiosity |
| Runtime plan | 2 to 4 minutes | A longer video in this lane |

Some channels have long formats, for example relaxing or sleep videos of several hours. A `lane=search` video on that channel lasts 2 to 4 minutes. The other formats keep their own lengths.

## Tag

Mark the idea card and the score row with `lane=search` and the query in viewer words. Other steps read this tag. They do not grade the title as a browse hook.

## Step 1. Find the query

Collect phrases from these sources only. Do not invent a query or a volume number.

1. YouTube autocomplete for a seed in this channel's topic.
2. YouTube Studio search terms on this channel, when Studio is available. If it is not, write "no Studio data".
3. Google Trends for the same phrase. Prefer a query that stays flat or rises.

| Gate | Pass | Fail |
| --- | --- | --- |
| Evidence | Autocomplete, Studio or Trends shows the phrase | We wrote the phrase from memory |
| Fit | The channel can answer it with its own work or checked facts | Off-topic, or the proof is missing |
| Life of the query | Evergreen, or seasonal with a date plan | A one-week news spike with no plan |
| Duplicate | No video on this channel already targets the same query | Near-duplicate title or query |

## Step 2. Match the title to the query

Use the exact-intent rule from `botkits-exact-match-intent-seo`. Then pass the accuracy and length checks in `botkits-youtube-title-formats`. Do not use a browse-title pattern. Do not let a hook or an angle rewrite the title.

| Gate | Pass | Fail |
| --- | --- | --- |
| Wording | The title uses the query word for word, or with grammar changes only | A curiosity gap, a tease, or a rewrite that drops the query |
| Truth | The video shows this answer early | The title promises a beat the video hides or lacks |
| Length | 100 characters or fewer. Important words come first | Over the cap, or Studio cuts off the query |
| Skills | The title still matches the query | Someone wrote a hook or angle into the title |

The thumbnail may add one fact the title does not repeat. The spoken first line may restate the query. You may repeat the query here. It is a usual lose pattern only in the browse lane.

Still write one angle, our own take on the query. The angle stays in the script. It does not replace the query in the title.

## Step 3. Keep each video distinct

YouTube may refuse or limit monetization for content that is mass-produced, generic or repetitive.

| Gate | Pass | Fail |
| --- | --- | --- |
| Query | One primary query per video | The same query, or a thin reword, on two videos |
| Proof | A unique demo, result or checked fact from our work | A template script with only the keyword changed |
| Visuals | New or clearly relevant footage for this answer | The same b-roll or cut with a new title |
| Purpose | The video teaches or answers the query | The video exists only to collect views |

## Step 4. Runtime

A search-intent video lasts 2 to 4 minutes. Answer the query. Then stop. This applies on every adult channel in this lane. Other formats on the same channel keep their own lengths.

## Step 5. Upload at least once in 6 months

YouTube may turn off monetization on a channel with no public upload and no Posts-tab post for 6 months or more. Do not treat a silent catalog as safe.

| Gate | Pass | Fail |
| --- | --- | --- |
| Keep-alive | A public upload or a Posts-tab post on this channel in the last 180 days | More than 180 days of silence |

A short channel update counts. A private draft does not.

## Step 6. Score at day 28 and day 90

Do not call WIN, NORMAL or FLOP on a `lane=search` video at day 7. A search video often starts slow. A day-7 view score will misread it.

At day 7, log views only. Leave the result blank.

Read every number from YouTube Studio. A blank is fine. A guess is not. Do not copy another creator's RPM or revenue as ours.

`search_share` = YouTube Search percent + External percent.

| When | Metric | Pass | Watch | Miss |
| --- | --- | --- | --- | --- |
| Day 28 and day 90 | `search_share` | 70% or more | 50% to 69% | Below 50% |
| Day 28 and day 90 | Views | Log only. Do not grade. | n/a | n/a |
| Day 28 and day 90 | RPM and revenue | Log only. Do not grade. | n/a | n/a |

Views and RPM stay ungraded until this channel has its own 90-day search-lane baseline. Then compare each video with that baseline, and write down the rule you used. This skill sets no hard pass marks for views or RPM.

A miss is not a browse-lane FLOP. First check the title against the query. Then check duplicates. Then check if the query has demand.

Do not put a `lane=search` video younger than 28 days on a flop list. After day 28, you may list it, but rank it by `search_share`, not by a 7-day view score.

## Output

Write one card per video:

- `lane=search`
- query (viewer words)
- title (query match)
- channel
- runtime rule
- unique proof in one line
- last keep-alive date on this channel
- score rows for day 7 (views only), day 28 and day 90 when due

## Never

- Use this lane on made-for-kids videos.
- Invent search volume, RPM or revenue.
- Call a search video a flop at day 7 from raw views.
- Change a search title into a curiosity hook.
- Ship near-duplicate videos that only swap a keyword.
- Leave a search-lane channel silent for more than 180 days.
- Copy a peer title, script or thumbnail.

## Inspired by (what each lacks, what this skill adds)

| source | gives | lacks | this skill adds |
| --- | --- | --- | --- |
| Harvey, @YTAvision on X, YouTube @HarveyYTAutomation, clip from 9 Sep 2026 ([post](https://x.com/YTAvision/status/2097537945620435389)) | Make videos people already search for. Build a catalog of short answers. Many small, steady earners can beat one viral hit. A 2 to 4 minute length can be enough when the video answers the query. Search and external traffic can stay consistent after upload. | He blurs the channel names, so his dollar claims are not checked. There is no score method that fits a browse-first process. No 6-month upload rule. No rule against repetitive or mass-produced content. No kids-content ban. Promotes a free plan and a Telegram group. | The `lane=search` tag and the 28 and 90 day score table. Also the 180-day keep-alive gate, the uniqueness gate, the title-to-query gate, and a hard ban on made-for-kids videos. We do not copy his numbers or his funnel. |
| YouTube Help, "YouTube Partner Program overview & eligibility" ([page](https://support.google.com/youtube/answer/72851)) | YouTube may turn off monetization when a channel has no upload and no Posts-tab post for 6 months or more. | No catalog method. | The 180-day keep-alive gate. We reject "no upload for a year" as a plan. |
| YouTube Help, "YouTube channel monetization policies" ([page](https://support.google.com/youtube/answer/1311392)) | Content must be your original creation. It must not be mass-produced, generic, repetitive or manipulative. Make it for viewers, not only for views. | No catalog method. | The uniqueness gates in step 3. |
| YouTube Help, "Thumbnail & title tips" ([page](https://support.google.com/youtube/answer/12340300)), also used in `botkits-youtube-title-formats` | Searchable titles outline what to expect for people who already search. Intriguing titles spark curiosity. Be accurate. Put important words first. | No catalog score or keep-alive rule. | Search-catalog titles use the searchable type only. Accuracy and length checks stay in `botkits-youtube-title-formats`. |
| The exact-match idea, as used in `botkits-exact-match-intent-seo` | Match the title to the query. Expect a lag. Do not kill a page early. One intent per page. | Written for sites, not YouTube videos. | The same match rule for YouTube titles, with 28 and 90 day video scores instead of a 7-day browse score. |
