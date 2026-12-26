# 协作文言（机器话）

**ai-wenyan**　用文言短令同文字 AI 办事

交代 AI 办事，最费口舌的常是那几样：做到哪里为止，先办哪一件，拿不准要不要来问，做好了放在哪里。这套短令把它们各缩成两三个字，需要的时候，能大大提高效率。下面那段流程是真跑过的。用户一方前后 30 条话，共 543 字，不到十分钟，一个想法便做成了逐项试过、可以交付的网页。

> 点刺，“已过”，过了。仅此

照平常的话说，就是“把页面上‘已过’两个字改成‘过了’，只改这一处，别的都不要动，改完接着做原来的事”。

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

[《未来汉语》网站](https://rcswex.github.io/chinese2050/)　·　[《未来汉语》仓库](https://github.com/rcswex/chinese2050)　·　[全部短令](SKILL.md#五用法表)

## 从一个想法到交付

起初夹里只有两份文件。`日子.csv` 记着七个日子，写法不一，一条记重，两条空着。`旧备忘.txt` 是六行随手记的话。

用户的话一字未改，80 条短令和各种标点都在里面。AI 的答话只作删节，删处以“……”标出。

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

装好以后，说一句“从简。可懂？”。答“懂。”，便可以开始。

## 先学这几个

| 短令 | 管什么 |
| --- | --- |
| 从简 | 答话简短，事情照样做足 |
| 仅此 | 只做到这里 |
| 唯 | 只准这样做 |
| 其前、其后 | 先办哪一件 |
| 默做。可问 | 不必沿途通报，有要紧的疑问再来问 |
| 承许 | 认可所提的办法，准许照办 |
| 收束 | 把做过的通盘理好，改到可以交付 |
| 落盘、直出 | 存成文件，或只写在对话里 |
| 为盼 | 说完了，等你交付 |

## 仓库里有什么

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](SKILL.md) | 指令集正文。怎样读令，怎样辨析，怎样作答，附 80 条用法表 |
| [references/sources.md](references/sources.md) | 每一条在书里的原句和页码 |
| [references/lexicon.md](references/lexicon.md) | 小词典里的释义和同域词 |
| [references/example.md](references/example.md) | 书中的对话《我认得路》 |
| [prompts](prompts) | 供粘贴的三种长短：全本、五千字符以内、一千五百字符以内 |
| [examples/还有几天](examples/还有几天) | 上面那次实跑的成品和实录 |
| [scripts/build.py](scripts/build.py) | 改过 SKILL.md 后运行，重新生成提示并核对字数 |

用法表、词典释义和对话照录原书。SKILL.md 第四节“补则”八条是为眼下的 AI 工具所拟，书中没有。

书里的 2050 年中文是语言学推演，这些短令今天就能用。

本仓库按 [CC BY 4.0](LICENSE) 许可发布。

---

# Collaborative Wenyan

**ai-wenyan**　Terse classical-style commands for getting work done with a text AI

When you hand work to an AI, most of the talking goes into the same few things: where to stop, what comes first, whether to check with you, and where to put the result. This command set packs each of them into two or three Chinese characters. When a job calls for it, that is a great gain in efficiency. The session above really ran. On the user’s side it took 30 lines, 543 characters and less than ten minutes to turn an idea into a tested, deliverable web page.

> 点刺，“已过”，过了。仅此

In plain English: “Change 已过 to 过了 on the page. Touch that one spot and nothing else, then go back to what you were doing.”

*Wenyan* (文言) is classical Chinese, the written language that says much in few characters and leaves out whatever the reader already knows. 协作文言, Collaborative Wenyan, puts that economy to work between people and text AI. Its everyday nickname is 机器话, “machine talk”.

The 80 commands come from Appendix A of 《未来汉语：2050年中文推演》 (*Future Chinese: A Projection of the Language in 2050*, second edition) by Chen Wenge (陈文戈). See the usage table on [book pages 389–391](https://rcswex.github.io/chinese2050/pdf/book.pdf#page=397).

[Book website](https://rcswex.github.io/chinese2050/)　·　[Book repository](https://github.com/rcswex/chinese2050)　·　[All 80 commands, in Chinese](SKILL.md#五用法表)

## What the session shows

The boxed session above uses all 80 commands. The user’s lines are complete. The AI’s replies are abridged, with cuts marked “……”. A few moments worth watching:

| The user says | What it means | What the AI did |
| --- | --- | --- |
| 第二种，承许。定实。唯直出，不得落盘 | Option two, approved. Work it up into a plan I could hand to anyone. Show it here only, and write no file. | Wrote a seven-point plan in the chat and touched nothing on disk. |
| 查记 2027 年春节的日子。必核实。其后，插增 | Look up the date of Chinese New Year 2027 and note the source. Verification is not optional. Then work it in. | Found 6 February. The computer’s own lunar conversion said the 7th, so it calculated the new moon and settled on the 6th. |
| 〈并开一路，深搜 旧备忘.txt，签证哪天到期？可问。其后，断路。〉不问 | On a side track, comb through the old memo for the visa’s expiry date. You may ask me about that. Then close the track. On the main job, don’t ask. | Told the new visa from the old one, reported the date, closed the track, and left the table alone until told to fill it in. |
| 口气像家里人说话，弥漫全页。这条落忆 | Let the whole page sound like family talking. Commit that to memory. | Turned 就是今天 (“it’s today”) into the warmer 就是今天啦. A fresh session with a smaller model later read the note and offered 就是明天啦, “it’s tomorrow!” |
| 完毕！为盼！ | That’s all from me. I look forward to the result. | Answered 知悉 (“understood”), delivered, and listed what it had not been able to test. |

The [finished page](examples/还有几天/还有几天.html) and the [full transcript](examples/还有几天/实录.md) are in this repository. It was run on 26 December 2026. So that all 80 commands would come up, the user’s lines were composed for the occasion and sent in turn as each reply came back, and the dates in the table are made up. The AI doing the work and giving the answers was Claude, with access to files, the web and a browser. Its long-term memory was a file in the working folder, and the place it published to was a local git repository. Other tools will get as far as their own abilities allow, and should say so when they fall short.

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

To begin, say 从简。可懂？ (“Keep it brief. Clear?”). If the answer is 懂 (“Clear”), you are ready.

## A first handful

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

## Where the wording comes from

The usage table, the dictionary entries and the sample dialogue 《我认得路》 are reproduced from the book. [sources.md](references/sources.md) gives the original sentence and page for every rule in the first three sections of SKILL.md. The eight rules in its fourth section, 补则, were added for today’s AI tools and are not in the book.

The book is a linguistic projection of Chinese in 2050. These commands work today.

This repository is released under [CC BY 4.0](LICENSE).
