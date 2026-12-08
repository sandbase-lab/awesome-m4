# MiniMax M4 提示词写法：如何为视频提示 M4

[English](../prompt-guide.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)

MiniMax M4 不直接输出视频。它写代码——用 Three.js、WebGL、Canvas 或 SVG 的 HTML 页面——作者再把页面播放过程录下来。下面的写法来自本合集里作者随视频公开的提示词。合集还很年轻，有些写法只建立在一条帖子上；每条都注明了依据，随着更多提示词被公开，这份指南也会跟着长。

有一点会影响所有提示词：这个模型在回答之前会工作很久。[@analogalok][alok] 形容它"busy coding for 2h 40m"（连续写代码 2 小时 40 分）；[@sthnavy][sthnavy] 说一次代码审查请求催生了六个子智能体，两个提示词就把 ¥49 套餐的额度烧完了。无论要求什么，都要为整次运行留预算，而不只是提示词本身。

## 1. 要求一个不含外部资源的独立 HTML 文件

这里效果最好的作品都是双击就能打开的单文件。把这一点写在第一句，并说明不许拉取任何东西：

- "纯 Html 单文件 / 不依赖任何外部图片、字体、模型资源"——一个完全可交互的 3D 磁带录音机（[@op7418][op7418]）。
- "build a cinematic cutaway of a turbofan jet engine in a single HTML file. No models, no textures, everything made in code"（用单个 HTML 文件做一个电影感的涡扇发动机剖面图，不用模型、不用贴图，全部用代码生成）（[@BreezeOg1][breeze]）。
- 一个 611 KB、双击就开的网页，不是贴图、不是视频（[@derek_wall90176][derek]）。

这条和 §4 配合：模型取不到任何素材时，画面上每个表面都得自己造出来——本列表大部分的视觉质量就来自这里。

## 2. 指明渲染方式，别只说"3D"

同一个场景在 Three.js、SVG 和 WebGL 里差别很大，而模型会照你点的那一种做：

- Three.js 用来做可交互的 3D 页面："用 Three.js 做一个主题是《时间的尽头》的 3D 交互网页"（[@derek_wall90176][derek]）；一个提示词做出完整 Three.js 场景（[@AgentSparko][sparko]）。
- SVG 用来做需要文件小、录制干净的 2D 动画——下面那个鹈鹕对比的两边都是 SVG（[@YxzRainy][pelican4]、[@shitunote][shitunote]）。
- 两种都要，就两种都写："生成一个鹈鹕骑自行车svg动画，以h5页面展示"是 2D 版，"生成一个鹈鹕骑自行车的3D动画"是 3D 版，一次跑完（[@shitunote][shitunote]）。

## 3. 一句话也是合格的提示词

M4 能从很少的信息补出很多东西，这里传播最广的成果都来自一句话：

- "请帮我做一个火箭发射的3d 视频"，结果得到的是一个全程可操作的发射页面，而不是一段片子（[@supipibbp][rocket]）——作者自己的玩笑是：他要的是"看火箭发射"，不是"我要发射火箭"。
- 磁带录音机的全部要求：一个文件里做出可交互的 3D 磁带机（[@op7418][op7418]）。
- [@zeng_wt][zeng] 只打了 "Make a cinematic video sho…"，模型就"自主写代码、渲染并配乐，用真实数据做出 2 分 22 秒的短片"。

短提示词得到的是模型的选择，不是你的。当这些选择重要时——数量、时长、镜头路径——就把它们写下来（见 §5）。

## 4. 要求真实结构，而不是一层贴图

经得起放大的作品，都是提示词要求了一个有零件的系统的那些。[@BreezeOg1][breeze] 按工作顺序要求发动机——"fan, compressor stages, combustor, turbine, nozzle"（风扇、压气机级、燃烧室、涡轮、尾喷口）——拿到了 1,100 多行代码和约 25.4 万个三角面，全部生成。[@derek_wall90176][derek] 只给了一个主题，得到的场景完全由代码搭建。

可操作的版本：点名各个部件和它们的顺序，说明每个部件做什么，并要求所有表面内联生成。只说"发动机"的模型画一个形状；说了"风扇、压气机、燃烧室、涡轮、尾喷口，从前到后"的模型造一台机器。

## 5. 要成片，就把输出规格写进提示词

如果交付物是视频，就把提示词当分镜表写。这是本合集里最明确的一条——为一位动效设计师做 15 秒简历 showreel（[@cfenghub][cfenghub]）：

> 用代码编排并渲染画面，把几何形变、动态排版、镜头推进和转场串成一段完整表演。以 1920×1080、60 fps 输出，配原创节拍，把关键切换落在乐句上，结尾利落收束。交付带声音的 MP4 成片。请从头播放导出的母版，检查节拍、切镜和片尾字幕在 15 秒内完整落定。

