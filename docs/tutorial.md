# MiniMax M4 tutorial: from prompt to video

English · [简体中文](zh-CN/tutorial.md) · [← Back to the collection](../README.md)

From a prompt to an MP4 in four steps. M4 writes a web page; you play it and record it.

## 1. Start from a video you like

Open any title in the [collection](../README.md) to reach its page on [SandBase Lab][lab]: the video, the original post and, when the creator shared one, the prompt. Press **Recreate**. Lab opens the text arena with the post loaded and MiniMax M4 selected. Sign in, run it, and you get the HTML back, with a live preview.

No prompt shared? Most posts here don't have one. Write your own with the [prompt guide](prompt-guide.md) — it has a fill-in template.

## 2. Compare models on the same prompt

In the [text arena][arena], add one or two more models next to M4 — Claude Opus 5.5, Qwen4 Max and GLM-5.4 are the ones creators here compared it with — and run once. Every model gets the same words, and each result shows its cost and time.

This is the most common way the videos here were made: tests and comparisons are the largest category in the collection, and the head-to-heads all keep the prompt identical — an SVG pelican across four models ([@YxzRainy][pelican4]), M4 against Claude Opus 5.5 in 2D and 3D ([@shitunote][shitunote]), four models on one machine core ([@Phavorable][phavorable]). Reading someone else's verdict without running it on your own task is the least reliable way to use this list; see the [comparison page](model-comparison.md).

## 3. Or call the API

MiniMax M4 is `minimax/minimax-m4` on SandBase, OpenAI-compatible, since December 3, 2026.

1. Create a key in the [console][keys] and export it: `export SANDBASE_API_KEY=sk-sb-...`
2. Save your prompt as `prompt.txt`.
3. Run:

```bash
jq -n --rawfile prompt prompt.txt '{
  model: "minimax/minimax-m4",
  max_tokens: 128000,
  messages: [{role: "user", content: $prompt}]
}' |
curl -sS --max-time 900 https://api.sandbase.ai/v1/chat/completions \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d @- > response.json

jq -r '.choices[0].message.content' response.json | sed '/^```/d' > m4.html
jq '.usage' response.json
```

- `max_tokens: 128000`: a finished page runs to hundreds of lines — the turbofan cutaway came back at 1,100+ lines ([@BreezeOg1][breeze]) — and any reasoning the model does comes out of the same budget. With a tight limit you get a truncated file and still pay for the tokens.
- `--max-time 900`: a long page can take many minutes, and harness runs on this model were reported at 2h 40m ([@analogalok][alok]). If your prompt asks for a whole film, raise the timeout in the client, not in the model.
- `sed '/^```/d'` removes Markdown fences if the model added them.
- `usage` shows the tokens you were billed for. Prices are on the [model page][model]; [@AgentSparko][sparko] quotes $0.80 per million input tokens, $0.05 cached and $3.10 per million output, with 1M context — use the model page for anything you actually pay.

Open `m4.html` in a browser. A blank page usually means one of two things: the file was truncated (raise `max_tokens`) or something external did not load (ask for everything inline — that is [prompt guide §1](prompt-guide.md#1-ask-for-one-self-contained-html-file-with-no-external-assets)). A page that is the wrong thing entirely is a third case, and a common one on this model: asked for a rocket-launch *video*, [@supipibbp][rocket] got a fully operable rocket-launch *page*. That is not a bug to fix — record the page and you have your video.

### With the SandBase CLI

The same call through the [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli), which reads `SANDBASE_API_KEY` as well:

```bash
npx -y @sandbaseai/cli@latest inspect minimax/minimax-m4   # input fields and price, free
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_minimax_minimax_m4 -f input.json --timeout 900 -o result.json
```

`-o result.json` saves the response; the page is in the assistant message, as with the API.

## 4. Turn the page into a video

Most creators screen-record the page. To get the same clip every time, record it headlessly with [`scripts/record.mjs`](../scripts/record.mjs):

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # or use your installed Chrome: export RECORD_CHANNEL=chrome
node scripts/record.mjs m4.html m4.mp4 12 1920 1080   # 12 seconds at 1080p
```

It opens the page at the size you give, records for that many seconds, and converts to H.264 MP4 with ffmpeg. For a clean result, ask in the prompt for an autoplay camera move or a fixed-length loop (see [prompt guide §5](prompt-guide.md#5-for-a-film-write-the-output-spec-into-the-prompt)), so nothing depends on a mouse.

Want sound? The recording is picture only. Some prompts here ask the model to score the piece and deliver an MP4 with audio ([@cfenghub][cfenghub], a 15-second showreel at 1920×1080 and 60 fps); if you record the page yourself, capture the tab audio, not the microphone.

A note on iteration: this model is happy to work for a long time, and reports of runaway loops are about the coding harness around it, not the API call — one code review spawned six subagents and spent a ¥49 plan's quota in two prompts ([@sthnavy][sthnavy]). When you run through a harness, cap its loops; when you run the API directly, you see every token anyway.

## Run generated code safely

The HTML is code you haven't read. Opening it from disk is usually fine for a single-file page, but it can still load scripts and make network requests. For anything you don't trust, or to run many pages automatically, use a [SandBase Sandbox][sandbox]: an isolated environment with a time limit and no access to your files or keys.

## Share it

Post your video on X with the prompt and mention MiniMax M4. To have it added here, [submit it](https://github.com/sandbase-lab/awesome-m4/issues/new?template=submit-video.yml); accepted posts go into the Lab collection and show up in this list on the next daily sync.

[lab]: https://www.sandbase.ai/lab/ai-videos/m4?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[arena]: https://www.sandbase.ai/arena/text?models=minimax%2Fminimax-m4&utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[keys]: https://www.sandbase.ai/console/keys?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[model]: https://www.sandbase.ai/model/minimax/minimax-m4?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[sandbox]: https://www.sandbase.ai/landing/sandbox?utm_source=github&utm_medium=docs&utm_campaign=awesome-m4
[breeze]: https://x.com/BreezeOg1/status/2128517959043698877
[alok]: https://x.com/analogalok/status/2128413665326182565
[sparko]: https://x.com/AgentSparko/status/2128716109310308772
[rocket]: https://x.com/supipibbp/status/2128694596339417097
[cfenghub]: https://x.com/cfenghub/status/2128478106339926302
[sthnavy]: https://x.com/sthnavy/status/2128661388222702053
[pelican4]: https://x.com/YxzRainy/status/2128511706733388087
[shitunote]: https://x.com/shitunote/status/2128721672488587690
[phavorable]: https://x.com/Phavorable/status/2128354426352173435
