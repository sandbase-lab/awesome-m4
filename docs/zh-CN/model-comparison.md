# MiniMax M4 对比 Claude Opus 5.5、Qwen4 Max、GLM-5.4 和 DeepSeek V4.1 F Max

[English](../model-comparison.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

两类证据，分开呈现：

1. **我们测到的。** Lab [Evals 榜单][evals] 展示 Artificial Analysis 的数据；Lab [Pelican Test][pelican] 用同一份固定提示词跑每个模型并给结果打分。样本不大，但所有人的条件一致。
2. **创作者报告的。** 发在 X 上的同提示词对比，附他们自己的耗时和额度。有参考价值，但我们没有验证。

M4 于 2026 年 12 月 3 日发布，本页写于几天之后。这决定了它能说什么：**Lab Evals 榜单上没有任何 MiniMax M4 的行，Pelican Test 上也没有。** 下文所有实测数字说的都是别的模型；所有关于 M4 的数字都来自某位创作者的单次运行。

## 我们测到的：Lab Evals 榜单

**Evals 榜单上没有 MiniMax M4。** 下表读取的是 2026-10-19 的 Artificial Analysis 快照——也就是姊妹项目 [MiniMax M3.1 Flash 列表][m3-repo] 当时发布的读数——早于 M4 发布。本列表没有重新读取榜单，表里没有一行是 M4；它们是 M4 所处的那个竞争格局的参照：

| 模型（榜单上的行） | [智能指数][b-intel] | [编码][b-coding] | [智能体][b-agentic] | [输出速度][b-speed] | [单任务成本][b-cost] |
|---|---|---|---|---|---|
| **MiniMax M4** | **不在榜上** | — | — | — | — |
| MiniMax-M3（上一代） | 29.2（695 中第 130） | 58.6（258 中第 86） | 29.5（167 中第 64） | 122 tok/s（371 中第 136） | $0.508（190 中第 99） |
| Claude Opus 5.5 (Max) | 57.6（第 1） | 不在榜上 | 不在榜上 | 98 tok/s（第 187） | $5.98（第 188） |
| Gemini 4 Argon (High) | 52.6（第 9） | — | — | 不在榜上 | $1.99（第 158） |
| GPT-6.1 Sol (Max) | 51.8（第 13） | — | — | 60 tok/s（第 281） | $0.724（第 112） |
| DeepSeek V4.1 Flash 1017 (Max) | 45.1（第 36） | — | — | 230 tok/s（第 33） | $0.262（第 74） |
| Kimi K3 (Max) | 43.6（第 45） | 76.2（第 20） | 50.0（第 22） | 42 tok/s（第 337） | $2.00（第 159） |
| GLM-5.3 (Max) | 44.8（第 38） | 74.8（第 29） | 53.1（第 8） | 95 tok/s（第 194） | $2.01（第 160） |
| Claude Haiku 5.5 (Max) | 43.4（第 46） | — | — | 232 tok/s（第 31） | $0.213（第 67） |

就按它本来的样子读：2026 年 10 月的格局。MiniMax 上一代模型在智能指数上比 DeepSeek V4.1 Flash 1017 低 16 分，比 Opus 5.5 低 28 分。这只能说明 M4 从哪里出发，不能说明它落在哪里。还要注意，这些行早于创作者拿来对比 M4 的好几款模型——Qwen4 Max 和 GLM-5.4 在这里根本没有行，而 DeepSeek 那一行是 1017 这个 checkpoint，不是下文帖子里的 "V4.1 F Max"。

## 我们测到的：Lab Pelican Test

[Pelican Test][pelican] 让每个模型画一只骑自行车的鹈鹕，一次静态、一次动画（轮子转、腿蹬踏板，只用 CSS/SMIL），把页面渲染成 PNG，再由一个 LLM 裁判打 0–5 分。这是自己拿到一个数字最便宜的方式。

**上面还没有 MiniMax M4 这一行。** 这里有几位创作者自己跑过鹈鹕（[@YxzRainy][pelican4]、[@shitunote][shitunote]），但那是 X 上的人工对比帖，不是计分渲染，所以归入下一节。把固定提示词在[竞技场][pelican-run]里跑一遍，下一行可能就是你的。

## 创作者报告的

本节每一条都是某位创作者、某个提示词的一次运行。时间和额度按原帖；没有人公布 M4 单条视频的美元成本，所以这里一个都不列。点链接可以看成品。

| 创作者 | 任务 | M4 | 对手 | 创作者结论 |
|---|---|---|---|---|
| [@YxzRainy][pelican4] | SVG 鹈鹕骑自行车，2D 动画，四款模型同一提示词 | 6 分 31 秒，最快 | Qwen4 Max 8 分 29 秒 · GLM-5.4 13 分 07 秒 · DeepSeek V4.1 F Max 16 分 57 秒 | M4 速度第一，鹈鹕还带条鱼；Qwen 的结果"最惊艳且效果最好" |
| [@shitunote][shitunote] | 鹈鹕，2D SVG 与 3D，两句一句话提示词 | 代码生成动效上"略强一点" | Claude Opus 5.5 | 这类工作"Claude Opus 5.5 可以被替换了" |
| [@seveibar][seveibar] | "Design a low-cost handheld audio recorder…" | "稍好一点" | 另一款模型，帖子未点名 | "旗鼓相当"；重跑一次结果差别很大 |
| [@Phavorable][phavorable] | 发光的三层机械核心，四款模型 | — | Fable 5.2 · Claude Opus 5.5 · Gemini 4 Neon | 早期访问测试者，"30 多次自己的 3D 测试"；帖子四张图并排 |
| [@analogalok][alok] | 长时间自主编码 | 连续写代码 2 小时 40 分 | — | 另外测了 MiniMax H3：8 分钟出 15 秒 2K（2560×1440）、原生立体声的视频——那是视频模型，不是 M4 |
| [@sthnavy][sthnavy] | 在 MiniMax Code 里做一次代码审查 | ¥49 套餐两个提示词烧完；6 个子智能体，没走到 UI 检查就中断 | — | "问题有一半在 MiniMax Code 的 harness"；同样的权重换个地方跑表现不同 |
| [@zeng_wt][zeng] | 一秒钟互联网的电影感数据短片，提示词很简单 | 2 分 22 秒成片，"自主写代码、渲染并配乐" | — | "seriously impressive"（相当惊艳） |
| [@BreezeOg1][breeze] | 涡扇发动机剖面，一次生成，全部用代码 | 1,100 多行，约 25.4 万三角面 | — | 认为奏效的是按工作顺序列出各部件 |
| [@AgentSparko][sparko] | 单个提示词做出完整 Three.js 场景 | 引用 100 万上下文、每百万输入 $0.80 / 缓存 $0.05 / 输出 $3.10 | — | 权重"稍后公开" |
| [@derek_wall90176][derek] | 一句话：用 Three.js 做《时间的尽头》3D 交互网页 | 611 KB 单文件，无贴图、无视频 | — | "太震撼了" |
| [@op7418][op7418] | 可交互的 3D 磁带录音机 | 纯 HTML 单文件，不依赖外部图片、字体、模型资源 | — | 提示词放在视频最后 |
| [@cfenghub][cfenghub] | 给动效设计师的 15 秒 showreel | 1920×1080、60 fps、配乐，交付 MP4 | — | 以 M4 官方推广动效作品的形式呈现 |
| [@supipibbp][rocket] | "请帮我做一个火箭发射的3d 视频" | 返回的是可操作的发射页面，不是片子 | — | 自嘲：他要看发射，不是要发射 |

两类来源合起来说明什么：

- **有数字支撑的只有速度。** 同一份提示词、四款模型，M4 用 6 分 31 秒，其余是 8 分 29 秒、13 分 07 秒、16 分 57 秒（[@YxzRainy][pelican4]）。一个提示词、一天、一位创作者。
- **质量结论随任务而变。** [@shitunote][shitunote] 认为 M4 在代码生成动效上比 Claude Opus 5.5 "略强一点"；[@seveibar][seveibar] 的录音笔测试"旗鼓相当"，M4"稍好一点"，而且重跑结果就变了；[@Phavorable][phavorable] 发了四款模型的机械核心对比但没有点名赢家。没有人声称全面领先，也没有人测过。
- **最响的抱怨是单次运行的成本，不是单个成品的质量。** "雷霆大思考"和两个提示词烧完 ¥49 套餐（[@sthnavy][sthnavy]）说的都是循环，而那篇帖子把一半原因归到 harness。标价本身不高——按 [@AgentSparko][sparko]，每百万输入 token $0.80、输出 $3.10、缓存 $0.05——所以一个"太贵"的页面，通常是跑太多次的页面。

## 重跑一次再相信对比

上文每一条质量结论都是单一提示词的单一运行，有两位创作者自己也这么说：[@seveibar][seveibar] 看着结果在重跑时变了，[@sthnavy][sthnavy] 认为差距有一半来自 harness 而不是权重。自己跑一遍：把提示词粘到 [Lab 文本竞技场][arena]，选两三个模型；或者按[教程](tutorial.md)用 API。想要一个实测数字而不是意见，就跑 Pelican Test 的固定提示词，等[榜单][pelican]上出现 M4 这一行。

## 更多实测

- [Lab Evals 榜单][evals]——Artificial Analysis 数据。引用任何一行之前，先搜 "MiniMax" 并确认快照日期。
- [Lab Pelican Test][pelican]——同一提示词、同一评分方式，画作直接展示。
- [SandBase Lab 上的全部 AI 视频合集][collections]——其他模型的同类列表，包括 [MiniMax M3.1 Flash][m3-repo] 和 [DeepSeek V4.1 Flash 1017][ds-repo]。

---

Lab 数据：[Evals 榜单][evals] 与 [Pelican Test][pelican]（各行引自姊妹项目在 Artificial Analysis 2026-10-19 快照上的读数；两者都没有 MiniMax M4 的行）。创作者数据：他们本人的帖子，已附链接，未经我们独立验证。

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
