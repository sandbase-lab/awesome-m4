# MiniMax M4 prompt guide: how to prompt M4 for video

English · [简体中文](zh-CN/prompt-guide.md) · [← Back to the collection](../README.md)

MiniMax M4 doesn't output video. It writes code — an HTML page with Three.js, WebGL, Canvas or SVG — and the creator records that page playing. The patterns below come from the prompts creators posted with their videos in this collection. The collection is young, so some patterns rest on a single post; each one says what it stands on, and the guide grows with the collection as more prompts are shared.

One thing shapes every prompt: this model works for a long time before it answers. [@analogalok][alok] describes it "busy coding for 2h 40m", and [@sthnavy][sthnavy] reports a code-review request that spawned six subagents and spent a ¥49 plan's quota in two prompts. Whatever you ask for, budget the run — not just the prompt.

## 1. Ask for one self-contained HTML file, with no external assets

The strongest pieces here are all a single file that opens from disk. Say it in the first line, and say that nothing may be fetched:

- "纯 Html 单文件 / 不依赖任何外部图片、字体、模型资源" (one pure HTML file, no external images, fonts or model resources) — a fully interactive 3D cassette recorder ([@op7418][op7418], translated).
- "build a cinematic cutaway of a turbofan jet engine in a single HTML file. No models, no textures, everything made in code" ([@BreezeOg1][breeze]).
- A 611 KB page that "双击就开" (opens on a double-click), with no textures and no video ([@derek_wall90176][derek], translated).

The rule pairs with §4: when the model can't fetch anything, every surface it shows has to be built, which is where most of the visual quality in this list comes from.

## 2. Name the renderer, not just "3D"

The same scene looks very different in Three.js, SVG and WebGL, and the model builds whichever you name:

- Three.js for an interactive 3D page: "用 Three.js 做一个主题是《时间的尽头》的 3D 交互网页" (a 3D interactive page on the theme "the end of time") ([@derek_wall90176][derek], translated); a full Three.js scene from a single prompt ([@AgentSparko][sparko]).
- SVG for 2D animation that has to stay small and record cleanly — both sides of the pelican test below are SVG ([@YxzRainy][pelican4], [@shitunote][shitunote]).
- Ask for both and you get both: "生成一个鹈鹕骑自行车svg动画，以h5页面展示" for the 2D version, "生成一个鹈鹕骑自行车的3D动画" for the 3D one, in the same run ([@shitunote][shitunote], translated).

## 3. One sentence is a legitimate brief

M4 fills in a lot from very little, and the most-shared results here come from one line:

- "请帮我做一个火箭发射的3d 视频" (please make me a 3D video of a rocket launch) returned a fully operable launch page instead of a clip ([@supipibbp][rocket], translated) — the creator's own joke is that he asked to *watch* a launch, not to *perform* one.
- The whole brief for the cassette recorder: an interactive 3D tape deck in one file ([@op7418][op7418]).
- "Make a cinematic video sho…" is all [@zeng_wt][zeng] pasted before the model "autonomously coded, rendered, and scored a 2m 22s film using real data".

Short prompts give you the model's choices, not yours. When the choices matter — a count, a duration, a camera path — write them down (§5).

## 4. Ask for real structure, not a texture

The pieces that hold up at full size are the ones where the prompt demanded a system with parts. [@BreezeOg1][breeze] asked for the engine in firing order — "fan, compressor stages, combustor, turbine, nozzle" — and got 1,100+ lines and about 254k triangles, all generated. [@derek_wall90176][derek] asked for a single theme and got a scene built entirely in code.

Practical version: name the parts and their order, say what each one does, and say that every surface must be generated inline. A model told "engine" draws a shape; a model told "fan, compressor, combustor, turbine, nozzle, front to back" builds a machine.

## 5. For a film, write the output spec into the prompt

If the deliverable is a video, treat the prompt as a shot sheet. This is the most explicit prompt in the collection — a 15-second showreel for a motion designer ([@cfenghub][cfenghub], translated):

> 用代码编排并渲染画面，把几何形变、动态排版、镜头推进和转场串成一段完整表演。以 1920×1080、60 fps 输出，配原创节拍，把关键切换落在乐句上，结尾利落收束。交付带声音的 MP4 成片。请从头播放导出的母版，检查节拍、切镜和片尾字幕在 15 秒内完整落定。

It asks for four things worth copying: the resolution and frame rate (1920×1080, 60 fps), the musical structure the cuts must follow ("key transitions land on the phrase"), the delivery format (an MP4 with sound), and a self-check of the exported master before it finishes. Most prompts here ask for a page and leave the timing to the recording; this one puts the timing inside the artifact.

## 6. Budget the run, and blame the harness before the model

