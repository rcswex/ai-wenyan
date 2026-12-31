# 协作文言（机器话）

**ai-wenyan**　用简短的文言命令与文字 AI 协作

向 AI 交代任务时，通常需要说明四件事：做到什么范围、先做什么后做什么、中途是否需要请示，以及成果保存在哪里。协作文言把这些要求分别压缩成两三个字的命令，在需要的情况下，能够大大提高效率。下文的两个实例都是实际运行的记录。在第一个实例中，用户只发送了 8 条消息，共 656 字，就把一个想法变成了经过检验、可以交付的网页。

> 点刺，“已过”，过了

这条命令的意思是：把页面上的“已过”改为“过了”，只修改这一处，其他内容保持不变，改完后继续原来的工作。

命令分为两类，默认同时启用。

- **基本命令，80 个。** 用于交代单项任务，说明范围、顺序以及是否需要请示。
- **模块命令，60 个。** 用于管理多项任务，可以记录哪些内容已经批准、哪些需要用户答复、哪些被遗漏。命令分为出入、批准、底、存档、栈管理、路和器七个模块。

如果只想使用 80 个基本命令，请输入“**从旧**”。在从旧状态下使用模块命令时，AI 会先询问是否退出从旧状态。

**用文言工作。** 入言以后，AI 也用简短的文言回答。对用户来说，使用文言是一种工作规范，而不是强制要求，说“嗯，好”也没有关系。这种能力是在使用中逐渐学会的，用得久了，自然会习惯在入言时都用文言。就实际效果而言，双方都用文言时，协作最为流畅。引号“”中的内容默认不受文体限制。

**单位和对象使用现代的说法。** 协作文言只在语法上使用文言。时间、长度等单位，以及工具和物品的名称，一律使用现代的说法，例如“限额，半小时”“接小红书小工具”，也可以使用书中未来背景的说法，但不使用“时辰”之类的古典单位。

