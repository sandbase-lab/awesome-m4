# MiniMax M4 vs Claude Opus 5.5, Qwen4 Max, GLM-5.4 and DeepSeek V4.1 F Max

English · [简体中文](zh-CN/model-comparison.md) · [← Back to the collection](../README.md)

Two kinds of evidence, kept apart:

1. **What we measured.** The Lab [Evals boards][evals] show Artificial Analysis data, and the Lab [Pelican Test][pelican] runs the same fixed prompt on every model and scores the result. Small samples, but the same conditions for everyone.
2. **What creators reported.** Head-to-heads posted on X with their own prompts, times and quotas. Useful context, not verified by us.

M4 shipped on December 3, 2026, and this page was written days later. That shapes what it can say: **there is no MiniMax M4 row on any Lab Evals board and none on the Pelican Test.** Everything measured below is about other models; everything about M4 is a creator's single run.

## What we measured: Lab Evals boards

**MiniMax M4 is not on the Evals boards.** The boards below were read at the Artificial Analysis snapshot of 2026-10-19 — the read the sibling [MiniMax M3.1 Flash list][m3-repo] published — which predates M4 entirely. We did not re-read the boards for this list, and no row here is an M4 row; they are reference points for the field M4 launched into:

| Model (row on the board) | [Intelligence Index][b-intel] | [Coding][b-coding] | [Agentic][b-agentic] | [Output speed][b-speed] | [Cost per task][b-cost] |
|---|---|---|---|---|---|
| **MiniMax M4** | **not on the board** | — | — | — | — |
| MiniMax-M3 (previous generation) | 29.2 (#130 of 695) | 58.6 (#86 of 258) | 29.5 (#64 of 167) | 122 tok/s (#136 of 371) | $0.508 (#99 of 190) |
| Claude Opus 5.5 (Max) | 57.6 (#1) | not on the board | not on the board | 98 tok/s (#187) | $5.98 (#188) |
| Gemini 4 Argon (High) | 52.6 (#9) | — | — | not on the board | $1.99 (#158) |
| GPT-6.1 Sol (Max) | 51.8 (#13) | — | — | 60 tok/s (#281) | $0.724 (#112) |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1 (#36) | — | — | 230 tok/s (#33) | $0.262 (#74) |
| Kimi K3 (Max) | 43.6 (#45) | 76.2 (#20) | 50.0 (#22) | 42 tok/s (#337) | $2.00 (#159) |
| GLM-5.3 (Max) | 44.8 (#38) | 74.8 (#29) | 53.1 (#8) | 95 tok/s (#194) | $2.01 (#160) |
| Claude Haiku 5.5 (Max) | 43.4 (#46) | — | — | 232 tok/s (#31) | $0.213 (#67) |

Read it for what it is: the field as of October 2026. MiniMax's previous generation sits 16 points below DeepSeek V4.1 Flash 1017 and 28 below Opus 5.5 on the Intelligence Index. That tells you where M4 starts from; it tells you nothing about where M4 landed. Note also that these rows predate several of the models creators compared M4 against — Qwen4 Max and GLM-5.4 have no row here at all, and the DeepSeek row is the 1017 checkpoint, not the "V4.1 F Max" name in the post below.

## What we measured: Lab Pelican Test

The [Pelican Test][pelican] asks each model for an SVG of a pelican riding a bicycle, once static and once animated (wheels spin, legs pedal, CSS/SMIL only), renders the page to PNG and scores it 0 to 5 with an LLM judge. It is the cheapest way to get a number of your own.

**There is no MiniMax M4 row on it yet.** Several creators here ran pelicans of their own ([@YxzRainy][pelican4], [@shitunote][shitunote]), but those are hand-compared posts on X, not judged renders, and they are counted in the next section. Run the fixed prompt in the [arena][pelican-run] and the next row could be yours.

## What creators reported

Everything in this section is one creator's run of one prompt. Times and quotas are as stated; nobody here posted a per-video dollar cost for M4, so none is shown. Click through to watch the result.

| Creator | Task | M4 | Rival | Creator's verdict |
|---|---|---|---|---|
| [@YxzRainy][pelican4] | SVG pelican riding a bicycle, 2D animation, four models, same prompt | 6m 31s, fastest | Qwen4 Max 8m 29s · GLM-5.4 13m 07s · DeepSeek V4.1 F Max 16m 57s | M4 first on speed and its pelican even carries a fish; Qwen's result "the most impressive and the best-looking" |
| [@shitunote][shitunote] | Pelican, 2D SVG and 3D, two one-line prompts | "slightly stronger" at code-generated motion | Claude Opus 5.5 | "M4 can replace Opus 5.5" for this kind of work |
| [@seveibar][seveibar] | "Design a low-cost handheld audio recorder…" | "a bit better" | A second model, unnamed in the post | "Neck and neck"; the rerun produced quite different results |
| [@Phavorable][phavorable] | Glowing three-tier machine core, four models | — | Fable 5.2 · Claude Opus 5.5 · Gemini 4 Neon | Early-access tester, "30+ of his own 3D tests"; the post shows all four side by side |
| [@analogalok][alok] | Long autonomous coding run | 2h 40m of coding | — | Also tested MiniMax H3: 15 s of 2K (2560×1440) video with native stereo audio in 8 minutes — that is the video model, not M4 |
| [@sthnavy][sthnavy] | A code review, inside MiniMax Code | ¥49 plan spent in two prompts; 6 subagents, dead before the UI check | — | "Half the problem is MiniMax Code's harness"; the same weights elsewhere behave differently |
| [@zeng_wt][zeng] | Cinematic data film of one second of the internet, one simple prompt | 2m 22s film, "autonomously coded, rendered, and scored" | — | "Seriously impressive" |
| [@BreezeOg1][breeze] | Turbofan cutaway, one shot, everything in code | 1,100+ lines, ~254k triangles | — | Lists the engine in firing order as the thing that worked |
| [@AgentSparko][sparko] | Full Three.js scene, single prompt | Quotes 1M context, $0.80 in / $0.05 cached / $3.10 out per 1M tokens | — | Weights "coming later" |
| [@derek_wall90176][derek] | "The end of time" as a 3D interactive page, one sentence | 611 KB single file, no textures, no video | — | "太震撼了" (stunning) |
| [@op7418][op7418] | Interactive 3D cassette recorder | Pure single HTML file, no external images, fonts or model resources | — | Prompt shown at the end of the video |
| [@cfenghub][cfenghub] | 15-second showreel for a motion designer | 1920×1080, 60 fps, scored, delivered as MP4 | — | Presents it as an official promo motion piece for M4 |
| [@supipibbp][rocket] | "请帮我做一个火箭发射的3d 视频" | Returned an operable launch page instead of a clip | — | Amused: he asked to watch a launch, not to perform one |

What the two sides say together:

- **Speed is the one claim with a number behind it.** On a shared prompt, M4 finished a four-model pelican in 6m 31s against 8m 29s, 13m 07s and 16m 57s ([@YxzRainy][pelican4]). That is one prompt, one day, one creator.
- **Quality claims split by task.** [@shitunote][shitunote] judged M4 "slightly stronger" than Claude Opus 5.5 at code-generated motion; [@seveibar][seveibar] found a recorder-design prompt "neck and neck", with M4 "a bit better", and watched the result change on a rerun; [@Phavorable][phavorable] posted a four-way on a machine core without naming a winner. Nobody claimed a general lead, and nobody measured one.
- **The loudest complaint is cost per run, not quality per output.** "Thunderstorm overthinking" (雷霆大思考) and a ¥49 plan spent in two prompts ([@sthnavy][sthnavy]) are about loops, and that post pins half the cause on the harness. The list price itself is modest — $0.80 per million input tokens and $3.10 per million output, with $0.05 cached, per [@AgentSparko][sparko] — so a page that "costs too much" is usually a page that ran too many times.

## Rerun before you trust a comparison

Every quality claim above is a single run of a single prompt, and two of the creators say so themselves: [@seveibar][seveibar] watched the result change on a rerun, and [@sthnavy][sthnavy] puts half the gap down to the harness rather than the weights. Run the prompt yourself: paste it into the [Lab text arena][arena] with two or three models selected, or see the [tutorial](tutorial.md). For a measured number rather than an opinion, run the Pelican Test prompt and wait for [the leaderboard][pelican] to pick up an M4 row.

## More measurements

- [Lab Evals boards][evals] — Artificial Analysis data. Search for "MiniMax" and check the snapshot date before quoting any row.
- [Lab Pelican Test][pelican] — same prompt on every model, scored the same way, with the drawings on screen.
- [All AI video collections on SandBase Lab][collections] — the same list for other models, including [MiniMax M3.1 Flash][m3-repo] and [DeepSeek V4.1 Flash 1017][ds-repo].

---

Lab data: [Evals boards][evals] and [Pelican Test][pelican] (rows quoted from the sibling list's read at the Artificial Analysis snapshot 2026-10-19; no MiniMax M4 row exists on either). Creator data: their posts, linked; not independently verified.

[evals]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[b-intel]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[b-coding]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[b-agentic]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[b-speed]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[b-cost]: https://www.sandbase.ai/leaderboards?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[pelican]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[pelican-run]: https://www.sandbase.ai/arena/pelican-test?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4&utm_content=run
[arena]: https://www.sandbase.ai/arena/text?models=minimax%2Fminimax-m4&utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[collections]: https://www.sandbase.ai/lab/ai-videos?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[m3-repo]: https://github.com/sandbase-lab/awesome-minimax-m3-1-flash
[ds-repo]: https://github.com/sandbase-lab/awesome-deepseek-v4.1-flash
[pelican4]: https://x.com/YxzRainy/status/2128511706733388087
[shitunote]: https://x.com/shitunote/status/2128721672488587690
[seveibar]: https://x.com/seveibar/status/2128661130893775203
[phavorable]: https://x.com/Phavorable/status/2128354426352173435
[alok]: https://x.com/analogalok/status/2128413665326182565
[sthnavy]: https://x.com/sthnavy/status/2128661388222702053
[zeng]: https://x.com/zeng_wt/status/2128336399099187504
[breeze]: https://x.com/BreezeOg1/status/2128517959043698877
[sparko]: https://x.com/AgentSparko/status/2128716109310308772
[derek]: https://x.com/derek_wall90176/status/2128398637327954399
[op7418]: https://x.com/op7418/status/2128547768339996894
[cfenghub]: https://x.com/cfenghub/status/2128478106339926302
[rocket]: https://x.com/supipibbp/status/2128694596339417097
