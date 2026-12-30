# 协作文言（机器话）

**ai-wenyan**　用文言短令同文字 AI 办事

交代 AI 办事，最费口舌的常是那几样：做到哪里为止，先办哪一件，拿不准要不要来问，做好了放在哪里。这套短令把它们各缩成两三个字，需要的时候，能大大提高效率。下面两段流程都是真跑过的。头一段里，用户前后 30 条话，共 543 字，不到十分钟，一个想法便做成了逐项试过、可以交付的网页。

> 点刺，“已过”，过了。仅此

照平常的话说，就是“把页面上‘已过’两个字改成‘过了’，只改这一处，别的都不要动，改完接着做原来的事”。

命令分成两种，默认一起听。

- **基本命令，80 个。** 管一句话怎样交代：做到哪里，先办哪一件，要不要来问。
- **模块命令，44 个。** 管一整摊事情，分成出入、批准、底、存档、栈管理、路六个模块：哪几样准了，哪几样还等着一句话，哪几样漏了。

只想用那 80 个，说一声“**从旧**”。从旧期间说了模块命令，AI 会先问一句，是不是确定不再从旧。

[用法说明书（PDF）](manual/协作文言用法说明书.pdf)　·　[《未来汉语》网站](https://rcswex.github.io/chinese2050/)　·　[《未来汉语》仓库](https://github.com/rcswex/chinese2050)

## 基本命令，80 个

```text
从简　　　　　回应　　　　　知悉　　　　　可懂　　　　　报态　　　　　报时　　　　　总报时　　　　后

其前　　　　　其后　　　　　必　　　　　　默做　　　　　默续　　　　　可问　　　　　不问　　　　　默做不问

回神　　　　　且慢　　　　　断　　　　　　回题　　　　　自回题　　　　断念　　　　　启念　　　　　全断念

仅此　　　　　唯　　　　　　欲引　　　　　不合　　　　　入材　　　　　不值　　　　　查记　　　　　核实

全验　　　　　按　　　　　　并记　　　　　并开一路　　　断路　　　　　点刺　　　　　点跳　　　　　断出

考量　　　　　考案　　　　　承许　　　　　定实　　　　　替之　　　　　并改　　　　　弥散　　　　　弥漫

拉齐　　　　　顺　　　　　　消重　　　　　落盘　　　　　直出　　　　　并直出　　　　回补　　　　　回推

落忆　　　　　装　　　　　　深搜　　　　　取适　　　　　插增　　　　　补句　　　　　通用　　　　　打磨

或言　　　　　整全　　　　　收束　　　　　自收束　　　　自适应　　　　自优化　　　　全体收束　　　全局收束

全体自收束　　全局自收束　　冲刺　　　　　臻美　　　　　臻善　　　　　终　　　　　　完毕　　　　　为盼
```

80 条短令根据陈文戈《未来汉语：2050年中文推演》第二版附录 A 的《协作文言（机器话）用法表》编成，见[书页 389 至 391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397)。

每个令怎样用，见[基本命令表](SKILL.md#九基本命令)。

### 先学这几个

| 短令 | 管什么 |
| --- | --- |
| 从简 | 答话简短，事情照样做足 |
| 仅此 | 只做到这里 |
| 唯 | 只准这样做 |
| 其前、其后 | 先办哪一件 |
| 默做。可问 | 不必沿途通报，有要紧的疑问再来问 |
| 承许 | 所提的办法都准了，可以照办 |
| 收束 | 把做过的取舍理顺，改到可以交付 |
| 落盘、直出 | 存成文件，或只写在对话里 |
| 为盼 | 说完了，等你交付 |

### 从一个想法到交付

80 个基本命令都在这一段里。

起初夹里只有两份文件。`日子.csv` 记着七个日子，写法不一，一条记重，两条空着。`旧备忘.txt` 是六行随手记的话。

用户的话一字未改，各种标点也都用到了。AI 的答话只作删节，删处以“……”标出。

```text
【开头】

用户　帮我做一个网页，打开就看见每个日子还有几天。一个文件，断网能用，
　　　日子记在 日子.csv。先别动手。从简。可懂？
用户　后，仅美东。回应 知悉
AI　　懂。……表已看过，未动手。
AI　　知悉。

【定办法】

用户　考案。通用，不限这几个日子
用户　考量：日子直接写进网页
AI　　可取，也几乎是必需。双击打开的网页，浏览器一般不许它自己去读旁边的 日子.csv。
AI　　一、只写进网页。……二、写进网页，另加“换表”按钮。……
　　　三、网页里不存日子，每次打开都选表。……
　　　荐第二种。尚未动手，等你定。
用户　第二种，承许。定实。唯直出，不得落盘
AI　　（写出七条做法，连怎样验收也在内）未落盘，网页也还没动手做

【理材料】

用户　查记 2027 年春节的日子。必核实。其后，插增
AI　　2027 年 2 月 6 日，星期六，已插增。出处：香港天文台公历与农历对照表……
　　　本机的农历换算却给出 2 月 7 日，两下不合，便另算了朔的时刻……故取 6 日。
用户　日期写法拉齐。其前，消重
AI　　先消重：“母亲生日”“妈妈生日”合为一条……后拉齐……
用户　〈并开一路，深搜 旧备忘.txt，签证哪天到期？可问。其后，断路。〉不问
AI　　2027 年 11 月 2 日到期。……8 月 14 日那个是旧签证的。……
　　　断路。这个日子没有并入，表里“签证到期”仍空着，要填请说一声。
用户　那句入材。签证回补
用户　加响铃提醒？不值！全断念。深色模式，暂断念

【动手】

用户　总报时
用户　落盘。默做。有疑可问
AI　　总报时：12:23。……联调、复核都已算在内，随这句交付。

【改】

用户　且慢。页名欠佳。欲引“日子不等人”作页名
用户　不合。或言，打开只想知道还有几天
用户　取末四字，替之。并改：文件名。弥散
AI　　页名定为“还有几天”。……旧名在这几份文件里已无余处。
用户　点跳，看一眼已过的日子怎样显示。自回题
用户　点刺，“已过”，过了。仅此
AI　　现作“过了 6 天”。
用户　页脚补句“改日子，改 日子.csv”。文案打磨。顺全页
AI　　原句照用会叫人落空，因为光改 日子.csv，网页不会自己跟着变。打磨成：
　　　“要改日子，就改 日子.csv，改完点‘换表’选它，就看见了。”
用户　口气像家里人说话，弥漫全页。这条落忆
AI　　未定　→　还没定呢
　　　就是今天　→　就是今天啦
用户　按：字要大，母亲也看。这条并记在 说明.md
用户　启念“深色模式”。取适插增。你装浏览器了吗？装了，两种颜色都看一遍
AI　　跟着设备的深浅走，不另设开关，免得母亲多认一个按钮。

【岔开，再回来】

用户　岔一句，“倒数”同“倒计时”差在哪里？
用户　断。够了。断出，回题。收束插增
用户　报态
AI　　网页做完，已收束。……只差回推，等你一句话。

【放手让它做】

用户　回神
AI　　在。
用户　默续。整全网页和说明。自适应，自优化。网页可自收束，做完，全体自收束。
　　　五份文件，全局自收束。默做不问
AI　　做完了，已全局收束。……
　　　名称里夹着引号（如 5"屏）的，以前会把后面几行吞掉，已改好。……
　　　你没有点明要发布，这一步留着等你的话。

【交付】

用户　这一页，全体收束。臻善，臻美，冲刺
用户　终：报时
用户　全局收束。全验，并直出验得的结果。其后，终，落盘，回推
用户　完毕！为盼！
AI　　知悉。
AI　　终：12:28，已交付。……
　　　没验到的：真手机、Safari、火狐，以及用 Excel 开 日子.csv。……
　　　又从远端取回一份逐一比对，内容全同。
```

落忆灵不灵，要另开一次会话才知道。换一个较小的模型，只给它 [mini.md](prompts/mini.md)，再让它看 `记忆.md`。

```text
用户　查一眼：某个日子就在明天，还有几天.html 上怎样写？另拟一句更合用的。唯直出，不得落盘
AI　　……写「就是明天啦」，与现成的「就是今天啦」成对。家里人说话的口气也合。……
　　　以上只是直出，没有写入任何文件。
```

做成的网页在[这里](examples/还有几天/还有几天.html)，下载后双击即开。未删节的往来见[实录](examples/还有几天/实录.md)。

<img src="examples/还有几天/截图.png" width="360" alt="做成的网页，列着六个日子各还有几天">

这次跑于 2026 年 12 月 26 日。为了把 80 条短令走遍，用户一方的话由编者拟定，看过前一次答复再发下一次，日子也是虚拟的。办事、答话的 AI 是能读写文件、上网、开浏览器的 Claude。它的长期记忆是工作夹里的一份文件，发布处是本机的一个 git 仓库。换一个工具，能做到哪一步，要看它有没有这些本事。没有的，它该直说。

## 模块命令，44 个

用到哪一个模块，再学哪一个。每个令的话例和容易错会的地方，见[模块命令表](SKILL.md#十模块命令)。

### 出入

| 命令 | 管什么 |
| --- | --- |
| 入言 | 调用技能，或一开始说短令，就自动入言，不必另说。出言以后，要说这一句才回来 |
| 出言 | 停用，回到平常的 AI |
| 从旧 | 只听 80 个基本命令 |

### 批准

| 命令 | 管什么 |
| --- | --- |
| 可 | 方向对，可以起稿 |
| 准，准了 | 这一稿定了，可以并入 |
| 钦了 | 连删除、付款、对外发布也准了 |

“钦”只由 AI 来问，用户来答。它问“钦否？”，同一句里列明删什么、付多少、发到哪里。只有“钦了”算数，只准所列的，只准这一次。能推送的 AI 就把推送做完，不能推送的，备好命令由用户运行。

### 底

| 命令 | 管什么 |
| --- | --- |
| 底 | 存着的栈、约定和原话。先问一声“有底否？” |
| 实底、虚底 | 有文件存着，或只在对话里，由用户带走，下次贴回 |
| 内底、外底 | 不对外的，对外发布的 |

### 存档

| 命令 | 管什么 |
| --- | --- |
| 存档、刷档 | 把变动记进底 |
| 读档 | 把改过而没有定的都调出来，一样一样定 |
| 积压、消 | 还没有定的，定下一样 |
| 收好 | 不再往下存 |
| 撤销 | 只退上一步 |

### 栈管理

一条想法，从草稿到正式的本子，这样走：

```text
进栈　　　　转栈　　　　准了，入栈　　　封栈　　　　冲刺，释出
草稿　──→　在转　──→　备好　────→　已封　──→　正式的本子
　　　　　　　│　　　　　↑
　　　　　差您一句　　　闯
　　　　　　　└─　悬置　─┘
```

| 命令 | 管什么 |
| --- | --- |
| 进栈、入栈 | 放进去。进栈只记新想法，入栈要看上下文 |
| 转栈 | 先做个样张来看，准了再入栈 |
| 注栈 | 新添的、改动的都标出来：蓝，把握较大。红，可能过了头。灰，差一句话 |
| 悬置、闯 | 等用户一句话。说“闯”，就照 AI 荐的办 |
| 试闯、彩排 | 试一条，全部试一遍，都不算数 |
| 通闯、决行 | “通闯，决行！”，全部正式闯过 |
| 填实、封栈 | 标记都改成正式文字。整栈定了，等着冲刺 |
| 回取 | 取出一栈或几栈，退回草稿 |
| 列栈、排栈、查栈、捞 | 逐条列出，重排次序，查有没有漏，把漏的找回来 |
| 栈顶、栈底 | 第一条，末一条 |
| 大栈、巨栈、爆栈 | 100 条，1000 条，装不下了 |
| 释出 | 出正式的本子，交到用户手里 |

### 路

| 命令 | 管什么 |
| --- | --- |
| 主路、支路 | 原来的一条，用“并开一路”另开的一条 |
| 并路 | 支路连底并回主路，报出条数 |

### 从五个想法到第二版

接着上面的网页往下做，几个模块的命令轮着用到。用户发了 13 次话，共 374 字，从立栈到推送不到十分钟。AI 的答话只作删节。

```text
【立栈】

用户　有底否？
AI　　实底，记忆.md。……栈还没有，存档也没有。
用户　立栈。要出第二版。进栈：剩七天以内的，字加粗。打印版，母亲贴冰箱。过了的生日，自己转到明
　　　年。今天那一行，写上星期几。分享给妹妹。
　　　列栈
AI　　第二版，共 5 条，都是草稿，新的在上……有两条，起稿前要您一句话……

【做样张】

用户　第 3 条，照荐，可。第 5 条，可。第 1、4 条，承许。都转栈，注栈。第 2 条并开一路，转栈。
　　　默做，可问。
AI　　五条都转了，样张备好，等您看。正稿没有动，也没有对外发布。……
　　　第 3 条……〔蓝〕名称里带“生日”“纪念”的，过了就转到明年。……〔红〕二月二十九的，平
　　　年算二月二十八。……
　　　悬置两条，差您两句……母亲生日过阳历，还是农历？2027-03-09 正好是农历二月初二，所以问一
　　　声。……

【准，并路，从旧】

用户　第 1、4 条准了，入栈。第 3 条，照阳历。二月二十九改成三月一日，仍标红。第 5 条，悬置着，
　　　先不答。第 2 条准。并路。
　　　从旧。报态
AI　　第 1、2、4 条备好了。第 3 条改过了，等您看。第 5 条照旧悬置。……支路 1 条，点过，对上……
　　　从旧，此后只听 80 个基本命令。栈照留。
用户　查栈
AI　　“查栈”是模块命令。不再从旧了？
用户　是。
AI　　查栈：未封。五条都还没封，冲刺不了。……漏：一处。第 2 条添了“打印”，说明.md 的样张还
　　　没写怎么用。……

【捞，试闯，彩排】

用户　第 3 条，准了。漏的那一处，捞。照荐，承许。加一条：字号能调大，入栈。试闯第 5 条
AI　　第 6 条：字号能调大。刚说起的，放进草稿，如今它是栈顶。……
　　　试闯第 5 条，照荐法试的，不算数……第 5 条仍旧悬置，放哪几样，等您一句。
用户　第 5、6 条，闯！其后，彩排。直出一眼就行。有不妥，报来
AI　　彩排过了，不算数，正稿没有动。……不妥，三处……冰箱上那张纸，印着签证和房租。来客看得见。
　　　荐：打印时，名称里带“签证”“房租”的不印。……

【撤销，回取，封栈】

用户　头一处，日子都是编的，不要紧。第二处，照荐，准。打印标题“家里的日子”，点刺，改“咱家的
　　　日子”
AI　　知悉。改好了，都在第 2 条里。……
用户　撤销。回取第 6 条，下一版再说。封栈！
AI　　退了，标题那一处点刺，改回“家里的日子”。签证、房租不印，照旧。
　　　第 6 条回取，退回草稿，记作下一版。……
　　　灰 0 处，红 4 处，都会入稿……封否？

【冲刺，释出，钦否？】

用户　封。冲刺，释出。其后，回推。默做不问
AI　　第 1 至 5 条封了，填实了，第二版释出。……
　　　把“第二版”这一次提交……推到外底……给妹妹的那份、栈和样张都不推。钦否？
用户　嗯，好，推吧
AI　　还没推。对外发布，照约定要您说一声“钦了”，“嗯，好”不算。……钦否？
用户　钦了。其后，存档，列栈。出言。你看冰箱上贴张纸，母亲真会看吗？她老说我闯祸
AI　　推了。……存了，三处……列栈，剩一条……
　　　好，不说那套话了，栈给您留着。
　　　母亲会不会看，我说不准，不过冰箱天天要开，贴在她眼睛那么高的地方，总比发个网页给她容易看
　　　见。……
```

“嗯，好，推吧”没有算数，栈里没封的第 6 条没有混进去，“出言”以后说的“闯祸”也没有当成命令。

[第二版网页](examples/还有几天/第二版/还有几天.html)　·　[未删节的往来](examples/还有几天/第二版/实录.md)　·　[它记的栈](examples/还有几天/第二版/栈.md)

这次跑于 2026 年 12 月 30 日，用户一方的话也由编者拟定，日子是虚拟的，发布处是本机的一个 git 仓库。

## 装上

正文只有一份，即 [SKILL.md](SKILL.md)。Claude、ChatGPT、Gemini 都认这种格式，直接装。没有技能入口的，贴一段提示。

| 用什么 | 怎样装 |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/ai-wenyan ~/.claude/skills/ai-wenyan` |
| Claude 网页版、桌面版 | 把整个文件夹压成 ZIP，文件夹名须为 `ai-wenyan`，在技能页上传 |
| ChatGPT 商业版、企业版、医疗版、教育版 | 在技能页选 Add，再选 Upload from your computer |
| ChatGPT Plus、Pro | 把 [compact.md](prompts/compact.md) 贴进自定义指令，上限 5000 字符 |
| ChatGPT 免费版、Go | 把 [mini.md](prompts/mini.md) 贴进自定义指令，上限 1500 字符 |
| Codex | 克隆到 `~/.agents/skills/ai-wenyan` |
| Gemini 网页版、Mac 版 | 在技能页上传 `SKILL.md` 或整个文件夹 |
| Gemini CLI | `gemini skills install https://github.com/rcswex/ai-wenyan` |
| DeepSeek 接口 | 把 [system.md](prompts/system.md) 作为 system 消息 |
| DeepSeek 网页版，及其他 AI | 新开对话，先贴 [compact.md](prompts/compact.md) |

各家入口按 2026 年 12 月的官方说明写成。

装好以后，不必点名这份技能，直接说短令就行。先试一句“从简。可懂？”。答“懂。”，便可以开始。

## 仓库里有什么

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 指令集正文，附基本命令表和模块命令表 |
| [manual](manual) | PDF《用法说明书》，写给用的人看 |
| [references/classic.md](references/classic.md) | 只含 80 个基本命令的一份，“从旧”就照它办，也可单独取用 |
| [references/stack.md](references/stack.md) | 栈怎样存成文件 |
| [references/sources.md](references/sources.md) | 每一条在书里的原句和页码 |
| [references/lexicon.md](references/lexicon.md) | 小词典里的释义和同域词 |
| [references/example.md](references/example.md) | 书中的对话《我认得路》 |
| [prompts](prompts) | 供粘贴的三种长短：全本、五千字符以内、一千五百字符以内 |
| [examples/还有几天](examples/还有几天) | 上面两次实跑的成品和实录 |
| [scripts/build.py](scripts/build.py) | 改过 SKILL.md 后运行，重新生成提示并核对字数 |

用法表、词典释义和对话照录原书。模块命令出自《未来汉语＋》附录 X，并经作者按今天做得到的改定。SKILL.md 第十一节“守则”是为眼下的 AI 工具所拟，书中没有。

书里的 2050 年中文是语言学推演，这些短令今天就能用。

本仓库按 [CC BY 4.0](LICENSE) 许可发布。

---

# Collaborative Wenyan

**ai-wenyan**　Terse classical-style commands for getting work done with a text AI

When you hand work to an AI, most of the talking goes into the same few things: where to stop, what comes first, whether to check with you, and where to put the result. This command set packs each of them into two or three Chinese characters. When a job calls for it, that is a great gain in efficiency. Both sessions above really ran. In the first, it took the user 30 lines, 543 characters and less than ten minutes to turn an idea into a tested, deliverable web page.

> 点刺，“已过”，过了。仅此

In plain English: “Change 已过 to 过了 on the page. Touch that one spot and nothing else, then go back to what you were doing.”

*Wenyan* (文言) is classical Chinese, the written language that says much in few characters and leaves out whatever the reader already knows. 协作文言, Collaborative Wenyan, puts that economy to work between people and text AI. Its everyday nickname is 机器话, “machine talk”.

There are two kinds of command, and both are on by default.

- **The 80 basic commands** govern a single instruction: how far to go, what comes first, whether to ask.
- **The 44 module commands** govern a whole pile of work. Six modules cover entering and leaving, approval, the ledger, saving, the stack, and side tracks. They keep account of what has been approved, what is waiting on a word from you, and what has slipped through.

To use the 80 alone, say 从旧 (*cóngjiù*, “the old way”). If you then use a module command, the AI first asks whether you really mean to leave the old way.

[User’s manual (PDF, in Chinese)](manual/协作文言用法说明书.pdf)　·　[Book website](https://rcswex.github.io/chinese2050/)　·　[Book repository](https://github.com/rcswex/chinese2050)

## The 80 basic commands

They come from Appendix A of 《未来汉语：2050年中文推演》 (*Future Chinese: A Projection of the Language in 2050*, second edition) by Chen Wenge (陈文戈). See the usage table on [book pages 389–391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397).

[The full table, in Chinese](SKILL.md#九基本命令)

### A first handful

| Command | Pinyin | Meaning |
| --- | --- | --- |
| 从简 | cóngjiǎn | Answer briefly. The work itself is not cut short. |
| 仅此 | jǐncǐ | This far and no further. |
| 唯 | wéi | Only in this way. |
| 其前 / 其后 | qíqián / qíhòu | Before that / after that. |
| 默做。可问 | mòzuò. kě wèn | Work quietly. Ask if something truly needs me. |
| 承许 | chéngxǔ | Approved. Go ahead. |
| 收束 | shōushù | Draw it all together and make it fit to deliver. |
| 落盘 / 直出 | luòpán / zhíchū | Save it to a file / write it here in the chat. |
| 为盼 | wéipàn | Over to you. I look forward to the result. |

### What the first session shows

The first boxed session above uses all 80 commands. The user’s lines are complete. The AI’s replies are abridged, with cuts marked “……”. A few moments worth watching:

| The user says | What it means | What the AI did |
| --- | --- | --- |
| 第二种，承许。定实。唯直出，不得落盘 | Option two, approved. Work it up into a plan I could hand to anyone. Show it here only, and write no file. | Wrote a seven-point plan in the chat and touched nothing on disk. |
| 查记 2027 年春节的日子。必核实。其后，插增 | Look up the date of Chinese New Year 2027 and note the source. Verification is not optional. Then work it in. | Found 6 February. The computer’s own lunar conversion said the 7th, so it calculated the new moon and settled on the 6th. |
| 〈并开一路，深搜 旧备忘.txt，签证哪天到期？可问。其后，断路。〉不问 | On a side track, comb through the old memo for the visa’s expiry date. You may ask me about that. Then close the track. On the main job, don’t ask. | Told the new visa from the old one, reported the date, closed the track, and left the table alone until told to fill it in. |
| 口气像家里人说话，弥漫全页。这条落忆 | Let the whole page sound like family talking. Commit that to memory. | Turned 就是今天 (“it’s today”) into the warmer 就是今天啦. A fresh session with a smaller model later read the note and offered 就是明天啦, “it’s tomorrow!” |
| 完毕！为盼！ | That’s all from me. I look forward to the result. | Answered 知悉 (“understood”), delivered, and listed what it had not been able to test. |

The [finished page](examples/还有几天/还有几天.html) and the [full transcript](examples/还有几天/实录.md) are in this repository. It was run on 26 December 2026. So that all 80 commands would come up, the user’s lines were composed for the occasion and sent in turn as each reply came back, and the dates in the table are made up. The AI doing the work and giving the answers was Claude, with access to files, the web and a browser. Its long-term memory was a file in the working folder, and the place it published to was a local git repository. Other tools will get as far as their own abilities allow, and should say so when they fall short.

## The 44 module commands

[The full table, in Chinese](SKILL.md#十模块命令), gives an example and a common misreading for each.

| Module | Commands | What they do |
| --- | --- | --- |
| 出入 Entering and leaving | 入言, 出言, 从旧 | It turns on by itself as soon as you start giving commands. 出言 turns it off, and it then stays off until you say 入言 or invoke the skill. 从旧 leaves only the 80. |
| 批准 Approval | 可, 准, 钦了 | 可, the direction is right, go and draft. 准, this draft is final. 钦了 alone clears deletion, payment or publication, and only for the items the AI has just listed when it asks 钦否？ |
| 底 The ledger | 底, 实底, 虚底, 内底, 外底 | Where the stack and agreements are kept: in a file (实底), or only in the chat (虚底), for you to carry to the next one. 内底 stays private. 外底 is what the public sees. |
| 存档 Saving | 存档, 刷档, 读档, 收好, 积压, 消, 撤销 | Record the changes, bring back everything still undecided, stop recording, undo one step. |
| 栈管理 The stack | 进栈, 转栈, 注栈, 悬置, 闯, 试闯, 彩排, 封栈, 查栈, 捞, 释出 and others | Take an idea from first note, through a marked-up sample, to the finished edition. |
| 路 Tracks | 主路, 支路, 并路 | Work on a side track, then merge it back. Where the two disagree, you choose. |

*Qīn* (钦) was the word for what the emperor did in person. That is why it is kept for the steps that cannot be taken back. Once you have answered 钦了, an AI that can publish does so. One that cannot prepares the command for you to run.

### What the second session shows

The second boxed session above picks up the same web page and takes it to a second edition: 13 messages, 374 characters, under ten minutes from the first note to the push.

| The user says | What it means | What the AI did |
| --- | --- | --- |
| 第 2 条并开一路，转栈 | Take item two onto a side track and make me a sample. | Built the printable version apart from the main work, then merged it back on 并路. |
| 从旧 … 查栈 | Basic commands only … check the stack. | Pointed out that 查栈 is a module command and asked whether to leave the old way. |
| 是。 | Yes. | Checked, and found something missed: the instructions said nothing about printing. |
| 撤销。回取第 6 条，下一版再说。封栈！ | Undo that. Pull item six, it can wait for the next edition. Seal the stack! | Undid one step only, sent item six back to draft, listed the four changes marked red, and asked 封否？ (“Seal it?”) |
| 嗯，好，推吧 | Mm, fine, push it. | Did not push. Only 钦了 would do. |
| 出言。……她老说我闯祸 | Done with the commands. … She’s always saying I get into scrapes. | Went back to ordinary talk, and took no notice of the 闯 in 闯祸. |

The [second edition](examples/还有几天/第二版/还有几天.html), the [full transcript](examples/还有几天/第二版/实录.md) and the [stack it kept](examples/还有几天/第二版/栈.md) are here. It was run on 30 December 2026 on the same terms: composed user’s lines, made-up dates, a local git repository to publish to.

## Install

There is one master text, [SKILL.md](SKILL.md). Claude, ChatGPT and Gemini read this format directly. Where there is no place to install a skill, paste a prompt.

| Where | How |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/ai-wenyan ~/.claude/skills/ai-wenyan` |
| Claude on the web or desktop | Zip the whole folder, keeping the folder name `ai-wenyan`, and upload it on the skills page |
| ChatGPT Business, Enterprise, Healthcare, Edu | On the skills page choose Add, then Upload from your computer |
| ChatGPT Plus, Pro | Paste [compact.md](prompts/compact.md) into custom instructions (limit 5,000 characters) |
| ChatGPT Free, Go | Paste [mini.md](prompts/mini.md) into custom instructions (limit 1,500 characters) |
| Codex | Clone into `~/.agents/skills/ai-wenyan` |
| Gemini on the web or Mac | Upload `SKILL.md` or the whole folder on the skills page |
| Gemini CLI | `gemini skills install https://github.com/rcswex/ai-wenyan` |
| DeepSeek API | Send [system.md](prompts/system.md) as the system message |
| DeepSeek on the web, and any other AI | Start a new chat by pasting [compact.md](prompts/compact.md) |

These steps follow each vendor’s documentation as of December 2026.

There is no need to name the skill. Just start giving commands. To begin, say 从简。可懂？ (“Keep it brief. Clear?”). If the answer is 懂 (“Clear”), you are ready.

## Where the wording comes from

The usage table, the dictionary entries and the sample dialogue 《我认得路》 are reproduced from the book. [sources.md](references/sources.md) gives the original sentence and page for the rules on reading, distinguishing and answering commands. The module commands grew out of Appendix X of the companion volume 《未来汉语＋》 (*Future Chinese+*), set in 2080, and were revised by the author to what can be done today. The house rules in section 11 of SKILL.md, 守则, were added for today’s AI tools and are not in the books.

The book is a linguistic projection of Chinese in 2050. These commands work today.

This repository is released under [CC BY 4.0](LICENSE).