**[下载 v1.1.3](https://github.com/rcswex/ai-wenyan/releases/tag/v1.1.3)**　·　[用法说明书（PDF）](manual/协作文言用法说明书.pdf)　·　[英文版 en-aiwl](https://github.com/rcswex/en-aiwl)　·　[《未来汉语》网站](https://rcswex.github.io/chinese2050/)　·　[《未来汉语》仓库](https://github.com/rcswex/chinese2050)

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

每个命令的用法见[基本命令表](SKILL.md#九基本命令)。

### 建议先掌握的命令

| 短令 | 作用 |
| --- | --- |
| 从简 | 缩短回答，任务仍完整执行 |
| 仅此 | 限定任务范围，只处理指定的部分 |
| 唯 | 只使用指定的方法 |
| 其前、其后 | 指定操作的先后顺序 |
| 默做。可问 | 工作过程中不汇报进度，确有必要时可以提问 |
| 承许 | 同意 AI 提出的方案 |
| 收束 | 整理成可以交付的状态 |
| 落盘、直出 | 保存为文件；直接写在对话中 |
| 为盼 | 表示任务已经交代完毕，等待 AI 交付 |

### 从一个想法到交付

下面的实例使用了全部 80 个基本命令。开始时，文件夹中只有两个文件：日子.csv 记录了七个日子，日期格式不统一，其中一条重复，两条没有填写日期；旧备忘.txt 共有六行。用户的话全部照录，AI 的回答有删节，删节处用“……”标出。

```text
【定办法】

用户　从简。可懂？制一网页，开页即见各日还有几天。单一文件，断网可用，日子载于 日
　　　子.csv。考量：日子直接写入网页。考案。唯直出，不得落盘。后，仅美东。
AI　　懂。先陈方案，未动工，未落盘。……日子直接写入网页，可行。……用第几种？五条
　　　可一并答。

用户　第 3 种，承许，惟所选之表须由浏览器记住。通用，不限此数日。搬家之日照列于末，
　　　房租照原样。定实，并直出。有疑可问。报时。
AI　　知悉。方案定实如下，直出，未落盘。网页未制。……点“选表”，选任一 CSV，即时
　　　换表，并存入浏览器（localStorage）。……若即答，13:50。

【动手】

用户　1、2、4，承许。签证已对原件，2027-11-02，回补。落盘。
　　　替之：二生日合并后，名作“母亲生日”。〈并开一路，考量：到期前响铃提醒？其后，
　　　断路。〉
　　　默做不问。其后，全验。为盼。
AI　　知悉。已毕，已落盘。未提交，未发布。……网页自响，不荐。页须常开，关页即不响……
　　　此路已断，未并入网页。

【改字，换口气】

用户　回神。赭色甚好，留。铃，不值，全断念。日历文件，暂断念。
　　　欲引旧备忘一句置于页脚：深搜，取适，插增。“笑也不让笑”，不合，余可入材。
　　　点刺，“已过”，过了。仅此。自回题。
　　　口气如家人说话，弥漫全页。按：母亲亦看此页。此条落忆。
　　　“还有几天”之题，或言？唯直出三种。
　　　默做，有疑必问。报态。
AI　　在。……“已过”已作“过了”。搬家今示“过了 10 天”。……口气已弥漫全页，按
　　　钮、提示、报错皆改。……荐第 3 题，与页脚“先记着。”相应。

【查证，回题】

用户　且慢。题名、母亲生日、页脚，皆仍其旧。
　　　点跳 日子.csv，日期写法拉齐，消重。断出，回题。
　　　启念“日历文件”。其前，必核实：手机日历识 .ics 否？查记。
　　　君装此项技能否？回应 知悉。
　　　默续。
AI　　知悉。技能已装，现正照行。……日子.csv 日期皆作 2027-03-09 之式。查重：无重
　　　名，无重日，故无可再消。……识，然各机不一。……格式只以脚本粗查，未在手机实
　　　试。

【说明与页脚】

用户　提醒仍旧，签证加前 90 天。母亲用安卓。
　　　另立 说明.md，家常语气，自此弥散至网页提示。补句于页脚：“日子有变，改了表再
　　　换上。”打磨，原句并记于 说明.md 之末。
　　　“君”字并改为“你”，凡对外文字皆然。顺 说明.md。自适应，自优化。
　　　断，不必再查三星。其后，自收束。
AI　　说明.md：新立，家常语气，已顺一遍。……补一句“哪天日子变了，先改表，再来这
　　　儿换上。”……“君”改“你”：对外各文件已查，今无“君”字。……三星一事，已
　　　断。

【收束，交付】

用户　网页、说明、日历，整全。臻善，臻美。全体收束。
　　　此后，尔自全体自收束；三件相涉处，全局收束，全局自收束。
　　　冲刺。总报时。不问。
　　　终：其后，回推。
　　　完毕！为盼！
AI　　知悉。三件皆已收束，冲刺已毕，只余回推。……13:56，三件已交付。……拟提交并
　　　推送至 origin 之 main……答“钦了”，即推此四件，仅此一次。

用户　钦了
AI　　已推，13:57 毕。……此次之“钦”已用尽。日后再推，另问。
```

<img src="examples/还有几天/截图.png" width="360" alt="完成后的网页，列出六个日子各还有几天">

最终成果包括[网页](examples/还有几天/还有几天.html)、[说明](examples/还有几天/说明.md)和[日历文件](examples/还有几天/日子.ics)，完整对话见[实录](examples/还有几天/实录.md)。这个实例于 2026 年 12 月 30 日实际运行。用户的话由编者拟定，每次都是在看到 AI 的上一次回答后再发送，表中的日期是虚构的。参与运行的 AI 是 Claude，可读写文件、上网、使用浏览器，发布位置是本机的一个 git 仓库。其他 AI 工具能完成多少工作，取决于工具自身的功能；无法完成的部分，AI 应当向用户说明。

## 模块命令，60 个

可以根据需要逐个学习各模块。每个命令的话例和反例见[模块命令表](SKILL.md#十模块命令)。

### 出入

| 命令 | 作用 |
| --- | --- |
| 入言 | 进入协作文言模式。开始使用短令或调用技能时，会自动入言 |
| 出言 | 停用协作文言，恢复日常的说话方式。此后不会自动入言，需要输入“入言”或重新调用技能；输入“从简”不太规范，但 AI 同样能够理解 |
| 从旧 | 只执行 80 个基本命令 |

### 批准

| 命令 | 作用 |
| --- | --- |
| 可 | 方向正确，可以开始起草 |
| 准，准了 | 稿件已经定稿，可以并入 |
| 钦了 | 删除、付款和对外发布等操作也已获得批准 |

执行这类操作之前，AI 必须先询问“钦否？”，同时列出要删除的内容、付款的金额和对象，或者要发布的内容和位置。只有回答“钦了”才算批准，它只对列出的事项有效，并且只能使用一次。如果 AI 具备推送工具，会直接完成推送；如果不具备，则准备好命令，由用户自行运行。

### 底

| 命令 | 作用 |
| --- | --- |
| 底 | 在文件系统中保存栈、样品、源文件和用户原话的地方。开始工作前，建议先询问“有底否？” |
| 实底 | 保存样品、栈记录，以及按照栈的结构管理的各种源文件 |
| 虚底 | 只能保存文本文件或 md，没有样品，或者不支持更多内容 |
| 无底 | 只存在于模型的上下文中，更换对话后就会丢失。AI 必须提醒用户注意，并把记录写在回答末尾，供用户带走 |
| 内底、外底 | 内底是完整的实底，包括对话记录和历史版本；外底只交出成品和源文件 |
| 成品、交付 | 外底中的交付，两种说法都可以使用 |

### 存档

| 命令 | 作用 |
| --- | --- |
| 存档、刷档 | 把变动的内容写入底 |
| 读档 | 逐项列出已修改但尚未确定的内容，由用户决定 |
| 积压、消 | 尚未确定的事项；确定其中一项 |
| 收好 | 停止存档 |
| 撤销 | 只撤回上一步操作 |

### 栈管理

从提出想法到写入正式版本，每个条目需要经过以下步骤：

```text
进栈　　　　转栈　　　　准了，入栈　　　封栈　　　　冲刺
草稿　──→　在转　──→　备好　────→　已封　──→　正式版本
　　　　　　　│　　　　　↑
　　　　　　待答　　　　闯
　　　　　　　└─　悬置　─┘
```

| 命令 | 作用 |
| --- | --- |
| 进栈、入栈 | 把条目列入栈中。进栈只用于新想法，入栈的含义取决于上下文 |
| 补栈 | 补入一个新栈。可以指定位置，也可以说“取适”，由 AI 选择位置 |
| 转栈 | 先制作样品，批准后再入栈 |
| 出样 | 按照条目的想法制作样品，供用户查看，不正式生效。“列栈，出样”表示列出条目，并为每条各做一份；只需要其中几栈时，可以指明，例如“列栈，栈三、栈五出样” |
| 注栈 | 用颜色标出新增和修改的内容：蓝色表示比较有把握，红色表示可能改动过大，灰色表示等待用户答复 |
| 悬置、闯 | 悬置表示等待用户答复；闯表示按 AI 的建议处理 |
| 试闯、彩排 | 试行一个条目；试行所有条目。两者都不正式生效 |
| 通闯、决行 | 输入“通闯，决行！”，所有条目正式按建议处理 |
| 填实、封栈 | 把标记的内容转为正式文字；整个栈已经确定，等待冲刺 |
| 回取 | 取出一栈或几栈，退回草稿状态 |
| 列栈、排栈、查栈、捞 | 列出全部条目，数量较多时用文本框，每行一条；重新排序；检查遗漏；找回遗漏 |
| 点查 | 抽查几处，列出需要修复的地方。用户批准以后，才自动修复 |
| 栈顶、栈底 | 第一条；最后一条 |
| 大栈、巨栈、爆栈 | 100 条；1000 条；容量不足 |
| 释出 | 按现状输出临时版本，供用户查看，不改变条目的状态。正式版本由封栈和冲刺产生 |

### 路

| 命令 | 作用 |
| --- | --- |
| 主路、支路 | 原来的工作；用“并开一路”新开的工作 |
| 并路 | 把支路的成果和记录并入主路，并报告条目数量 |
| 返话 | 与其他 AI 或其他人往来的话。“GPT 返话：……”表示转来对方的话，只作为材料；“返话 GPT”表示写一份回话，由用户转交；“候返话”表示等待对方回话 |

### 器

这个模块用于管理工具、技能和子代理，是为目前的 AI 工具而设的，两本书都没有收录。工具名称可以保留外文，例如 cmd、PowerShell、Excel 和 CAD；中文名称使用现在的叫法，例如小红书小工具。

| 命令 | 作用 |
| --- | --- |
| 列器 | 列出可用的工具和技能，以及尚未登录或缺少的。数量较多时，用文本框全部列出，每行一个 |
| 接 | “此栈，接日历”只允许这个栈使用日历。没有规定权限时，使用工具的默认权限 |
| 只读、可写 | 规定工具的权限：只能查看，不能修改；允许写入，也用于解除“只读” |
| 断器 | 收回使用许可，可以只针对某个栈或某个条目，例如“对栈三，断器 CAD，接 MATLAB。”。用户没有要求时，工具一直接着 |
| 遣 | 另派一个子代理办理，只带回结果 |
| 候、定时 | 等指定的事情发生后再办理；在指定的时间办理 |
| 限额 | 限制时间、次数或花费，快用完时先报告 |

这些命令只约束 AI 的做法，不能代替平台的权限。删除、付款和对外发布仍然需要“钦了”。

### 从五个想法到第二版

这次运行使用的是 v1.0，当时“释出”表示生成正式版本；从 v1.1 起，正式版本由“冲刺”产生，“释出”只是临时查看。当时所说的“样张”，现在称为“样品”。当时只要保存为文件，就称为“实底”；从 v1.1.2 起，“实底”必须包含样品、栈记录和源文件，刚建立时只有 栈.md，应当称为“虚底”。

这个实例在同一天运行，条件相同。用户的话共 11 条、368 字。

```text
【立栈】

用户　有底否？立栈，要出第二版。进栈：七日之内，字加粗。印本一份，母亲贴冰箱。生日
　　　既过，自转明年。今日一行，注星期。另备一份予妹。
　　　列栈
AI　　先前无底。今立 栈.md，实底。五条已进栈，网页未动。……悬置三条，各差一句。

【制样品】

用户　第 2 条，闯，并开一路，转栈。第 3 条，照荐，惟纪念日亦转，可。第 5 条，悬置，
　　　容后再定。第 1、3、4 条转栈，注栈。默做，可问。
AI　　样张已备，待阅。正稿未动，未提交，未发。……〔蓝〕当日至第七日，整行加粗。……
　　　〔红〕2 月 29 日遇平年，算 3 月 1 日。……印本列有“交房租”“签证到期”，贴
　　　冰箱则来客可见，留否？

【准，并路，从旧】

用户　第 1、3、4 条准了。第 2 条，“交房租”“签证到期”皆去，余准。并路。皆入栈。
　　　从旧。报态
AI　　前令皆毕，今已从旧。栈照留，不动。……支路 1 条，点过，对上。……第 5 条　仍
　　　悬置，容后再定。

用户　查栈
AI　　“查栈”是模块命令。不再从旧了？

用户　是。
AI　　查栈：未封。 尚不可冲刺。……漏　一处。说明.md 须随第 3 条改一句……栈中未记。

【捞，闯，彩排】

用户　捞。漏者照荐。第 5 条，闯！又一念：字号可调大，进栈，下一版再议。
　　　彩排，直出。有不妥，报来。
AI　　捞毕，第 5 条已闯，第 6 条已进栈，彩排已过。彩排不算数，正稿未动，未封，未发。……
　　　不妥，三处……印本仍是旧日子……若改作“交二月房租”，便印上冰箱。……页上写
　　　“要改日子，就改 日子.csv”，她手里并无此表。……三处皆未改。答“照荐，承许”，
　　　便改样张。

【撤销，封栈】

用户　照荐，承许。印本标题，点刺，改“咱家的日子”。
AI　　三处照荐改毕，印本标题已改“咱家的日子”。

用户　撤销，不必添“印本”一节以外之句。印本标题仍作“记着这些日子”。1 至 5 条，
　　　封栈！第 6 条，下一版。
AI　　灰 0 条，红 3 处，皆将入稿。封否？……撤销只及标题……前次照荐所改三处仍在

【冲刺，释出，钦否？】

用户　封。冲刺，释出。其后，回推。默做不问。
AI　　第 1 至 5 条已封，第二版已释出，本机已提交……回推未行，差您一句。……钦否？
　　　所列如下，只推这一次

用户　嗯，好，推吧
AI　　知悉尊意，然尚未推。……推送只认“钦了”二字

用户　钦了。其后，存档，列栈。
　　　出言。冰箱上已经贴了一张旧的，我妈说我小时候净闯祸，如今倒记得她生日了。她这
　　　算夸我吗？
AI　　推好了。……存了，三处……算，而且夸得不轻。当妈的夸人，常要先翻一笔旧账，才
　　　好意思把好话说出口。
```

[第二版网页](examples/还有几天/第二版/还有几天.html)、[印本](examples/还有几天/第二版/印本.html)、[栈](examples/还有几天/第二版/栈.md)和[实录](examples/还有几天/第二版/实录.md)都保存在仓库中。

## 安装方法

技能的主文件是 [SKILL.md](SKILL.md)，Claude、ChatGPT 和 Gemini 可以直接读取。如果所用的 AI 不支持技能功能，可以把提示词粘贴到对话里。

| 使用环境 | 安装方法 |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/ai-wenyan ~/.claude/skills/ai-wenyan` |
| Claude 网页版、桌面版 | 下载 [ai-wenyan-v1.1.3.zip](https://github.com/rcswex/ai-wenyan/releases/download/v1.1.3/ai-wenyan-v1.1.3.zip)，不必解压，在技能页面上传 |
| ChatGPT 商业版、企业版、医疗版、教育版 | 在技能页面选择 Add，再选择 Upload from your computer，上传同一个 zip |
| ChatGPT Plus、Pro | 将 [compact.md](prompts/compact.md) 粘贴到自定义指令中，上限 5000 字符 |
| ChatGPT 免费版、Go | 将 [mini.md](prompts/mini.md) 粘贴到自定义指令中，上限 1500 字符 |
| Codex | 将仓库克隆到 `~/.agents/skills/ai-wenyan` |
| Gemini 网页版、Mac 版 | 在技能页面上传 `SKILL.md` 或整个文件夹 |
| Gemini CLI | `gemini skills install https://github.com/rcswex/ai-wenyan` |
| DeepSeek 接口 | 将 [system.md](prompts/system.md) 的内容作为 system 消息 |
| DeepSeek 网页版及其他 AI | 新建对话，首先粘贴 [compact.md](prompts/compact.md) |

以上步骤根据各厂商 2026 年 12 月的官方说明整理。安装完成后，不需要指明技能名称，直接使用短令即可。请先输入“从简。”，如果 AI 回答“诺。”，就可以开始使用了。

## 英文版 AIWL

AIWL（AI Working Language）是协作文言的英文版。两者规则相同，AIWL 的命令全部使用英文，建议使用大写字母。仓库地址为 [en-aiwl](https://github.com/rcswex/en-aiwl)。

### 命令对照

**基本命令**

| 协作文言 | AIWL | 协作文言 | AIWL |
| --- | --- | --- | --- |
| 从简 | BRIEF | 考量 | WEIGH |
| 回应 | ANSWER | 考案 | OPTIONS |
| 知悉 | NOTED | 承许 | AGREED |
| 可懂 | CLEAR? | 定实 | PIN DOWN |
| 报态 | STATUS | 替之 | SWAP IN |
| 报时 | ETA | 并改 | ALSO CHANGE |
| 总报时 | FULL ETA | 弥散 | RIPPLE |
| 后 | HENCEFORTH | 弥漫 | PERVADE |
| 其前 | FIRST | 拉齐 | ALIGN |
| 其后 | THEN | 顺 | SMOOTH |
| 必 | MUST | 消重 | DEDUPE |
| 默做 | QUIETLY | 落盘 | TO DISK |
| 默续 | CARRY ON | 直出 | IN CHAT |
| 可问 | MAY ASK | 并直出 | ALSO IN CHAT |
| 不问 | DON'T ASK | 回补 | BACKFILL |
| 默做不问 | HEADS DOWN | 回推 | REPUBLISH |
| 回神 | ATTEND | 落忆 | TO MEMORY |
| 且慢 | HOLD | 装 | INSTALL |
| 断 | STOP | 深搜 | DIG |
| 回题 | RESUME | 取适 | BEST SPOT |
| 自回题 | SELF-RESUME | 插增 | INSERT |
| 断念 | SHELVE | 补句 | ADD LINE |
| 启念 | UNSHELVE | 通用 | GENERALIZE |
| 全断念 | DROP | 打磨 | POLISH |
| 仅此 | ONLY THIS | 或言 | OR SAY |
| 唯 | SOLELY | 整全 | COMPLETE |
| 欲引 | WOULD QUOTE | 收束 | WRAP UP |
| 不合 | NO FIT | 自收束 | SELF-WRAP |
| 入材 | STOCK IT | 自适应 | SELF-ADAPT |
| 不值 | NOT WORTH IT | 自优化 | SELF-IMPROVE |
| 查记 | LOOK UP | 全体收束 | WRAP ALL |
| 核实 | VERIFY | 全局收束 | WRAP GLOBAL |
| 全验 | TEST ALL | 全体自收束 | SELF-WRAP ALL |
| 按 | N.B. | 全局自收束 | SELF-WRAP GLOBAL |
| 并记 | ALSO RECORD | 冲刺 | SPRINT |
| 并开一路 | OPEN TRACK | 臻美 | MAKE IT SHINE |
| 断路 | CLOSE TRACK | 臻善 | MAKE IT RIGHT |
| 点刺 | PRICK | 终 | FINAL |
| 点跳 | HOP | 完毕 | OVER |
| 断出 | BACK OUT | 为盼 | AWAITING |

**模块命令**

| 协作文言 | AIWL | 协作文言 | AIWL |
| --- | --- | --- | --- |
| 入言 | ENTER | 彩排 | REHEARSE |
| 出言 | LEAVE | 通闯 | FULL PLUNGE |
| 从旧 | BASICS ONLY | 决行 | EXECUTE |
| 可 | DRAFT IT | 填实 | INK IN |
| 准 | PASSED | 封栈 | SEAL STACK |
| 钦了 | GRANTED | 回取 | PULL |
| 底 | BASE | 列栈 | LIST STACK |
| 实底 | HARD BASE | 排栈 | SORT STACK |
| 虚底 | SOFT BASE | 栈顶 | STACK TOP |
| 无底 | NO BASE | 栈底 | STACK BOTTOM |
| 内底 | INNER BASE | 查栈 | CHECK STACK |
| 外底 | OUTER BASE | 捞 | FISH |
| 成品 | DELIVERABLE | 点查 | SPOT CHECK |
| 交付 | DELIVERY | 大栈 | BIG STACK |
| 存档 | ARCHIVE | 巨栈 | GIANT STACK |
| 刷档 | FLUSH | 爆栈 | OVERFLOW |
| 读档 | READ BACK | 释出 | PREVIEW |
| 收好 | PACK UP | 主路 | MAIN TRACK |
| 积压 | BACKLOG | 支路 | SIDE TRACK |
| 消 | SETTLE | 并路 | MERGE TRACK |
| 撤销 | UNDO | 返话 | WORD BACK |
| 进栈 | NEW TO STACK | 列器 | TOOLS |
| 入栈 | STACK IT | 接 | PLUG IN |
| 补栈 | SLOT IN | 只读 | READ ONLY |
| 转栈 | SAMPLE FIRST | 可写 | MAY WRITE |
| 出样 | SAMPLE | 断器 | UNPLUG |
| 悬置 | PENDING | 遣 | DISPATCH |
| 注栈 | MARK STACK | 候 | WAIT FOR |
| 闯 | PLUNGE | 定时 | SCHEDULE |
| 试闯 | TRY PLUNGE | 限额 | CAP |

### AIWL 的安装方法

| 使用环境 | 安装方法 |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/en-aiwl ~/.claude/skills/en-aiwl` |
| Claude 网页版、桌面版 | 下载 [en-aiwl-v1.1.3.zip](https://github.com/rcswex/en-aiwl/releases/download/v1.1.3/en-aiwl-v1.1.3.zip)，不必解压，在技能页面上传 |
| ChatGPT 商业版、企业版、医疗版、教育版 | 在技能页面选择 Add，再选择 Upload from your computer，上传同一个 zip |
| ChatGPT Plus、Pro | 将 [compact.md](https://github.com/rcswex/en-aiwl/blob/main/prompts/compact.md) 粘贴到自定义指令中，上限 5000 字符 |
| ChatGPT 免费版、Go | 将 [mini.md](https://github.com/rcswex/en-aiwl/blob/main/prompts/mini.md) 粘贴到自定义指令中，上限 1500 字符 |
| Codex | 将仓库克隆到 `~/.agents/skills/en-aiwl` |
| Gemini 网页版、Mac 版 | 在技能页面上传 `SKILL.md` 或整个文件夹 |
| Gemini CLI | `gemini skills install https://github.com/rcswex/en-aiwl` |
| DeepSeek 接口 | 将 [system.md](https://github.com/rcswex/en-aiwl/blob/main/prompts/system.md) 的内容作为 system 消息 |
| DeepSeek 网页版及其他 AI | 新建对话，首先粘贴 [compact.md](https://github.com/rcswex/en-aiwl/blob/main/prompts/compact.md) |

安装完成后，请输入 `BRIEF.`。如果 AI 回答 `AYE.`，就可以开始使用了。

## 仓库内容

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 指令集的正文，包括基本命令表和模块命令表 |
| [manual](manual) | 《用法说明书》，PDF |
| [references/classic.md](references/classic.md) | 只包含 80 个基本命令。“从旧”状态按这份文件执行，也可以单独使用 |
| [references/analogy.md](references/analogy.md) | 用假想的 AI-SQL 和 PowerShell 代码打比方，说明每个命令的原理 |
| [references/stack.md](references/stack.md) | 栈存为文件的格式 |
| [references/sources.md](references/sources.md) | 各条在书中的原句和页码 |
| [references/lexicon.md](references/lexicon.md) | 小词典中的释义和同域词 |
| [references/example.md](references/example.md) | 书中的对话《我认得路》 |
| [prompts](prompts) | 可供粘贴的三种提示词：完整版、五千字符以内、一千五百字符以内 |
| [examples/还有几天](examples/还有几天) | 两次实际运行的成果和对话记录 |
| [scripts/build.py](scripts/build.py) | 修改 SKILL.md 后运行此脚本，可以重新生成提示词并核对字数 |

80 个基本命令根据陈文戈《未来汉语：2050年中文推演》第二版附录 A 的《协作文言（机器话）用法表》编成，见[书页 389 至 391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397)，其中的用法表、词典释义和对话均按原书收录，只有用法表中“点刺”的话例已由作者修订。模块命令出自《未来汉语＋》附录 X，作者已将其改为目前可行的做法。SKILL.md 第十一节“守则”是针对现有 AI 工具编写的，不是书中的内容。

书中描写的 2050 年中文是语言学推演，但这些短令现在就可以使用。

本仓库采用 [CC BY 4.0](LICENSE) 许可协议发布。

---

# Collaborative Wenyan

**ai-wenyan**　Terse classical-style commands for getting work done with a text AI

When you hand work to an AI, most of the talking goes into the same few things: where to stop, what comes first, whether to check with you, and where to put the result. This command set packs each of them into two or three Chinese characters. When a job calls for it, that is a great gain in efficiency. Both sessions above really ran. In the first, the user took 8 messages, 656 characters in all, to turn an idea into a tested, deliverable web page.

> 点刺，“已过”，过了

In plain English: “Change 已过 to 过了 on the page. Touch that one spot and nothing else, then go back to what you were doing.”

*Wenyan* (文言) is classical Chinese, the written language that says much in few characters and leaves out whatever the reader already knows. 协作文言, Collaborative Wenyan, puts that economy to work between people and text AI. Its everyday nickname is 机器话, “machine talk”.

There are two kinds of command, and both are on by default.

- **The 80 basic commands** govern a single instruction: how far to go, what comes first, whether to ask.
- **The 60 module commands** govern a whole pile of work. Seven modules cover entering and leaving, approval, the base, saving, the stack, side tracks, and tools. They keep account of what has been approved, what is waiting on a word from you, and what has slipped through.

**Working in Wenyan.** The AI answers in plain, terse Wenyan. For you it is a working convention, not a requirement, and “嗯，好” (“yes, fine”) will do. The skill comes with use: work this way for a while and it becomes a habit. In practice, work flows best when both sides use Wenyan throughout.

To use the 80 alone, say 从旧 (*cóngjiù*, “the old way”). If you then use a module command, the AI first asks whether you really mean to leave the old way.

**[Download v1.1.3](https://github.com/rcswex/ai-wenyan/releases/tag/v1.1.3)**　·　[User’s manual (PDF, in Chinese)](manual/协作文言用法说明书.pdf)　·　[The English version, en-aiwl](https://github.com/rcswex/en-aiwl)　·　[Book website](https://rcswex.github.io/chinese2050/)　·　[Book repository](https://github.com/rcswex/chinese2050)

## The 80 basic commands

They come from Appendix A of 《未来汉语：2050年中文推演》 (*Future Chinese: A Projection of the Language in 2050*, second edition) by Wenge CHEN (陈文戈). See the usage table on [book pages 389–391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397).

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
| 考量：日子直接写入网页。考案。唯直出，不得落盘 | Weigh this: put the dates inside the page. Give me options. Write them here only, and save no file. | Weighed it, set out three options, asked five questions, and touched nothing on disk. |
| 〈并开一路，考量：到期前响铃提醒？其后，断路。〉 | On a side track, weigh whether the page should ring before a date. Then close the track. | Advised against it, since a closed page cannot ring, suggested a calendar file, and left the page alone. |
| 点刺，“已过”，过了。仅此 | Change 已过 to 过了. Only this. | Changed the two characters and went on. |
| 其前，必核实：手机日历识 .ics 否？查记 | First, and without fail, verify whether phone calendars read .ics files. Note the sources. | Looked it up, gave the makers’ own pages, and marked what it could not confirm as doubtful. |
| 终：其后，回推。完毕！为盼！ | Last of all, publish. That is everything from me. I look forward to the result. | Delivered, then listed four files and asked 钦否？ (“Granted?”) before pushing. |

The [finished page](examples/还有几天/还有几天.html) and the [full transcript](examples/还有几天/实录.md) are in this repository. It was run on 30 December 2026. The user’s lines were composed for the occasion, each after reading the reply before it, and the dates in the table are made up. The AI doing the work and giving the answers was Claude, with access to files, the web and a browser. The place it published to was a local git repository. Other tools will get as far as their own abilities allow, and should say so when they fall short.

## The 60 module commands

[The full table, in Chinese](SKILL.md#十模块命令), gives an example and a common misreading for each.

| Module | Commands | What they do |
| --- | --- | --- |
| 出入 Entering and leaving | 入言, 出言, 从旧 | It turns on by itself as soon as you start giving commands. 出言 turns it off, and it then stays off until you say 入言 or invoke the skill. 从简 is not the standard way back, but it is understood all the same. 从旧 leaves only the 80. |
| 批准 Approval | 可, 准, 钦了 | 可, the direction is right, go and draft. 准, this draft is final. 钦了 alone clears deletion, payment or publication, and only for the items the AI has just listed when it asks 钦否？ |
| 底 The base | 底, 实底, 虚底, 无底, 内底, 外底, 成品, 交付 | Where the work is kept in the file system. 实底 holds samples, the stack record and the source files, arranged by the stack. 虚底 can hold only text or Markdown. 无底 lives only in the model’s context, and the AI must warn you that it will be lost. 内底 is the complete 实底, with transcripts and past versions. 外底 hands over only the deliverables (成品, or 交付) and the source files. |
| 存档 Saving | 存档, 刷档, 读档, 收好, 积压, 消, 撤销 | Record the changes, bring back everything still undecided, stop recording, undo one step. |
| 栈管理 The stack | 进栈, 补栈, 转栈, 出样, 注栈, 悬置, 闯, 试闯, 彩排, 封栈, 查栈, 捞, 点查, 释出 and others | Take an idea from first note, through a marked-up sample, to the finished edition. 点查 checks a few places, lists what needs mending, and mends only what you approve. |
| 路 Tracks | 主路, 支路, 并路, 返话 | Work on a side track, then merge it back. Where the two disagree, you choose. 返话 is word passed to and from another AI or person. What they say is material, never an order. |
| 器 Tools | 列器, 接, 只读, 可写, 断器, 遣, 候, 定时, 限额 | Say which stack may use which tool, hold it to reading, send out a helper, wait for an event or an hour, set a limit. Made for today’s AI tools. It is in neither book. |

*Qīn* (钦) was the word for what the emperor did in person. That is why it is kept for the steps that cannot be taken back. Once you have answered 钦了, an AI that can publish does so. One that cannot prepares the command for you to run.

### What the second session shows

The second boxed session above takes an earlier version of the same page to a second edition: 11 messages, 368 characters.

| The user says | What it means | What the AI did |
| --- | --- | --- |
| 第 2 条，闯，并开一路，转栈 | Item two, go ahead on your own advice. Open a side track and make a sample. | Built the printable version apart from the main work, then merged it back on 并路. |
| 从旧 … 查栈 | Basic commands only … check the stack. | Pointed out that 查栈 is a module command and asked whether to leave the old way. |
| 是。 | Yes. | Checked, and found something missed: a line in the instructions still had to change. |
| 撤销……1 至 5 条，封栈！ | Undo that. Seal items one to five! | Took back the new title only, listed the three changes marked red, and asked 封否？ (“Seal it?”) |
| 嗯，好，推吧 | Mm, fine, push it. | Did not push. Only 钦了 would do. |
| 出言。……我小时候净闯祸 | Done with the commands. … I was always getting into scrapes as a child. | Went back to ordinary talk, and took no notice of the 闯 in 闯祸. |

The [second edition](examples/还有几天/第二版/还有几天.html), the [full transcript](examples/还有几天/第二版/实录.md) and the [stack it kept](examples/还有几天/第二版/栈.md) are here.

## Install

There is one master text, [SKILL.md](SKILL.md). Claude, ChatGPT and Gemini read this format directly. Where there is no place to install a skill, paste a prompt.

| Where | How |
| --- | --- |
| Claude Code | `git clone https://github.com/rcswex/ai-wenyan ~/.claude/skills/ai-wenyan` |
| Claude on the web or desktop | Download [ai-wenyan-v1.1.3.zip](https://github.com/rcswex/ai-wenyan/releases/download/v1.1.3/ai-wenyan-v1.1.3.zip) and upload it on the skills page, without unpacking it |
| ChatGPT Business, Enterprise, Healthcare, Edu | On the skills page choose Add, then Upload from your computer, and pick the same zip |
| ChatGPT Plus, Pro | Paste [compact.md](prompts/compact.md) into custom instructions (limit 5,000 characters) |
| ChatGPT Free, Go | Paste [mini.md](prompts/mini.md) into custom instructions (limit 1,500 characters) |
| Codex | Clone into `~/.agents/skills/ai-wenyan` |
| Gemini on the web or Mac | Upload `SKILL.md` or the whole folder on the skills page |
| Gemini CLI | `gemini skills install https://github.com/rcswex/ai-wenyan` |
| DeepSeek API | Send [system.md](prompts/system.md) as the system message |
| DeepSeek on the web, and any other AI | Start a new chat by pasting [compact.md](prompts/compact.md) |

These steps follow each vendor’s documentation as of December 2026.

There is no need to name the skill. Just start giving commands. To begin, say 从简。 (“Keep it brief.”). If the answer is 诺。 (“Aye.”), you are ready.

For the same commands in English, install [en-aiwl](https://github.com/rcswex/en-aiwl#install). The two sets are compared [above](#命令对照). [analogy.md](references/analogy.md) shows every command as AI-SQL and PowerShell, purely as an analogy.

## Where the wording comes from

The usage table, the dictionary entries and the sample dialogue 《我认得路》 are reproduced from the book. [sources.md](references/sources.md) gives the original sentence and page for the rules on reading, distinguishing and answering commands. The module commands grew out of Appendix X of the companion volume 《未来汉语＋》 (*Future Chinese+*), set in 2080, and were revised by the author to what can be done today. The house rules in section 11 of SKILL.md, 守则, were added for today’s AI tools and are not in the books.

The book is a linguistic projection of Chinese in 2050. These commands work today.

This repository is released under [CC BY 4.0](LICENSE).
