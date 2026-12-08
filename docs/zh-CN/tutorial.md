# MiniMax M4 教程：从提示词到视频

[English](../tutorial.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

四步把提示词变成 MP4。M4 写网页，你来播放并录制。

## 1. 从喜欢的视频开始

在[合集](../../README.zh-CN.md)里点任意标题，进入它在 [SandBase Lab][lab] 的页面：视频、原帖，以及作者公开的提示词（如果有）。点 **复刻**，Lab 会打开文本竞技场，自动填好帖子内容并选中 MiniMax M4。登录后运行，就能拿到 HTML，并带实时预览。

作者没有公开提示词？这里大多数帖子都没有。照[提示词写法](prompt-guide.md)自己写一条，里面有填空模板。

## 2. 用同一个提示词对比模型

在[文本竞技场][arena]里，在 M4 旁边再加一两个模型——创作者们拿它对比的正是 Claude Opus 5.5、Qwen4 Max 和 GLM-5.4——跑一次。所有模型拿到同样的文字，每个结果都显示花费和耗时。

这个合集里的视频大多是这样产出的：测试对比是最大的分类，而所有同提示词对比都保持提示词完全一致——四款模型同一只 SVG 鹈鹕（[@YxzRainy][pelican4]）、M4 对 Claude Opus 5.5 的 2D 与 3D 两版（[@shitunote][shitunote]）、四款模型同一颗机械核心（[@Phavorable][phavorable]）。只看别人的结论、不在自己的任务上跑一遍，是使用本列表最不可靠的方式；见[对比页](model-comparison.md)。

## 3. 或者直接调用 API

MiniMax M4 在 SandBase 上的模型 ID 是 `minimax/minimax-m4`，兼容 OpenAI，自 2026 年 12 月 3 日起提供。

1. 在[控制台][keys]创建 Key 并导出：`export SANDBASE_API_KEY=sk-sb-...`
2. 把提示词保存为 `prompt.txt`。
3. 运行：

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

- `max_tokens: 128000`：成品页面动辄几百行——那个涡扇发动机剖面图返回了 1,100 多行（[@BreezeOg1][breeze]）——而模型用于思考的 token 也占同一份额度。额度给小了，你会拿到被截断的文件，而且照样为这些 token 付费。
- `--max-time 900`：长页面要跑好几分钟，而这个模型在 harness 里的运行被记录为 2 小时 40 分（[@analogalok][alok]）。如果提示词要求的是整支片子，调大的是客户端的超时，不是模型。
- `sed '/^```/d'` 去掉模型可能加上的 Markdown 代码围栏。
- `usage` 显示计费的 token。价格见[模型页][model]；[@AgentSparko][sparko] 引用的数字是每百万输入 token $0.80、缓存 $0.05、每百万输出 $3.10，上下文 100 万 token——真正付钱时以模型页为准。

用浏览器打开 `m4.html`。一片空白通常是两种情况之一：文件被截断（加大 `max_tokens`），或某个外部资源没加载（要求所有资源内联，见[提示词写法 §1](prompt-guide.md#1-要求一个不含外部资源的独立-html-文件)）。第三种情况是这个模型上很常见的一种：出来的是完全不同的东西——[@supipibbp][rocket] 要的是火箭发射的*视频*，拿到的却是一个全程可操作的发射*页面*。这不是要修的错误：把页面录下来，视频就有了。

### 用 SandBase CLI

同一个调用也可以走 [SandBase CLI](https://www.npmjs.com/package/@sandbaseai/cli)，它同样读取 `SANDBASE_API_KEY`：

```bash
npx -y @sandbaseai/cli@latest inspect minimax/minimax-m4   # 输入字段和价格，免费
jq -n --rawfile prompt prompt.txt '{max_tokens: 128000, messages: [{role: "user", content: $prompt}]}' > input.json
npx -y @sandbaseai/cli@latest run sandbase_minimax_minimax_m4 -f input.json --timeout 900 -o result.json
```

`-o result.json` 保存响应；页面在 assistant 消息里，和 API 一样。

## 4. 把页面录成视频

大多数作者是直接录屏。想每次得到一样的片段，可以用 [`scripts/record.mjs`](../../scripts/record.mjs) 无头录制：

```bash
npm i -D playwright@1.56.1
npx playwright install chromium          # 或使用本机 Chrome：export RECORD_CHANNEL=chrome
node scripts/record.mjs m4.html m4.mp4 12 1920 1080   # 12 秒，1080p
```

它按你给的尺寸打开页面，录指定秒数，再用 ffmpeg 转成 H.264 MP4。想要干净的效果，就在提示词里要求自动镜头运动或定长循环（见[提示词写法 §5](prompt-guide.md#5-要成片就把输出规格写进提示词)），让整个画面不依赖鼠标。

想要声音？录制本身只有画面。这里的有些提示词会让模型自己配乐并交付带音频的 MP4（[@cfenghub][cfenghub]，1920×1080、60 fps 的 15 秒 showreel）；如果你自己录页面，记得捕获标签页音频，而不是麦克风。

关于迭代：这个模型很愿意长时间工作，而那些"跑飞了"的报告说的是外面那层编码 harness，不是 API 调用——一次代码审查开了六个子智能体，两个提示词就烧完了 ¥49 套餐的额度（[@sthnavy][sthnavy]）。走 harness 时自己给循环设上限；直接调 API 时，反正每个 token 你都看得到。

## 安全运行生成的代码

这段 HTML 是你没读过的代码。单文件页面从本地打开通常没问题，但它仍然可以加载脚本、发起网络请求。对于不完全信任的内容，或者要批量运行很多页面，请使用 [SandBase Sandbox][sandbox]：一个有时限、接触不到你的文件和 Key 的隔离环境。

## 分享

把视频发到 X，附上提示词并 @ MiniMax M4。想被收录，就[提交给我们](https://github.com/sandbase-lab/awesome-m4/issues/new?template=submit-video.yml)；通过后会先进入 Lab 合集，下一次每日同步时出现在本列表。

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
