<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png 1x, assets/header-dark@2x.png 2x">
    <source media="(prefers-color-scheme: light)" srcset="assets/logo-wide.png 1x, assets/logo-wide@2x.png 2x">
    <img src="assets/logo-wide.png" alt="BotKits" width="800">
  </picture>
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/botkitsdev/botkits?labelColor=14181B&color=2340C4" alt="MIT license"></a>
  <a href="https://github.com/botkitsdev/botkits/stargazers"><img src="https://img.shields.io/github/stars/botkitsdev/botkits?style=flat&labelColor=14181B&color=F6F7F3" alt="GitHub stars"></a>
  <a href="#all-skills"><img src="https://img.shields.io/badge/skills-51-F6F7F3?labelColor=14181B" alt="51 skills"></a>
  <a href="https://botkits.dev"><img src="https://img.shields.io/badge/botkits.dev-2340C4?labelColor=14181B&color=2340C4" alt="botkits.dev"></a>
</p>

# Skills your bots can run today

Open SKILL.md folders for Claude, ChatGPT, Codex, Cursor, Gemini, Copilot and Grok Bot. 51 skills, used daily by my own Grok Bots. MIT.

<p align="center">
  <a href="https://botkits.dev">Browse on botkits.dev</a>
  &nbsp;·&nbsp;
  <a href="#premium">Premium</a>
  &nbsp;·&nbsp;
  <a href="https://daniacostaai.gumroad.com/l/botkits-starter-pack?utm_source=github&utm_medium=readme&utm_campaign=starter-pack&utm_content=header-nav">Free Starter Pack</a>
</p>

