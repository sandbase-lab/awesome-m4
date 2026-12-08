"""Every model-specific value for this list. The other scripts are generic and read from here."""
import os

ORIGIN = os.environ.get('LAB_ORIGIN', 'https://www.sandbase.ai').rstrip('/')
SITE = 'https://www.sandbase.ai'  # public links in READMEs and docs always use the canonical host

SLUG = 'm4'
REPO = 'sandbase-lab/awesome-m4'

CFG = dict(
    slug=SLUG,
    kind='code',  # the collection's recreate.kind: the model writes a web page, not a clip
    name='MiniMax M4',
    short='M4',  # how the prose refers to the model after the first mention
    vendor='MiniMax',
    model_id='minimax/minimax-m4',
    repo=REPO,
    repo_url=f'https://github.com/{REPO}',
    campaign='awesome-m4',
    lab_collection=f'{SITE}/lab/ai-videos/{SLUG}',
    lab_data=f'{ORIGIN}/lab/data/ai-videos/{SLUG}.json',
    media_prefix=f'{SITE}/lab/media/x/{SLUG}/',
    model_page=f'{SITE}/model/minimax/minimax-m4',
    arena=f'{SITE}/arena/text?models=minimax%2Fminimax-m4',
    evals=f'{SITE}/leaderboards',
    pelican=f'{SITE}/arena/pelican-test',
    keys=f'{SITE}/console/keys',
    sandbox=f'{SITE}/landing/sandbox',
    lab_home=f'{SITE}/lab/',
    all_collections=f'{SITE}/lab/ai-videos',
    user_agent=f'awesome-m4-sync/1.0 (+https://github.com/{REPO})',
    html_out='m4.html',
    # Budget for the examples in the README and the tutorial. Reasoning tokens come out of
    # max_tokens, and launch-day runs on this model were long (one creator reports 2h 40m of
    # coding, @analogalok), so the example leaves room for a long page. No published cap was
    # available from `sandbase inspect minimax/minimax-m4` when this list was built, so
    # max_tokens_limit stays None rather than quoting another model's ceiling.
    max_tokens=128000,
    max_tokens_limit=None,
    # Reported by @AgentSparko's launch post ("1M context"), not by a vendor card on SandBase.
    context_length=1000000,
    guide_patterns=7,  # numbered sections in docs/prompt-guide.md
    banner_title='Awesome MiniMax M4',
    banner_sub='Videos · prompts · tutorial · model comparison',
    # Finished pieces only on the banner: no comparisons or other models' names. "m4" is in
    # here on purpose — a poster whose title names the model is usually a test, not a piece.
    banner_skip=('vs', 'versus', 'comparison', 'compar', 'benchmark', 'test', 'opus', 'sonnet',
                 'haiku', 'gpt', 'gemini', 'argon', 'deepseek', 'kimi', 'grok', 'qwen', 'glm', 'm4'),
    not_affiliated={'en': 'Not affiliated with or endorsed by MiniMax.', 'zh-CN': '与 MiniMax 无隶属或背书关系。'},
    # No SandBase blog post on this model existed when the list shipped. build_readme.py skips
    # the reading section while this is empty — do not invent links here.
    reading=[],
)