Two launch-day reports agree that the expensive part is the loop around the model:

- [@analogalok][alok] measured "2h 40m" of coding while testing the rest of MiniMax's stack in parallel.
- [@sthnavy][sthnavy] traces the "thunderstorm overthinking" (雷霆大思考) complaints to the tooling: one code review spawned six subagents and died of quota exhaustion before the UI check, and the post argues that "half the problem is MiniMax Code's harness" — the same weights outside it behave differently.

So: pick the shortest harness that can finish the job, cap the loops yourself, and when a page is bad, rerun it once in a bare API call before you conclude anything about the model. A direct call also gives you the token count, which is the only honest way to price a piece.

## 7. Run the same prompt across models before you trust a verdict

Comparisons are the largest category in this collection, and the useful ones keep the prompt identical and change nothing else:

- Four models, one SVG pelican riding a bicycle: M4 at 6:31, Qwen4 Max 8:29, GLM-5.4 13:07, DeepSeek V4.1 F Max 16:57 — speed first, and the creator still preferred Qwen's pelican ([@YxzRainy][pelican4], translated).
- M4 against Claude Opus 5.5 on the pelican in both 2D and 3D, from two one-line prompts ([@shitunote][shitunote], translated).
- A four-way on a glowing three-tier machine core, from a creator who had run "30+ of his own 3D tests" on early access ([@Phavorable][phavorable]).
- "Design a low-cost handheld audio recorder" on two models, rerun — "neck and neck", with M4 "a bit better", and different results on the rerun ([@seveibar][seveibar]).

Write the prompt down before you run it, run it on two or three models in the [arena][arena], and read the cost and time each panel reports. A single run of a single prompt is the smallest possible sample; this collection is full of them.

## A prompt to start from

```text
Build [subject] as ONE self-contained HTML file that opens directly from disk.

Look: [style], [mood, lighting, palette].
Motion: [what moves and how]. Autoplay a [10]-second camera move on load, then loop.
Interaction: [drag = …, scroll = …, click = …, keys = …].
Structure: [the parts, in order, and what each one does].

Technical:
- Use [Three.js as an ES module from a CDN import map / plain WebGL / inline SVG]. No other libraries.
- No external images, fonts or audio: generate textures in code, sound with Web Audio.
- Fill the viewport, no scrolling, 60 fps on a laptop.
- Before you finish, open the page and check that it loads with zero console errors and that every control works.
- Return only the complete HTML, from <!DOCTYPE html> to </html>. Do not abbreviate.
```

Add a delivery line from §5 when you want a film rather than a page: the resolution, the frame rate, the duration, where the cuts land, and "deliver an MP4 with sound" if you want the model to score it.

Try it on the [Lab text arena][arena] to run it on M4 and other models side by side, or with the API in the [tutorial](tutorial.md).

## Settings

- **Output budget.** A long page needs a large `max_tokens`, and reasoning tokens come out of it. The README's example asks for 128,000; raise it rather than accept a truncated file. No published ceiling was available from `sandbase inspect` when this list was written, so check the model page before you set a limit near the top.
- **One shot vs. iteration.** Launch-day results here are mostly one shot, with the creator recording what came back ([@op7418][op7418], [@derek_wall90176][derek], [@supipibbp][rocket]). Where creators iterated, the iteration happened in a coding harness and the cost went up (§6).
- **Time.** Expect minutes to hours, not seconds. One measured run: 2h 40m ([@analogalok][alok]). One fast one: a 2m 22s data film, rendered and scored inside the run ([@zeng_wt][zeng]).

---

Quotes are short excerpts credited to their authors; follow the links for full prompts and videos. Translations from Chinese are ours.

[op7418]: https://x.com/op7418/status/2128547768339996894
[breeze]: https://x.com/BreezeOg1/status/2128517959043698877
[derek]: https://x.com/derek_wall90176/status/2128398637327954399
[sparko]: https://x.com/AgentSparko/status/2128716109310308772
[pelican4]: https://x.com/YxzRainy/status/2128511706733388087
[shitunote]: https://x.com/shitunote/status/2128721672488587690
[rocket]: https://x.com/supipibbp/status/2128694596339417097
[zeng]: https://x.com/zeng_wt/status/2128336399099187504
[cfenghub]: https://x.com/cfenghub/status/2128478106339926302
[alok]: https://x.com/analogalok/status/2128413665326182565
[sthnavy]: https://x.com/sthnavy/status/2128661388222702053
[phavorable]: https://x.com/Phavorable/status/2128354426352173435
[seveibar]: https://x.com/seveibar/status/2128661130893775203
[arena]: https://www.sandbase.ai/arena/text?models=minimax%2Fminimax-m4&utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