Free Starter Pack ($0): 6 MIT skills, a Start Here install guide and a cheat sheet. [Get the Starter Pack](https://daniacostaai.gumroad.com/l/botkits-starter-pack?utm_source=github&utm_medium=readme&utm_campaign=starter-pack&utm_content=header-line)

Install guides and skill pages: [botkits.dev](https://botkits.dev)

<p align="center">
  <img src="assets/demo.gif" alt="Terminal demo: npx skills add botkitsdev/botkits, then a bot loads botkits-no-ai-slop/SKILL.md when the task matches." width="800">
</p>

[Top 3](#top-3) · [Quick start](#quick-start) · [Use it in](#use-it-in) · [Start here](#start-here) · [All 51 skills](#all-skills) · [Bots](#bots) · [Renamed skills](#renamed-skills) · [How a skill is used](#how-a-skill-is-used) · [Tool requirements](#tool-requirements) · [Premium](#premium) · [Contribute](#contribute) · [Inspired by](#inspired-by) · [License](#license)

## Top 3

<table>
<tr>
<td valign="top" width="33%">
<p align="center"><a href="skills/video/botkits-shorts-reframe/"><img src="assets/top3-shorts-reframe.png" alt="botkits-shorts-reframe: 16:9 frame and the 9:16 center-crop result at 1080×1920"></a></p>
<strong><a href="skills/video/botkits-shorts-reframe/">botkits-shorts-reframe</a></strong><br>
Turn a 16:9 video into a 1080×1920 Short. Center crop, audio kept, length and size checked.
</td>
<td valign="top" width="33%">
<p align="center"><a href="skills/writing/botkits-x-article/"><img src="assets/top3-x-article.png" alt="botkits-x-article: mock article header with a hook line, a section, and an image slot"></a></p>
<strong><a href="skills/writing/botkits-x-article/">botkits-x-article</a></strong><br>
Turn rough notes into an X Article, with a first-line hook, images between sections and no invented numbers.
</td>
<td valign="top" width="33%">
<p align="center"><a href="skills/seo/botkits-aeo-geo-site/"><img src="assets/top3-aeo-geo-site.png" alt="botkits-aeo-geo-site: botkits.dev is-agentic score, 79 to 81 to 100, is-agentic.com, 17 Nov 2026"></a></p>
<strong><a href="skills/seo/botkits-aeo-geo-site/">botkits-aeo-geo-site</a></strong><br>
Make your site easy for ChatGPT, Gemini and Copilot to read, understand and cite.
</td>
</tr>
</table>

## Quick start

Install the local skills with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add botkitsdev/botkits
```

To install one skill, add `--skill` and its folder name, for example `npx skills add botkitsdev/botkits --skill botkits-no-ai-slop`. Run `npx skills add botkitsdev/botkits --list` to see them all.

For all 51 skills, download the [ZIP](https://github.com/botkitsdev/botkits/archive/refs/heads/main.zip), or clone the repo:

```sh
git clone https://github.com/botkitsdev/botkits.git
```

1. Open a skill from the list below. Read its instructions and tool needs.
2. Copy that skill's folder into the workflows or skills directory your bot uses. Keep its folder name and `SKILL.md` file together. Preserve source credits and applicable license notices.
3. Invoke the folder name with `/` or `@` if your bot supports it. For example, use `/botkits-no-ai-slop`.

The install path and invocation syntax depend on your bot. To try a writing skill without installing it, paste its instructions into a chat, then add your task.

Free skills I use daily to run my 3 YouTube channels. My bots run on Grok Bot. The skills are plain SKILL.md files for any agent that supports the Agent Skills format. Nothing posts or spends without my tap. The [Premium](#premium) kits are the tested, ready-to-run versions.

Made by Dani Acosta. Follow on X: [@DaniAcostaAI](https://x.com/DaniAcostaAI)

51 skills and 3 bot packs, for writing, design, code, MCP servers, SEO, ads, YouTube research and planning, video, images, and bot routines. Give your bot a clear process for the job you need done.

Every skill is Dani's own version, inspired by several public references rather than copied from one. Each is a single readable `SKILL.md`. The rewritten skills end with what inspired them, what those references were missing, and what this version adds.

## Use it in

Each agent loads a skill from its own folder. Copy the skill folder itself (`skills/<category>/<skill-name>/`), not the category folder. Or let the Skills CLI copy it with `-a <agent>`.

| Agent | Install | Put the folder here | Status |
| --- | --- | --- | --- |
| Grok Bot | Open a 1:1 chat. Paste the skill's `SKILL.md` and ask the Bot to save it as a skill. | No project folder. Skills live in your Grok Bot library. | Used daily |
| Claude Code | `npx skills add botkitsdev/botkits --skill <skill-name> -a claude-code` | `.claude/skills/<skill-name>/` (project) or `~/.claude/skills/<skill-name>/` (personal) | Installs with `npx skills add` (tested 18 Nov 2026) |
| Codex | `npx skills add botkitsdev/botkits --skill <skill-name> -a codex` | `.agents/skills/<skill-name>/` (repo) or `~/.agents/skills/<skill-name>/` (user) | Installs with `npx skills add` (tested 18 Nov 2026) |
| Cursor | `npx skills add botkitsdev/botkits --skill <skill-name> -a cursor` | `.agents/skills/<skill-name>/` or `.cursor/skills/<skill-name>/` (project), `~/.agents/skills/` or `~/.cursor/skills/` (user) | Installs with `npx skills add` (tested 18 Nov 2026) |
| Gemini CLI | `npx skills add botkitsdev/botkits --skill <skill-name> -a gemini-cli` | `.gemini/skills/<skill-name>/` or `.agents/skills/<skill-name>/` (project), `~/.gemini/skills/` (user). One folder deep only. | Installs with `npx skills add` (tested 18 Nov 2026) |
| GitHub Copilot | `npx skills add botkitsdev/botkits --skill <skill-name> -a github-copilot` | `.github/skills/<skill-name>/` or `.agents/skills/<skill-name>/` (project), `~/.copilot/skills/` or `~/.agents/skills/` (personal) | Installs with `npx skills add` (tested 18 Nov 2026) |
| Grok Build | `npx skills add botkitsdev/botkits --skill <skill-name> -a grok` | `.grok/skills/<skill-name>/` (project) or `~/.grok/skills/<skill-name>/` (user) | Installs with `npx skills add` (tested 18 Nov 2026) |

Install tested is not run tested. Other agents that support the Agent Skills format can load it. We have not run it there.

- Used daily: Grok Bot.
- Installs with `npx skills add` (tested 18 Nov 2026): Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build.
- Supports the SKILL.md format (vendor docs): Claude apps (upload), ChatGPT (Business, Enterprise, Edu, Healthcare upload), and the other clients listed at [agentskills.io](https://agentskills.io/clients).
- No direct install yet in ChatGPT dots or Meta Muse. Paste the instructions into a chat.

Some bot and engineering skills use Grok Bot tools. As written, they need Grok Bot. See [Tool requirements](#tool-requirements).

## Start here

| I want to… | Start with |
| --- | --- |
| Remove AI filler from a draft | [botkits-no-ai-slop](skills/writing/botkits-no-ai-slop/) |
| Improve a website's design | [botkits-redesign-existing-projects](skills/design/botkits-redesign-existing-projects/) |
| Create a bot with one clear job | [botkits-design-a-grok-bot](skills/bots/botkits-design-a-grok-bot/) |
| Set up a bot that reviews agent tools, event wakes and skill upgrades | [botkits-agent-tooling-coach](bots/botkits-agent-tooling-coach/) |
| Audit agent-facing instruction text | [botkits-agent-text-audit](skills/engineering/botkits-agent-text-audit/) |
| Find noisy or wasteful routines | [botkits-routine-healthcheck](skills/bots/botkits-routine-healthcheck/) |
| Write a post for X or LinkedIn | [botkits-social-copywriting](skills/writing/botkits-social-copywriting/) |
| Write a storytelling hook | [botkits-storytelling-hooks](skills/writing/botkits-storytelling-hooks/) |
| Get better leads from automated ad campaigns | [botkits-whetstone-signal](skills/ads/botkits-whetstone-signal/) |
| Find what wins in a YouTube niche before planning videos | [botkits-youtube-niche-report](skills/youtube/botkits-youtube-niche-report/) |
| Set up a YouTube growth coach bot | [botkits-youtube-growth-coach](bots/botkits-youtube-growth-coach/) |
| Set up a bot that makes one vertical Short from a photo, a clip or a script | [botkits-shorts-studio](bots/botkits-shorts-studio/) |
| Make a YouTube thumbnail image | [botkits-thumbnail-maker](skills/youtube/botkits-thumbnail-maker/) |
| Write a YouTube title from a format family | [botkits-youtube-title-formats](skills/youtube/botkits-youtube-title-formats/) |

### Prefer the originals?

These skills credit the work that inspired them. If you want an original instead, install it from its author, for example:

```sh
npx skills add petergyang/no-ai-slop
npx skills add Leonxlnx/taste-skill --skill design-taste-frontend redesign-existing-projects
npx skills add https://github.com/cursor/plugins/tree/main/pstack/skills/make-bot-ui --skill "Make Bot UI"
```

The CLI installs skills for agents such as Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot and Grok Build. Grok Bot, the ChatGPT app, ChatGPT dots and Meta Muse are not on its agent list. For those, see [Use a skill in other bots](AGENTS.md#use-a-skill-in-other-bots). Tool access still depends on the bot environment.

### Claude Code (plugin)

This repo is a Claude Code plugin marketplace. Install all 50 skills at once:

~~~text
/plugin marketplace add botkitsdev/botkits
/plugin install botkits@botkits
~~~

Skills load as `botkits:<skill-name>`.

**Auto-update.** Third-party marketplaces do not auto-update by default. Turn it on once: run `/plugin`, open **Marketplaces**, select `botkits`, and choose **Enable auto-update**. Claude Code then pulls new versions at startup. Or add this to `~/.claude/settings.json`:

~~~json
{
  "extraKnownMarketplaces": {
    "botkits": {
      "source": { "source": "github", "repo": "botkitsdev/botkits" },
      "autoUpdate": true
    }
  }
}
~~~

To update by hand: `/plugin marketplace update botkits` (or `claude plugin marketplace update botkits` in a terminal), then restart Claude Code.

### Codex (plugin)

Codex CLI reads the same marketplace file. Install all skills as one plugin:

~~~bash
codex plugin marketplace add botkitsdev/botkits
codex plugin add botkits@botkits
~~~

Codex has no auto-update for marketplaces. To update, run `codex plugin marketplace upgrade botkits`.

### Keep `npx skills` installs up to date

Skills that you install with `npx skills add` (Claude Code, Codex and the other agents above) do not update by themselves. Run:

~~~bash
npx skills update -g -y   # skills in ~/.claude/skills, ~/.agents/skills and other user folders
npx skills update -p -y   # skills in this project
~~~

Add `--discover` to also install skills that are new in this repo. To update on a schedule, add a cron job (macOS or Linux), for example every day at 09:00:

~~~text
0 9 * * * npx -y skills update -g -y --discover >/dev/null 2>&1
~~~

### Try it

After you load `botkits-no-ai-slop`:

```text
Edit this paragraph. Keep the meaning and my voice. Remove filler.

Our innovative platform leverages cutting-edge technology to seamlessly
empower teams to unlock their full potential.
```

After you load `botkits-redesign-existing-projects`:

```text
Review this landing page. Find the three biggest design problems.
Explain each fix before changing the code. Keep the current features.
```

After you load `botkits-routine-healthcheck`:

```text
Audit my scheduled routines. Find empty runs, duplicate work, and noisy
updates. Show the evidence. Propose changes before applying them.
```

## All skills

### Writing

| Skill | What it does |
| --- | --- |
| [botkits-coach](skills/writing/botkits-coach/) | Review a draft's argument and structure before line edits. |
| [botkits-outline](skills/writing/botkits-outline/) | Turn notes or an idea into an article plan. |
| [botkits-draft](skills/writing/botkits-draft/) | Write an article one section at a time. |
| [botkits-source-check](skills/writing/botkits-source-check/) | Check factual claims against named sources. |
| [botkits-no-ai-slop](skills/writing/botkits-no-ai-slop/) | Remove AI writing patterns while keeping the writer's voice. |
| [botkits-top-edit](skills/writing/botkits-top-edit/) | Flag style issues in a final editorial pass. |
| [botkits-social-copywriting](skills/writing/botkits-social-copywriting/) | Write or adapt posts for X and LinkedIn. |
| [botkits-storytelling-hooks](skills/writing/botkits-storytelling-hooks/) | Write a hook by story family, from a fact you already have. |
| [botkits-x-article](skills/writing/botkits-x-article/) | Write long-form X Articles with section images. |
| [botkits-ship-post](skills/writing/botkits-ship-post/) | Turn commits and PRs into one build-in-public post. |

### Design

| Skill | What it does |
| --- | --- |
| [botkits-design-taste-frontend](skills/design/botkits-design-taste-frontend/) | Build landing pages and portfolios from a clear design brief. |
| [botkits-redesign-existing-projects](skills/design/botkits-redesign-existing-projects/) | Audit and improve an existing site's design. |
| [botkits-diagram-design](skills/design/botkits-diagram-design/) | Create explainer diagrams that are branded, not dashboard slop. |
| [botkits-motion-picker](skills/design/botkits-motion-picker/) | Pick one animation library for a single motion moment, with its license and a calm, snappy, or playful preset. |

### Engineering

| Skill | What it does |
| --- | --- |
| [botkits-engineering-playbook](skills/engineering/botkits-engineering-playbook/) | Delegate coding work to cloud agents and review the results. |
| [botkits-show-me](skills/engineering/botkits-show-me/) | Explain code changes with visual PR descriptions. |
| [botkits-system-design-explorer](skills/engineering/botkits-system-design-explorer/) | Explain a system design on one keyboard-driven HTML page: decisions, an animated diagram, an event demo, a layer stack, walkthroughs, and a sheet for every box. |
| [botkits-mcp-tool-surface-review](skills/engineering/botkits-mcp-tool-surface-review/) | Review an MCP server's tool list against a fixed check list and rewrite the two worst tools. |
| [botkits-agent-text-audit](skills/engineering/botkits-agent-text-audit/) | Audit agent-facing instruction text, turn machine-checkable rules into lints or tests, and run a blinded ablation before any text is kept. |

### SEO

| Skill | What it does |
| --- | --- |
| [botkits-aeo-geo-site](skills/seo/botkits-aeo-geo-site/) | Structure site content for search and AI-assisted discovery. |
| [botkits-exact-match-intent-seo](skills/seo/botkits-exact-match-intent-seo/) | Match domains, page titles, and URLs to search intent. |
| [botkits-ai-search-gap-loop](skills/seo/botkits-ai-search-gap-loop/) | Track buyer prompts in Google and AI answers, diagnose each loss, make one change, and log the result. |
| [botkits-ai-citation-sources](skills/seo/botkits-ai-citation-sources/) | List the third-party sources AI answers cite and draft one action per source. |
| [botkits-markdown-twin](skills/seo/botkits-markdown-twin/) | Publish a clean markdown copy of one HTML page, advertise it with a link tag, and list it in /llms.txt. |

### Ads

| Skill | What it does |
| --- | --- |
| [botkits-whetstone-signal](skills/ads/botkits-whetstone-signal/) | Pick, score, and send back the conversion event automated ad campaigns optimize for. |

### YouTube

| Skill | What it does |
| --- | --- |
| [botkits-youtube-niche-report](skills/youtube/botkits-youtube-niche-report/) | Pull a niche's top videos, score them against their own channel, and build an interactive HTML report of what wins. Ships with an example config for a made-up niche. |
| [botkits-youtube-channel-analysis](skills/youtube/botkits-youtube-channel-analysis/) | Analyse one channel from public data: outliers against its own median, cadence, packaging, Shorts versus long-form, a search or browse lane guess, a rough RPM band, and 3 to 5 ideas. |
| [botkits-channel-performance-page](skills/youtube/botkits-channel-performance-page/) | Turn one YouTube Studio CSV export into a visual page: totals, Shorts "% stayed" bars and long-video CTR bars. Ships with a made-up sample export. |
| [botkits-youtube-monetization-plan](skills/youtube/botkits-youtube-monetization-plan/) | Size the gap to the YouTube Partner Program thresholds, check your weekly pace, and write a week-by-week plan with a review rule. No promised date. |
| [botkits-youtube-title-thumbnail-set](skills/youtube/botkits-youtube-title-thumbnail-set/) | Write 10 honest titles and 3 thumbnail concepts for one video, score them, and pick a pair. |
| [botkits-youtube-title-formats](skills/youtube/botkits-youtube-title-formats/) | Write a YouTube title from a format family, gate it against YouTube Help, and prepare options for a Studio A/B test scored by watch time. |
| [botkits-thumbnail-maker](skills/youtube/botkits-thumbnail-maker/) | Make a 1280×720 YouTube thumbnail with the first available image tool, a named composition, 2 or 3 words, and an A/B pass/fail check. |
| [botkits-youtube-video-structure](skills/youtube/botkits-youtube-video-structure/) | Plan the part order and time slots of a YouTube video or Short: hook, three bodies, open loops, two CTAs, a structure.md gate file, and a retention check after upload. |

### Video

| Skill | What it does |
| --- | --- |
| [botkits-architect-threejs](skills/video/botkits-architect-threejs/) | Turn a 2D floorplan, blueprint, or property photos into a realistic Three.js 3D house, verify 6 rendered angles, and render a deterministic flyover MP4. |
| [botkits-city-reconstruction](skills/video/botkits-city-reconstruction/) | Fit a map to landmarks, build a 3D city in Blender and film a camera move. Includes a Málaga example. |
| [botkits-shorts-reframe](skills/video/botkits-shorts-reframe/) | Crop a 16:9 video to 9:16, scale it to 1080x1920, keep the audio, and check duration and resolution. |
| [botkits-video-plan-page](skills/video/botkits-video-plan-page/) | Turn a video script into one HTML page with a playable animatic, the shot list, and choices to approve before rendering. Ships with a made-up demo film. |
| [botkits-photo-relight](skills/video/botkits-photo-relight/) | Turn one AI-made night photo into a video where its lights switch off and on and glowing orbs relight the scene, with rain, fog and a security-cam mode. |
| [botkits-nano-banana-video](skills/video/botkits-nano-banana-video/) | Turn one AI-made photo into a vertical Short where the camera moves in depth and the objects in it jump, bounce, sag and pop, with an optional "A or B" bar chart. No video model. |

### Bots

| Skill | What it does |
| --- | --- |
| [botkits-design-a-grok-bot](skills/bots/botkits-design-a-grok-bot/) | Define a bot's job, voice, and wake conditions. |
| [botkits-make-bot-ui](skills/bots/botkits-make-bot-ui/) | Build a custom UI that calls a bot through a webhook. |
| [botkits-routine-healthcheck](skills/bots/botkits-routine-healthcheck/) | Find token waste and noise in scheduled routines. |
| [botkits-transcript-healthcheck](skills/bots/botkits-transcript-healthcheck/) | Find repeated friction in bot transcripts. |
| [botkits-overheard](skills/bots/botkits-overheard/) | Compile a digest of third-party mentions. |
| [botkits-overheard-setup](skills/bots/botkits-overheard-setup/) | Set up a mention watch list, sources, and schedule. |
| [botkits-event-wake-plan](skills/bots/botkits-event-wake-plan/) | Plan an agent that wakes on events: duplicate rule, event text as data, human taps for risky actions, and a hostile test event. |
| [botkits-skill-upgrade-check](skills/bots/botkits-skill-upgrade-check/) | Pin a skill, run 5 test tasks before and after a change, and get a keep or hold verdict. |

### Images

| Skill | What it does |
| --- | --- |
| [botkits-chatgpt-images-browser-playbook](skills/images/botkits-chatgpt-images-browser-playbook/) | Generate still images through a signed-in ChatGPT browser session. |
| [botkits-scene-detail-board](skills/images/botkits-scene-detail-board/) | Pair a photo with a grid of hand sketches of its details, in one portrait image. |

### Publishing

| Skill | What it does |
| --- | --- |
| [botkits-kdp-book](skills/publishing/botkits-kdp-book/) | Launch one clean, print-ready Amazon KDP paperback: brief, 7-keyword metadata, trim/bleed/spine math, 160 px thumbnail and visual QA, and pre-publish guardrails. |
| [botkits-microbiz-leverage-gate](skills/publishing/botkits-microbiz-leverage-gate/) | Gate small online business ideas so only owned assets that earn without your hours get built: lever, edge, 30-day smallest version, weakest point, and a red team. |

## Bots

A bot is a pack: a persona, the skills it uses, optional routines, and a short getting-started chat. Load a bot's `PACK.md`, then install the skills it lists. The format is in [AGENTS.md](AGENTS.md#bot-packs).

| Bot | What it does |
| --- | --- |
| [botkits-agent-tooling-coach](bots/botkits-agent-tooling-coach/) | Review an agent's tools, plan how it wakes on events, check a skill or model change, and audit agent-facing instruction text. It does not turn anything on or delete files without approval. |
| [botkits-youtube-growth-coach](bots/botkits-youtube-growth-coach/) | Study a niche, plan an honest pace to the Partner Program thresholds, pick a title and thumbnail pair, and make the thumbnail image. It does not upload or promise a date. |
| [botkits-shorts-studio](bots/botkits-shorts-studio/) | Make one checked 1080x1920 Short from a photo it relights, a 16:9 clip it reframes, or a script it turns into a plan page first. It does not upload, post or write titles. |
| [botkits-kdp-publisher](bots/botkits-kdp-publisher/) | Take one Amazon KDP paperback from brief and 7-keyword metadata through trim/bleed/spine math, 160 px thumbnail and visual QA, to pre-publish sign-off. It does not publish or spend on ads without approval. |

## Renamed skills

On 18 Nov 2026 every skill got the `botkits-` prefix, so our skills do not overwrite other skills with the same name. The old folders now hold only a README that points to the new folder. Old `--skill` commands no longer install anything, so use the new name.

| Old name | New name |
| --- | --- |
| `whetstone-signal` | `botkits-whetstone-signal` |
| `design-a-grok-bot` | `botkits-design-a-grok-bot` |
| `make-bot-ui` | `botkits-make-bot-ui` |
| `overheard` | `botkits-overheard` |
| `overheard-setup` | `botkits-overheard-setup` |
| `routine-healthcheck` | `botkits-routine-healthcheck` |
| `transcript-healthcheck` | `botkits-transcript-healthcheck` |
| `design-taste-frontend` | `botkits-design-taste-frontend` |
| `diagram-design` | `botkits-diagram-design` |
| `motion-picker` | `botkits-motion-picker` |
| `redesign-existing-projects` | `botkits-redesign-existing-projects` |
| `engineering-playbook` | `botkits-engineering-playbook` |
| `show-me` | `botkits-show-me` |
| `chatgpt-images-browser-playbook` | `botkits-chatgpt-images-browser-playbook` |
| `aeo-geo-site` | `botkits-aeo-geo-site` |
| `ai-citation-sources` | `botkits-ai-citation-sources` |
| `ai-search-gap-loop` | `botkits-ai-search-gap-loop` |
| `exact-match-intent-seo` | `botkits-exact-match-intent-seo` |
| `markdown-twin` | `botkits-markdown-twin` |
| `shorts-reframe` | `botkits-shorts-reframe` |
| `video-plan-page` | `botkits-video-plan-page` |
| `coach` | `botkits-coach` |
| `draft` | `botkits-draft` |
| `no-ai-slop` | `botkits-no-ai-slop` |
| `outline` | `botkits-outline` |
| `ship-post` | `botkits-ship-post` |
| `social-copywriting` | `botkits-social-copywriting` |
| `source-check` | `botkits-source-check` |
| `storytelling-hooks` | `botkits-storytelling-hooks` |
| `top-edit` | `botkits-top-edit` |
| `x-article` | `botkits-x-article` |
| `youtube-niche-report` | `botkits-youtube-niche-report` |

## How a skill is used

```mermaid
%%{init: {"theme": "base", "themeVariables": {"primaryColor": "#fafaf7", "primaryTextColor": "#14181b", "primaryBorderColor": "#2340c4", "lineColor": "#2340c4", "secondaryColor": "#f1f2ee", "tertiaryColor": "#f1f2ee", "edgeLabelBackground": "#f1f2ee"}}}%%
flowchart LR
  A[Pick a skill] --> B[Install it on your bot or agent]
  B --> C[Bot loads SKILL.md when the task matches]
  C --> D[Result]
  classDef step fill:#fafaf7,stroke:#2340c4,color:#14181b,stroke-width:1.5px
  class A,B,C,D step
```

## Tool requirements

The instructions are plain Markdown. Some workflows need more than a chat window:

- Some bot and engineering skills use Grok Bot tools: routines, approval cards, cloud agents, or local agent data. As written, they need Grok Bot. Check that your environment has those tools before running them.
- Some coding workflows refer to pstack skills. Install that pack separately when a workflow needs it.
- `botkits-diagram-design` runs on its own. If [Cathryn Lavery's diagram pack](https://github.com/cathrynlavery/diagram-design) is installed, it uses that pack's type references too. Its optional line-draw clip needs a headless browser only if you record webm or mp4. Do not commit gif, mp4, webm, or rendered png files.
- `botkits-motion-picker` needs no package of its own. It chooses a library and a timing preset. The same media rule applies: captures stay out of git.
- `botkits-youtube-niche-report` runs Python scripts with yt-dlp, ffmpeg and Pillow on a machine that can reach YouTube.
- `botkits-youtube-channel-analysis` runs one Python script with yt-dlp on a machine that can reach YouTube. Pillow is optional (thumbnail sheet).
- `botkits-channel-performance-page` runs one Python 3 script (standard library only) on a CSV the owner exports from YouTube Studio.
- `botkits-shorts-reframe` needs ffmpeg and ffprobe on the machine that holds the source video.
- `botkits-system-design-explorer` writes one static HTML file. Its review step uses a headless browser (Playwright) for screenshots when one is available.
- `botkits-nano-banana-video` runs Python scripts (numpy, OpenCV, Pillow, soundfile, kokoro-onnx for the voice) and ffmpeg. It also needs an image model that can edit a photo in place and return transparent layers.
- `botkits-architect-threejs` builds a three.js WebGL2 page from a measured `house.json` spec and runs a Node 18+ render script with Playwright Chromium and ffmpeg for QA stills and deterministic MP4 flyovers.
- `botkits-photo-relight` runs one Python script (numpy, OpenCV, scikit-image), a three.js page, and a Node render script with Playwright Chromium and ffmpeg. It also needs an image model that can edit a photo in place.
- `botkits-video-plan-page` runs one Python 3 script. Pillow is optional (it shrinks embedded images); the tests' browser check needs Playwright and skips without it.
- The image playbook needs browser control and a signed-in ChatGPT session with image generation available.
- `botkits-thumbnail-maker` needs one image tool from its list (the bot's own image tool, ChatGPT Images in the browser, Codex, Gemini, the Grok / xAI image API, or an image MCP). It does not need a particular one.
- Search, publishing, and design tasks need the relevant browser, connector, or project access.

Other agents may need changes to tool names, paths, or invocation syntax. Cross-agent compatibility has not been verified.

## Premium

Every skill above is free and complete. A Premium kit is the tested, ready-to-run version of one free skill. Each row says what the free skill already does, then what the kit adds, then the price.

| Kit | The free skill already | The kit adds | Price | Link |
| --- | --- | --- | --- | --- |
| AEO/GEO Site Audit & Build Kit | [botkits-aeo-geo-site](skills/seo/botkits-aeo-geo-site/) structures site content for search and AI answers. | Tested code, templates and a worked example. | $9 | [Get the kit](https://daniacostaai.gumroad.com/l/cxabi) |
| AEO Kit (Markdown Twins + YouTube Watch Pages) | [botkits-markdown-twin](skills/seo/botkits-markdown-twin/) publishes a clean markdown copy of one page and lists it in /llms.txt. | The Cloudflare Worker router (content negotiation) and the YouTube watch page builder. | $24 | [Get the kit](https://daniacostaai.gumroad.com/l/wzalwo) |
| Shorts Builder Kit | [botkits-shorts-reframe](skills/video/botkits-shorts-reframe/) crops a 16:9 video to a 1080x1920 Short and checks it. | Eased pan and zoom, a loudness check and a jitter check. | $14 | [Get the kit](https://daniacostaai.gumroad.com/l/ommvol) |
| X Article Writer | [botkits-x-article](skills/writing/botkits-x-article/) turns rough notes into an X Article with section images. | Tested templates and a worked example. | $7 | [Get the kit](https://daniacostaai.gumroad.com/l/lzowtl) |
| KDP Publisher Studio (`botkits-kdp-publisher`) | [botkits-kdp-book](skills/publishing/botkits-kdp-book/) specs, checks, and prepares one print-ready KDP paperback end-to-end. | Automated Python spine/wrap & PDF preflight scripts, multi-language art separation, A+ Content specs, and Amazon Ads harvest/scale playbook. | Premium | [Get BotKits Premium](https://botkits.dev/premium) |

## Contribute

Found a useful improvement? Open an [issue](https://github.com/botkitsdev/botkits/issues) or a pull request.

Keep each skill focused on one job. Use `skills/<category>/<slug>/SKILL.md` with `name` and `description` in YAML frontmatter. Include an example task and any tool requirements in your pull request. Add new skills to the list above. New skills also belong in a bot pack (`bots/<slug>/PACK.md`). Prefer an existing pack whose job already covers the skill. If you add a pack, add it to the [bot list](#bots). Preserve source credits and license notices.

## Inspired by

Each skill here is written from scratch in our own words, drawing on several references. Credit for the ideas belongs to these authors. The [credits table](docs/credits.md) lists every reference with a link, what it does well, what it was missing, and what we added.

- **botkits-no-ai-slop:** inspired by [Peter Yang's no-ai-slop](https://github.com/petergyang/no-ai-slop), [Wikipedia's Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), [blader/humanizer](https://github.com/blader/humanizer), [Hardik Pandya's stop-slop](https://github.com/hardikpandya/stop-slop), [Conor Bronsdon's avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing), and [Lauren Tan's pstack unslop](https://github.com/cursor/plugins/tree/main/pstack/skills/unslop).
- **botkits-coach, botkits-outline, botkits-draft, botkits-source-check, botkits-top-edit:** inspired by [Nadiem Mahmoud's claude-writing-skills](https://github.com/nadiem99/claude-writing-skills) (which credits Every's Eleanor Warnock and Kate Lee), Paul Graham's essays on writing, George Orwell's *Politics and the English Language*, Mike Caulfield's SIFT, Wikipedia's Verifiability policy, Google's technical writing course, and Hardik Pandya's stop-slop.
- **botkits-ship-post:** inspired by the ship-post reference in [Corey Haines's marketingskills](https://github.com/coreyhaines31/marketingskills).
- **botkits-social-copywriting:** inspired by [Jules Sauvajol's Copywriting-skill](https://github.com/judicael-s/Copywriting-skill), X's published ranking code (xai-org/x-algorithm, 2026) and the older heavy ranker README, and LinkedIn Engineering's dwell-time post.
- **botkits-storytelling-hooks:** inspired by [Chase Dimond's 80 Storytelling Hooks](https://x.com/ecomchasedimond/status/2122793870669062451) and eleven other save-first list posts listed in the skill, all read on 18 Nov 2026.
- **botkits-design-taste-frontend, botkits-redesign-existing-projects:** inspired by [Leon Lin's Taste Skill](https://github.com/Leonxlnx/taste-skill), Anthropic's frontend-design skill, Vercel's Web Interface Guidelines, and Nielsen Norman Group's usability heuristics.
- **botkits-diagram-design:** inspired by [Cathryn Lavery's diagram-design](https://github.com/cathrynlavery/diagram-design), the C4 model's notation guide, and Edward Tufte's idea of chartjunk.
- **botkits-motion-picker:** inspired by [N01ennn's post](https://x.com/N01ennn/status/2121695892738629808) naming 20 animation libraries, and by the LICENSE file in each of those repos.
- **botkits-engineering-playbook:** inspired by [Lingxi Li's Engineer Bot](https://x.ai/bot/marketplace/bots/engineer-bot), Google's engineering practices on small changes, and Lauren Tan's pstack.
- **botkits-agent-text-audit:** based on a prompt by [@poteto](https://x.com/poteto/status/2128595523787431957) (Lauren Tan, 3 Dec 2026). The post gives the four-step method (inventory, convert checks, blinded ablation, drop what fails a pre-registered rule). This skill adds a user-approval gate before deletions, a pointer to `botkits-skill-upgrade-check`, and a pack slot in `botkits-agent-tooling-coach`.
- **botkits-show-me:** inspired by [HumanLayer's show-me](https://github.com/humanlayer/skills/tree/main/plugins/show-me) (whose launch article credits Dillon Mulroy and Matt Pocock), Google's guide to change descriptions, and GitHub's diagram docs.
- **botkits-design-a-grok-bot, botkits-routine-healthcheck, botkits-transcript-healthcheck, botkits-make-bot-ui:** inspired by [Lauren Tan (@poteto)](https://github.com/poteto)'s [dr eggbot](https://x.ai/bot/marketplace/bots/dr-eggbot-v2) and [pstack](https://github.com/cursor/plugins/tree/main/pstack), Anthropic's *Building effective agents*, the Google SRE book, Hamel Husain's field guide, Tailscale's Serve docs, and GitHub's webhook docs.
- **botkits-design-a-grok-bot** also draws on [Harness²](https://github.com/google-research/harness2) (google-research/harness2).
- **botkits-overheard, botkits-overheard-setup:** inspired by [Lenny Rachitsky's Overheard](https://x.ai/bot/marketplace/bots/overheard), F5Bot, and Google Alerts.
- **botkits-aeo-geo-site:** built on [Microsoft Advertising's AEO/GEO guide](https://about.ads.microsoft.com/content/dam/sites/msa-about/global/common/content-lib/pdf/from-discovery-to-influence-a-guide-to-aeo-and-geo.pdf) by Jennifer Myers and [Alex Groberman's summary](https://www.linkedin.com/pulse/new-microsoft-just-revealed-how-get-traffic-from-alex-groberman-5af0c).
- **botkits-exact-match-intent-seo:** started from [Hridoy Reh's X post](https://x.com/hridoyreh/status/2096534436934455606), not reverified.
- **botkits-markdown-twin:** inspired by [Jeremy Howard / llmstxt.org](https://llmstxt.org/): the /llms.txt v2 proposal.
- **botkits-shorts-reframe:** inspired by [FFmpeg crop filter documentation](https://ffmpeg.org/ffmpeg-filters.html#crop) and the [mediacodec.dev crop guide](https://mediacodec.dev/how-to/crop-video/).
- **botkits-system-design-explorer:** Dani's own system design explorer (private), rewritten as a standalone skill with a made-up example system. Also draws on [Ben Shneiderman's "The Eyes Have It"](https://doi.org/10.1109/VL.1996.545307) and the [C4 model's notation guide](https://c4model.com/diagrams/notation).
- **botkits-youtube-video-structure:** inspired by an 8-part funnel structure from a social post, the MrBeast production memo ["How to succeed in MrBeast production"](https://sambharia.com/assets/mrbeast-production-memo.pdf), three YouTube Help pages on [audience retention key moments](https://support.google.com/youtube/answer/9314415), [Content tab analytics tips](https://support.google.com/youtube/answer/12942217) and [content performance](https://support.google.com/youtube/answer/12220281) (including "Stayed to watch"), Kallaway's hook method as written up by [Longform Studio](https://longformstudio.app/articles/how-to-write-a-youtube-script), and [RetentionYT's CTA timing article](https://retentionyt.com/how-to-script-youtube-video), all read on 29 Nov 2026.
- **botkits-youtube-channel-analysis:** inspired by [1of10's competitor guide](https://1of10.com/blog/find-youtube-competitors/), [Bomx's outlier playbook](https://github.com/Bomx/viral-agent-1of10/blob/main/OUTLIER_PLAYBOOK.md), two YouTube Help pages on [CTR and impressions](https://support.google.com/youtube/answer/16767369) and [video reach](https://support.google.com/youtubecreatorstudio/answer/9314355), [ReachMath's RPM by niche](https://reachmath.com/data/youtube-rpm-by-niche/), [Autonolab's packaging guide](https://blog.autonolab.com/blog/2025-07-06-the-packaging-doctrine-thumbnail-title-systems-used-by-viral-operators/), the [YouTube Data API quota table](https://developers.google.com/youtube/data/determine_quota_cost) and [ViewStats' Competitors tool](https://viewstats.zendesk.com/hc/en-us/articles/28242057319707-Competitors-Tool), all read on 28 Nov 2026.
- **botkits-youtube-title-formats:** inspired by YouTube Help pages on [thumbnail and title tips](https://support.google.com/youtube/answer/12340300), [edit video settings](https://support.google.com/youtube/answer/57404) (100-character title limit), [A/B tests](https://support.google.com/youtube/answer/16391400), the [spam policy](https://support.google.com/youtube/answer/2801973) and the [performance FAQ](https://support.google.com/youtube/answer/141805), the [MrBeast production memo](https://sambharia.com/assets/mrbeast-production-memo.pdf), and [Autonolab's packaging guide](https://blog.autonolab.com/blog/2025-07-06-the-packaging-doctrine-thumbnail-title-systems-used-by-viral-operators/), all read on 29 Nov 2026.
- **botkits-video-plan-page:** Dani's own storytelling-video plan page (private channel repo, PR #204), rewritten as a standalone skill.
- **botkits-x-article, botkits-chatgpt-images-browser-playbook:** Dani's own workflows; no outside source verified.

See the [credits table](docs/credits.md) for exact files, evidence, and unresolved origins. The source audit of the 22 skills reviewed on 17 Sep 2026 is unchanged. The six later skills and the Harness² credit already present in `botkits-design-a-grok-bot` were reviewed on 13 Nov 2026. No standalone upstream was verified for `botkits-x-article` or `botkits-chatgpt-images-browser-playbook`. Source credit for `botkits-ai-search-gap-loop` and `botkits-ai-citation-sources` is pending an owner decision. Origins for `botkits-whetstone-signal` and `botkits-youtube-niche-report` are unresolved.

## License

This collection uses the [MIT License](LICENSE). The skills are written in our own words; no text is copied from the references. License notices for the open-source projects that inspired them are kept in [third-party notices](THIRD_PARTY_NOTICES.md) as attribution. Marketplace templates showed no reuse license, so nothing from them is reproduced.

This is a community project. It is not affiliated with xAI or Cursor. Credits do not imply endorsement.

Follow [@DaniAcostaAI](https://x.com/DaniAcostaAI) on X for updates and new skills.