# README and prompt-index copy. Placeholders in {braces} are filled by build_readme.py
# ({name}, {short}, {model_id}, {html_out}, links such as {lab_stats} or {model_page}, counts {n}/{a}/{p}).
# Every fact here traces to facts.json for this collection, a linked creator post, or the Lab
# boards as read by the sibling MiniMax M3.1 Flash list (Artificial Analysis snapshot
# 2026-10-19). MiniMax M4 has no Evals or Pelican Test row yet, and this file never claims otherwise.
COPY = {
    'en': {
        'switch': 'English · [简体中文](README.zh-CN.md)',
        'tagline': 'A curated list of **MiniMax M4 examples**: videos, prompts and demos made with MiniMax-M4, the code model MiniMax released on December 3, 2026. Three.js and WebGL 3D scenes, SVG and canvas animation, motion graphics, data films and playable browser games, most of them written as one self-contained HTML page from a prompt, each one credited to its creator and linked to the original post.',
        'alt': 'Awesome MiniMax M4: videos, prompts, tutorial and model comparison',
        'stats': '**{n} videos** from **{a} creators** · **{p}** with the creator\'s prompt · synced daily from [SandBase Lab]({lab_stats})',
        'start': 'Start here',
        'start_rows': [
            ('Watch the videos', '[Browse by category](#contents) below, or [play them full-size on SandBase Lab]({lab_quickstart})'),
            ('Copy a prompt', '[Prompt index](docs/prompts.md): every video that comes with its prompt'),
            ('Write your own prompt', '[Prompt guide](docs/prompt-guide.md): {guide_patterns} patterns and a fill-in template'),
            ('Make a video', '[Tutorial](docs/tutorial.md): prompt → HTML → MP4, with the API, the CLI and a recording script'),
            ('Pick a model', '[MiniMax M4 vs. Claude Opus 5.5, Qwen4 Max, GLM-5.4 and DeepSeek V4.1 F Max](docs/model-comparison.md)'),
            ('Try it now', '[Run MiniMax M4 in the Lab arena]({arena_quickstart}), next to other models'),
        ],
        'goal': 'I want to…', 'where': 'Go to',
        'how': 'Click a preview to play the video. Click a title for the post, the prompt and **Recreate** on SandBase Lab. **@handle** links to the creator\'s post on X.',
        'contents': 'Contents',
        'featured': 'Featured',
        'show_all': 'Show all {n}',
        'recreate': 'Recreate a video with {name}',
        'recreate_body': [
            'Every video page on [SandBase Lab]({lab_recreate}) has a **Recreate** button: it sends the post to {short} in the Lab text arena and returns the code, ready to play in the browser.',
            '',
            'With the API, {name} is `{model_id}` on SandBase (OpenAI-compatible), the id it has served since it shipped on December 3, 2026. Put a prompt in `prompt.txt`, create a key in the [console]({keys}), and run:',
        ],
        'recreate_after': 'Open `{html_out}` in a browser, or run it in a [SandBase Sandbox]({sandbox}) to keep generated code isolated. The example asks for 128,000 tokens because launch-day pages were long and reasoning shares that budget; raise it rather than accept a truncated file. Full walkthrough: [tutorial](docs/tutorial.md). Pricing: [model page]({model_page}).',
        'prompt_tag': 'prompt',
        'more': '**[See all {n} on SandBase Lab →]({lab_section})**',
        'faq': 'FAQ',
        'faq_items': [
            ('What is MiniMax M4?', 'MiniMax-M4 is MiniMax\'s code model, released on December 3, 2026; early testers knew it under the nickname M78 ([@zeng_wt][zeng]). On SandBase it is `{model_id}`. Limit and price figures for this list come from creators rather than a populated vendor card: [@AgentSparko][sparko] reports a 1M-token context, $0.80 per million input tokens, $0.05 cached and $3.10 per million output tokens, with weights "coming later" — cite his post, not a spec sheet, until MiniMax publishes them.'),
            ('How are these MiniMax M4 videos made?', 'The model doesn\'t render video. It writes a web page (HTML with Three.js, WebGL, Canvas or SVG), and the creator records the page playing. Sometimes the creator asks for a video and gets a page anyway: [@supipibbp][rocket] asked in one sentence for a rocket launch "3d video" and received a fully operable launch page. See the [tutorial](docs/tutorial.md).'),
            ('Where do I find the prompt for a video?', 'Videos tagged **prompt** come with the creator\'s prompt on their Lab page. The [prompt index](docs/prompts.md) lists all of them. Only a minority of the posts here shipped with a prompt, so treat the index as the complete set, not a sample.'),
            ('How do I write a good MiniMax M4 prompt?', 'Ask for one self-contained HTML file, name the renderer (Three.js, WebGL, Canvas or SVG), keep the brief to a sentence or two unless you need figures, and write the output spec into the prompt when you want a film — resolution, frame rate, duration, where the cuts land. Details and a template: [prompt guide](docs/prompt-guide.md).'),
            ('How do I use the MiniMax M4 API?', 'On SandBase the model id is `{model_id}` on the OpenAI-compatible `/v1/chat/completions` endpoint. One key works for every model. See [Recreate](#recreate) and the [model page]({model_page}).'),
            ('Is MiniMax M4 better than Claude Opus 5.5, Qwen4 Max, GLM-5.4 or DeepSeek V4.1 F Max?', 'Creators disagree, and every number is a single run. On a four-model SVG pelican, [@YxzRainy][pelican4] put {short} first on speed at 6:31 against Qwen4 Max at 8:29, GLM-5.4 at 13:07 and DeepSeek V4.1 F Max at 16:57, while calling Qwen\'s pelican the best-looking. [@shitunote][shitunote] judged {short} "slightly stronger" than Claude Opus 5.5 at code-driven motion; [@seveibar][seveibar] called the field "neck and neck" with {short} "a bit better". There is no measured answer yet: the Lab [Evals boards]({evals}) and [Pelican Test]({pelican}) have no MiniMax M4 row. Details: [model comparison](docs/model-comparison.md).'),
            ('How much does one video cost?', 'No creator in this collection published a per-video dollar figure, so do not invent one. The concrete number that exists is a quota, not a price: [@sthnavy][sthnavy] reports the ¥49 plan being burned "in two prompts" while everyone was roasting the model for overthinking. The list price that does exist comes from [@AgentSparko][sparko]: $0.80 per million input tokens, $0.05 cached, $3.10 per million output tokens. Check the [model page]({model_page}) for the billed rate.'),
            ('Can I reuse these videos?', 'No, not by default. They belong to their creators. See [MEDIA-RIGHTS](MEDIA-RIGHTS.md).'),
        ],
        'contribute': 'Suggest a video',
        'contribute_body': 'Know a MiniMax M4 creation that should be here? [Open a submission]({repo_url}/issues/new?template=submit-video.yml) with the original X post. Accepted posts are added on SandBase Lab and show up here on the next daily sync. If this list helped you, a ⭐ helps others find it.',
        'credits': 'Credits & rights',
        'credits_body': [
            'Every video, prompt and post belongs to its creator. Cards credit the author and link to the original post. The MIT license covers this repository\'s scripts only. To correct a credit or remove a video, see [MEDIA-RIGHTS](MEDIA-RIGHTS.md).',
            '{not_affiliated}',
        ],
        'footer': 'Maintained by [SandBase Lab]({lab_home}) · [All AI video collections]({all_collections})',
        'p_title': 'MiniMax M4 prompts',
        'p_switch': 'English · [简体中文](zh-CN/prompts.md) · [← Back to the collection](../README.md)',
        'p_intro': '{n} MiniMax M4 videos whose creators shared the prompt. Open one to read the prompt, watch the video and **Recreate** it with {short} on SandBase Lab. New to prompting {short}? Start with the [prompt guide](prompt-guide.md).',
        'p_note': 'Each entry quotes the creator\'s post as published on X. Some creators describe the task, some put the prompt in a reply and some only show the output: open the post on X to read the thread. Posts keep the creator\'s language.',
        'p_watch': 'Watch',
        'p_open': 'Recreate on SandBase Lab',
    },
    'zh-CN': {
        'switch': '[English](README.md) · 简体中文',
        'tagline': '精选 **MiniMax M4 案例**合集：用 MiniMax-M4（MiniMax 于 2026 年 12 月 3 日发布的代码模型）做出的视频、提示词和演示。包括 Three.js 与 WebGL 3D 场景、SVG 与 Canvas 动画、动效、数据短片和可在浏览器里玩的游戏，大多是模型根据提示词写成的单文件网页，均注明作者并链接原帖。',
        'alt': 'Awesome MiniMax M4：视频、提示词、教程和模型对比',
        'stats': '共 **{n} 条视频**，来自 **{a} 位创作者** · **{p} 条**附作者提示词 · 每天从 [SandBase Lab]({lab_stats}) 同步',
        'start': '从这里开始',
        'start_rows': [
            ('看视频', '在下方 [按分类浏览](#contents)，或 [在 SandBase Lab 大屏播放]({lab_quickstart})'),
            ('复制提示词', '[提示词索引](docs/zh-CN/prompts.md)：所有附带提示词的视频'),
            ('自己写提示词', '[提示词写法](docs/zh-CN/prompt-guide.md)：{guide_patterns} 条写法和一个填空模板'),
            ('做一个视频', '[教程](docs/zh-CN/tutorial.md)：提示词 → HTML → MP4，含 API、CLI 调用和录屏脚本'),
            ('选模型', '[MiniMax M4 对比 Claude Opus 5.5、Qwen4 Max、GLM-5.4 和 DeepSeek V4.1 F Max](docs/zh-CN/model-comparison.md)'),
            ('马上试试', '[在 Lab 竞技场运行 MiniMax M4]({arena_quickstart})，和其他模型并排对比'),
        ],
        'goal': '我想…', 'where': '去这里',
        'how': '点击预览图播放视频；点击标题前往 SandBase Lab 查看原帖、提示词，并一键 **复刻**；**@作者** 链接到 X 原帖。',
        'contents': '目录',
        'featured': '精选',
        'show_all': '展开全部 {n} 条',
        'recreate': '用 {name} 复刻视频',
        'recreate_body': [
            '[SandBase Lab]({lab_recreate}) 的每个视频页都有 **复刻** 按钮：在 Lab 文本竞技场把帖子内容发给 {short}，返回可在浏览器直接播放的代码。',
            '',
            '用 API 的话，{name} 在 SandBase 上的模型 ID 是 `{model_id}`（兼容 OpenAI），自 2026 年 12 月 3 日发布起就是它。把提示词写进 `prompt.txt`，在 [控制台]({keys}) 创建 Key，然后运行：',
        ],
        'recreate_after': '用浏览器打开 `{html_out}`，或在 [SandBase Sandbox]({sandbox}) 中运行，让生成的代码保持隔离。示例给到 128000 token，因为发布当天的页面都很长，推理 token 也占这份额度；宁可调大，也不要接受被截断的文件。完整步骤见 [教程](docs/zh-CN/tutorial.md)，价格见 [模型页]({model_page})。',
        'prompt_tag': '提示词',
        'more': '**[在 SandBase Lab 查看全部 {n} 条 →]({lab_section})**',
        'faq': '常见问题',
        'faq_items': [
            ('MiniMax M4 是什么？', 'MiniMax-M4 是 MiniMax 的代码模型，2026 年 12 月 3 日发布；早期测试者用昵称 M78 称呼它（[@zeng_wt][zeng]）。在 SandBase 上它是 `{model_id}`。本列表里的上限和价格数字来自创作者，而不是已经上架的厂商卡片：[@AgentSparko][sparko] 称上下文为 100 万 token，每百万输入 token $0.80、缓存 $0.05、每百万输出 token $3.10，权重"稍后公开"——在 MiniMax 正式公布之前，请引用他的帖子，而不是当成规格表。'),
            ('这些 MiniMax M4 视频是怎么做出来的？', '模型并不直接渲染视频。它写出一个网页（用 Three.js、WebGL、Canvas 或 SVG 的 HTML），作者再把页面播放过程录下来。有时作者要的是视频，拿到的却是页面：[@supipibbp][rocket] 用一句话要一个火箭发射的"3d 视频"，结果得到一个全程可操作的发射页面。见 [教程](docs/zh-CN/tutorial.md)。'),
            ('在哪里找到视频的提示词？', '标有 **提示词** 的视频，其 Lab 页面上有作者的提示词。[提示词索引](docs/zh-CN/prompts.md) 列出了全部。这里只有少数帖子附了提示词，所以索引就是完整集合，不是抽样。'),
            ('怎么写好 MiniMax M4 提示词？', '要求输出一个独立的 HTML 文件，点明渲染方式（Three.js、WebGL、Canvas 或 SVG）；除非需要具体数字，一两句话就够；想要成片时，把输出规格写进提示词——分辨率、帧率、时长、切点落在哪里。详细写法和模板见 [提示词写法](docs/zh-CN/prompt-guide.md)。'),
            ('怎么调用 MiniMax M4 API？', '在 SandBase 上模型 ID 是 `{model_id}`，使用兼容 OpenAI 的 `/v1/chat/completions` 接口，一个 Key 调用所有模型。见 [复刻](#recreate) 和 [模型页]({model_page})。'),
            ('MiniMax M4 比 Claude Opus 5.5、Qwen4 Max、GLM-5.4 或 DeepSeek V4.1 F Max 更强吗？', '创作者意见不一致，而且每个数字都只是单次运行。在四款模型的 SVG 鹈鹕上，[@YxzRainy][pelican4] 认为 {short} 速度第一：6 分 31 秒，Qwen4 Max 8 分 29 秒、GLM-5.4 13 分 07 秒、DeepSeek V4.1 F Max 16 分 57 秒，但同时说 Qwen 的鹈鹕最好看。[@shitunote][shitunote] 认为 {short} 在代码生成动效上比 Claude Opus 5.5 "略强一点"；[@seveibar][seveibar] 说几款模型"旗鼓相当"，{short} "稍好一点"。目前没有实测结论：Lab [Evals 榜单]({evals}) 和 [Pelican Test]({pelican}) 上都没有 MiniMax M4 这一行。详见 [模型对比](docs/zh-CN/model-comparison.md)。'),
            ('做一个视频要花多少钱？', '本合集里没有创作者公布单条视频的美元成本，所以这里不编一个。真正存在的具体数字是额度而不是价格：[@sthnavy][sthnavy] 说大家对模型"雷霆大思考"的吐槽声中，¥49 套餐"两个提示词就烧完了"。明确标价来自 [@AgentSparko][sparko]：每百万输入 token $0.80、缓存 $0.05、每百万输出 token $3.10。实际计费价格以 [模型页]({model_page}) 为准。'),
            ('可以转用这些视频吗？', '默认不可以，视频归作者所有。见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。'),
        ],
        'contribute': '推荐作品',
        'contribute_body': '发现了应该收录的 MiniMax M4 作品？附上 X 原帖 [提交给我们]({repo_url}/issues/new?template=submit-video.yml)。通过后会先加入 SandBase Lab，下一次每日同步时出现在这里。觉得有用的话，点个 ⭐ 能让更多人看到。',
        'credits': '致谢与权利',
        'credits_body': [
            '所有视频、提示词和帖子归作者所有。每张卡片都注明作者并链接原帖。MIT 许可证只覆盖本仓库的脚本。更正署名或下架视频请见 [MEDIA-RIGHTS](MEDIA-RIGHTS.md)。',
            '{not_affiliated}',
        ],
        'footer': '由 [SandBase Lab]({lab_home}) 维护 · [全部 AI 视频合集]({all_collections})',
        'p_title': 'MiniMax M4 提示词',
        'p_switch': '[English](../prompts.md) · 简体中文 · [← 返回合集](../../README.zh-CN.md)',
        'p_intro': '共 {n} 条 MiniMax M4 视频，作者公开了提示词。打开即可查看提示词、观看视频，并在 SandBase Lab 上用 {short} 一键 **复刻**。第一次写 {short} 提示词？先看 [提示词写法](prompt-guide.md)。',
        'p_note': '每条都按 X 上发布的原文引用作者帖子。有的作者只描述任务，有的把提示词放在回复里，有的只展示成品，请打开 X 原帖查看讨论串。帖子原文保留作者语言。',
        'p_watch': '观看',
        'p_open': '在 SandBase Lab 复刻',
    },
}

# Labels mirror shared/ai-videos.ts VIDEO_CATEGORIES in the Lab repo.
CATEGORIES = {
    '3d-scene': ('3D scenes', '3D 场景'),
    'motion-graphics': ('Motion graphics', '动效'),
    'game': ('Games', '游戏'),
    'ui-demo': ('Product UI', '产品界面'),
    'particles': ('Particles & shapes', '粒子与形状'),
    'data-viz': ('Charts & diagrams', '图表图解'),
    'kinetic-type': ('Kinetic type', '文字动效'),
    'explainer': ('Explainers', '讲解'),
    'launch-film': ('Launch films', '发布片'),
    'short-film': ('Short films', '短片'),
    'music-video': ('Music videos', '音乐视频'),
    'anime': ('Anime', '动画'),
    'action': ('Action', '动作'),
    'ad': ('Ads', '广告'),
    'comparison': ('Tests & comparisons', '测试对比'),
    'showcase': ('Model showcases', '模型展示'),
}


def utm(medium, content=None):
    q = f'utm_source=github&utm_medium={medium}&utm_campaign={CFG["campaign"]}'
    return q + (f'&utm_content={content}' if content else '')