有四样值得照抄：分辨率与帧率（1920×1080、60 fps）、切点要跟随的音乐结构（"关键切换落在乐句上"）、交付格式（带声音的 MP4），以及完成前对导出母版的自检。这里大多数提示词只要求一个页面，把节奏交给录制；这一条把节奏放进了产物里。

## 6. 给运行留预算，先怀疑 harness 再怀疑模型

发布当天的两份观察都指向同一件事：贵的是模型外面的循环。

- [@analogalok][alok] 在并行测试 MiniMax 其余产品时，测到"2h 40m"的连续编码。
- [@sthnavy][sthnavy] 把"雷霆大思考"的吐槽归到工具链上：一次代码审查开了六个子智能体，还没走到 UI 检查就因额度耗尽而中断；帖子的结论是"问题有一半在 MiniMax Code 的 harness"——同样的权重换个地方跑，表现不一样。

所以：选能完成任务的最短 harness，自己给循环设上限；页面效果差时，先用裸 API 重跑一次再下结论。直接调用还能拿到 token 数，那是唯一诚实的计价方式。

## 7. 先拿同一份提示词跑多个模型，再相信结论

对比是本合集里最大的分类，而有用的对比都保持提示词不变、别的都不动：

- 四款模型、同一只骑自行车的 SVG 鹈鹕：M4 6 分 31 秒，Qwen4 Max 8 分 29 秒，GLM-5.4 13 分 07 秒，DeepSeek V4.1 F Max 16 分 57 秒——速度第一，但作者仍然更喜欢 Qwen 的鹈鹕（[@YxzRainy][pelican4]）。
- M4 对 Claude Opus 5.5，鹈鹕的 2D 和 3D 两个版本，提示词都只有一句话（[@shitunote][shitunote]）。
- 四款模型对一颗发光的三层机械核心，作者在早期访问阶段跑过"30 多次自己的 3D 测试"（[@Phavorable][phavorable]）。
- "Design a low-cost handheld audio recorder"（设计一款低成本手持录音笔）在两款模型上跑，再重跑一次——"旗鼓相当"，M4"稍好一点"，而重跑的结果并不相同（[@seveibar][seveibar]）。

跑之前先把提示词写下来，在[竞技场][arena]里选两三个模型一起跑，读每个面板给出的花费和耗时。单一提示词的单次运行，是能取到的最小样本；本合集里到处都是这种样本。

## 可以直接用的提示词

```text
把 [主题] 做成一个从磁盘直接打开就能跑的独立 HTML 文件。

画面：[风格]，[氛围、光照、配色]。
运动：[什么在动、怎么动]。加载后自动播放 [10] 秒的镜头运动，然后循环。
交互：[拖拽 = …，滚轮 = …，点击 = …，按键 = …]。
结构：[各个部件、顺序，以及每个部件做什么]。

技术：
- 用 [CDN import map 以 ES module 引入 Three.js / 原生 WebGL / 内联 SVG]，不要其他库。
- 不要外部图片、字体、音频：贴图用代码生成，声音用 Web Audio。
- 铺满视口、不出现滚动条、笔记本上 60 fps。
- 完成前打开页面自检：加载零 console 错误，每个操作都可用。
- 只返回完整的 HTML，从 <!DOCTYPE html> 到 </html>，不要省略。
```

想要成片而不是页面，就再加一行 §5 的交付要求：分辨率、帧率、时长、切点落点，以及要不要"交付带声音的 MP4"。

可以到 [Lab 文本竞技场][arena] 里，把这段同时跑在 M4 和其他模型上对比；用 API 的方式见[教程](tutorial.md)。

## 参数设置

- **输出预算。** 长页面需要大的 `max_tokens`，推理 token 也占这份额度。README 里的示例给的是 128000；宁可调大，也不要接受被截断的文件。写这份列表时 `sandbase inspect` 还没有可引用的上限，把额度设到接近上限之前请先看模型页。
- **一次生成 vs. 迭代。** 这里的发布当天成果大多是一次生成，作者把返回的东西直接录下来（[@op7418][op7418]、[@derek_wall90176][derek]、[@supipibbp][rocket]）。需要迭代时，循环发生在编码 harness 里，成本也随之上升（见 §6）。
- **时间。** 预期是几分钟到几小时，而不是几秒。一个实测运行：2 小时 40 分（[@analogalok][alok]）。一个快的：2 分 22 秒的数据短片，在运行内部完成渲染和配乐（[@zeng_wt][zeng]）。

---

引文均为短摘录并注明作者，完整提示词和视频请点链接。中文原文的翻译为我们所做。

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
