# 用 AI-SQL 和 PowerShell 打比方

本页借用两种代码的形式，通过打比方说明各个命令的原理，帮助熟悉 SQL 或 PowerShell 的用户和 AI 快速理解。这些代码并不是命令的实际实现。AI-SQL 是假想的 SQL 扩展，没有数据库能够运行。文中的数据表，以及 `Invoke-Wrap`、`Edit-It` 等函数，也是假想的。收到命令后，应当完成用户交代的工作，不要运行这些代码。如果本页与 [SKILL.md](../SKILL.md) 不一致，以 SKILL.md 为准。

AI-SQL 保留了 SQL 原有的写法，并增加了以下内容。其他大写单词按照英文本来的意思理解。

| AI-SQL | 意思 |
| --- | --- |
| `DO … BEFORE, AFTER, THEN` | 执行一项工作，并指定先后顺序 |
| `REQUIRED` | 这一步不能省略 |
| `ON DOUBT MAY ASK, DECIDE` | 遇到疑问时可以提问，或者自行处理并标注存疑 |
| `ONLY` | 只处理指定的内容 |
| `FROM NOW ON` | 从现在起一直有效 |
| `SAY, REPORT` | 写在对话中，或报告当前状态 |
| `ASK … EXPECT` | 提出问题，并等待对方回答 |
| `PROPOSE` | 提出建议，尚未确定 |
| `REWRITE … KEEPING` | 改写内容，但保留指定的部分 |
| `MEANING` | 根据含义判断，而不是逐字匹配 |
| `UNTIL` | 重复执行，直到满足条件 |
| `BY ai` | 由 AI 决定时机和方法 |
| `DRY RUN` | 试运行并显示结果，不正式生效 |
| `TRACK` | 在主路之外另开的一条工作线 |
| `APPROVE, GRANT … ONCE` | 批准起草或并入，或者批准发布一次 |
| `DELIVER, PUBLISH` | 交付给用户，或对外发布 |
| `GRANT USE, SELECT ON … TO stack` | 允许某个栈使用某个工具，或者只能查看 |
| `EVERY DAY AT` | 在指定的时间执行 |

## 一、假想的数据表

```sql
-- 步骤，主路、支路
CREATE TABLE job (id, what, state, due, seen, ord);
-- 正文
CREATE TABLE doc (id, part, title, body, fit);
-- 栈
CREATE TABLE stack (id, item, state, ask, advice,
  mark, urgent, ord, changed);
-- 存档
CREATE TABLE log (id, note, settled);
-- 底
CREATE TABLE base (path, kind, stack_id, version);
```

## 二、完整示例

> 插增。其前，必核实。其后，落盘。从简

```sql
SET reply = 'short';
-- 核实：后说，先做
DO verify BEFORE insert REQUIRED;
INSERT INTO doc VALUES ('她的原话') THEN REWRITE joints;
SAVE doc TO FILE 'map.md';
```

```powershell
# 必：未核实，不往下走
$ErrorActionPreference = 'Stop'
Test-It $it; Add-It $it; $doc | Out-File map.md
$result | Select-Object Summary
```

## 三、基本命令，80 个

| 用语 | AI-SQL | PowerShell |
| --- | --- | --- |
| 从简 | `SET reply = 'short' -- 事情照样办全` | `$result \| Select-Object Summary` |
| 回应 | `SAY CASE WHEN ok THEN '无误' ELSE why END FROM test` | `if ($ok) { '无误' } else { $why }` |
| 知悉 | `UPDATE job SET seen = TRUE WHERE id = 7 -- 不等于办完` | `$order.Read = $true # 不等于 .Done` |
| 可懂 | `ASK ai '可懂？' EXPECT '懂。'` | `if ($order.Read) { '懂。' }` |
| 报态 | `REPORT what, state FROM job` | `Get-Job \| Select-Object Name, State` |
| 报时 | `REPORT due FROM job WHERE id = 7` | `(Get-Date).AddMinutes($left)` |
| 总报时 | `REPORT MAX(due) FROM job -- 连同检验、交付` | `(Get-Date).AddMinutes(($steps \| Measure-Object Left -Sum).Sum)` |
| 后 | `SET zone = '美东' FROM NOW ON` | `$PSDefaultParameterValues['Get-ETA:Zone'] = '美东'` |
| 其前 | `DO verify BEFORE insert` | `Test-It $it; Add-It $it # 后说，先做` |
| 其后 | `DO wrap AFTER insert` | `Complete-It $it; if ($?) { Invoke-Wrap $it }` |
| 必 | `DO verify REQUIRED -- 未过，不往下走` | `param([Parameter(Mandatory)] $Verified)` |
| 默做 | `SET report = NONE` | `$ProgressPreference = 'SilentlyContinue'` |
| 默续 | `RESUME job 7 KEEPING rules` | `& $job @lastParams # 参数照旧` |
| 可问 | `DO work ON DOUBT MAY ASK` | `if ($doubt -gt $worthAsking) { Read-Host $question }` |
| 不问 | `DO work ON DOUBT DECIDE` | `Invoke-Work $it -Confirm:$false` |
| 默做不问 | `SET report = NONE; DO work ON DOUBT DECIDE` | `$ProgressPreference = 'SilentlyContinue'; Invoke-Work $it -Confirm:$false` |
| 回神 | `ASK ai '在否？' EXPECT '在。'` | `if (Test-Connection $ai -Count 1 -Quiet) { '在。' }` |
| 且慢 | `PAUSE job 7 BEFORE NEXT STEP` | `Suspend-Job $job` |
| 断 | `STOP job 7 -- 其余照办` | `Stop-Job $job # 其余照办` |
| 回题 | `RESUME job WHERE what = 'main'` | `Pop-Location` |
| 自回题 | `DO errand THEN RESUME job BY ai` | `Push-Location $errand; try { Invoke-Work } finally { Pop-Location }` |
| 断念 | `UPDATE plan SET active = FALSE WHERE name = 'map'` | `Disable-ScheduledTask 'map'` |
| 启念 | `UPDATE plan SET active = TRUE WHERE name = 'map'` | `Enable-ScheduledTask 'map'` |
| 全断念 | `DELETE FROM plan WHERE name = 'map'` | `Unregister-ScheduledTask 'map'` |
| 仅此 | `UPDATE doc SET body = 'new' ONLY WHERE id = 12` | `$doc \| Where-Object Id -eq 12 \| Edit-It` |
| 唯 | `SET allowed = ONLY verify` | `param([ValidateSet('Verify')] $Action)` |
| 欲引 | `PROPOSE QUOTE '听，听' FOR doc` | `$quote = @{ Text = '听，听'; Approved = $false }` |
| 不合 | `UPDATE quote SET fits = FALSE KEEPING body` | `$quote.Fits = $false # 原句仍留` |
| 入材 | `INSERT INTO material VALUES ('她的原话') -- 用法未定` | `$material += $it # 用法未定` |
| 不值 | `SELECT name FROM plan WHERE gain <= cost THEN SKIP` | `if ($gain -le $cost) { return }` |
| 查记 | `SEARCH web FOR '春节' RETURNING fact, source` | `$fact = Invoke-RestMethod $url; $source = $url` |
| 核实 | `COMPARE doc WITH source RETURNING differences` | `Compare-Object $text $source` |
| 全验 | `TEST ALL parts, joints` | `Invoke-Pester -Path . # 连同衔接` |
| 按 | `NOTE '图例要通用于各图' ON job` | `# 图例要通用于各图` |
| 并记 | `DO change ALSO INSERT INTO log VALUES ('旧题')` | `Add-Content notes.md $oldTitle` |
| 并开一路 | `OPEN TRACK 2 FOR options` | `$side = Start-Job { Get-Options }` |
| 断路 | `CLOSE TRACK 2 -- 成果不自动并入` | `Stop-Job $side # 成果不自动收回` |
| 点刺 | `UPDATE doc REPLACE 'old' WITH 'new' ONLY WHERE id = 12 THEN RESUME` | `$doc[12] = $doc[12] -replace 'old', 'new'` |
| 点跳 | `SELECT signature FROM letter ONLY WHERE id = 3` | `Invoke-Command $elsewhere { Get-Item signature }` |
| 断出 | `STOP errand THEN RESUME job` | `Exit-PSSession` |
| 考量 | `DRY RUN UPDATE doc SET title = 'new' RETURNING gain, cost` | `Rename-Item old.md new.md -WhatIf` |
| 考案 | `PROPOSE 3 plans ORDER BY gain - cost DESC` | `$plans \| Sort-Object Score -Descending \| Select-Object -First 3` |
| 承许 | `UPDATE ask SET answer = advice WHERE advice IS NOT NULL` | `$asks \| Where-Object Advice \| ForEach-Object { $_.Answer = $_.Advice }` |
| 定实 | `REWRITE plan AS steps (ord, what, test)` | `$plan \| Select-Object Order, Step, Test \| Export-Csv plan.csv` |
| 替之 | `UPDATE doc SET title = 'new'` | `$title = $it` |
| 并改 | `UPDATE doc SET body = 'new' WHERE part IN ('cover', 'title')` | `'cover', 'title' \| ForEach-Object { $doc.$_ = $new }` |
| 弥散 | `UPDATE doc REPLACE 'old' WITH 'new' CASCADE` | `$files \| Where-Object { -not $_.KeepOld } \| Edit-It` |
| 弥漫 | `REWRITE ALL doc IN TONE '家常'` | `$doc \| ForEach-Object { Set-Tone $_ '家常' }` |
| 拉齐 | `REWRITE doc 2, 3 LIKE doc 1` | `$b.Style = $a.Style` |
| 顺 | `REWRITE joints FROM doc ORDER BY id` | `foreach ($i in 1..($doc.Count - 1)) { Repair-Join $doc[$i-1] $doc[$i] }` |
| 消重 | `MERGE DUPLICATES IN idx BY MEANING` | `$index \| Sort-Object Name -Unique` |
| 落盘 | `SAVE doc TO FILE 'map.md'` | `$it \| Out-File map.md` |
| 直出 | `SAY doc -- 不另存` | `$it \| Out-Host # 不另存` |
| 并直出 | `UPDATE doc SET body = 'new' ALSO SAY body` | `$it \| Tee-Object map.md` |
| 回补 | `UPDATE doc SET body = '查得' WHERE body IS NULL` | `$doc \| Where-Object { -not $_.Body } \| ForEach-Object { $_.Body = $found }` |
| 回推 | `PUBLISH doc TO outer_doc -- 须先“钦了”` | `git push origin main # 须先“钦了”` |
| 落忆 | `SAVE '原声不剪' TO MEMORY` | `Add-Content memory.md '原声不剪'` |
| 装 | `SELECT name FROM skill WHERE installed` | `Get-Module -ListAvailable` |
| 深搜 | `SEARCH ALL doc FOR MEANING '签证'` | `Get-ChildItem -Recurse \| Select-String '签证' -Context 2` |
| 取适 | `SELECT id FROM doc ORDER BY fit DESC LIMIT 1 BY ai` | `$spot = $doc \| Sort-Object Fit \| Select-Object -Last 1` |
| 插增 | `INSERT INTO doc VALUES ('她的原话') THEN REWRITE joints` | `$doc.Insert($spot, $it); Repair-Join $doc` |
| 补句 | `UPDATE doc APPEND '补一句。' WHERE id = 12` | `$caption += '补一句。'` |
| 通用 | `REWRITE map_key FOR ALL map` | `function Get-Key($Map) { $Map.Key } # 通用于各图` |
| 打磨 | `REWRITE doc 12 KEEPING MEANING` | `$doc[12] = Edit-Wording $doc[12] -KeepMeaning` |
| 或言 | `PROPOSE OTHER WORDS FOR doc 12` | `Get-Rewording $it` |
| 整全 | `DO work ON doc UNTIL missing = 0` | `while ($todo = $doc \| Where-Object { -not $_.Done }) { $todo \| Complete-It }` |
| 收束 | `MERGE draft INTO final WHERE kept -- 不添新料` | `$draft \| Where-Object Keep \| Sort-Object Order` |
| 自收束 | `DO wrap ON doc WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap $it }` |
| 自适应 | `SET method = '最合适' WHEN conditions CHANGE BY ai` | `$method = if ($conditionsChanged) { 'b' } else { 'a' }` |
| 自优化 | `REWRITE doc UNTIL better IS NULL BY ai` | `while ($better = Find-Better $it) { $it = $better }` |
| 全体收束 | `DO wrap ON ALL book` | `Invoke-Wrap $book` |
| 全局收束 | `DO wrap ON ALL book, map THEN TEST joints` | `Invoke-Wrap ($book + $map)` |
| 全体自收束 | `DO wrap ON ALL book WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap $book }` |
| 全局自收束 | `DO wrap ON ALL book, map WHEN ready BY ai` | `if ($ai.ThinksReady) { Invoke-Wrap ($book + $map) }` |
| 冲刺 | `DO ALL job WHERE state <> 'done' THEN DELIVER` | `Get-Job \| Wait-Job \| Receive-Job` |
| 臻美 | `REWRITE doc UNTIL flaw = 0 -- 连同版面` | `while (Find-Flaw $it) { Repair-Flaw $it }` |
| 臻善 | `REWRITE doc UNTIL fact_flaw + logic_flaw + use_flaw = 0` | `while (Find-Flaw $it -Kind Fact, Logic, Use) { Repair-Flaw $it }` |
| 终 | `DO save AFTER ALL job` | `try { Invoke-Work } finally { $it \| Out-File map.md }` |
| 完毕 | `PASS TURN TO ai` | `return # 轮到对方` |
| 为盼 | `PASS TURN TO ai EXPECT '知悉。' THEN DELIVER` | `'知悉。'; $job \| Wait-Job \| Receive-Job` |

## 四、模块命令，60 个

| 用语 | AI-SQL | PowerShell |
| --- | --- | --- |
| 入言 | `SET language = '协作文言' FROM NOW ON` | `Import-Module 协作文言` |
| 出言 | `SET language = '平常话' KEEPING stack` | `Remove-Module 协作文言 # 栈.md 留着` |
| 从旧 | `SET commands = ONLY basic KEEPING stack` | `Import-Module 协作文言 -Function $basic80` |
| 可 | `APPROVE stack 3 FOR DRAFT` | `New-Item draft/3.md` |
| 准 | `APPROVE stack 3 FOR MERGE` | `git merge draft-3` |
| 钦了 | `GRANT PUBLISH ON doc TO ai ONCE` | `if ((Read-Host "$list 钦否？") -eq '钦了') { git push origin main }` |
| 底 | `REPORT kind, path FROM base -- 实底、虚底或无底` | `Get-ChildItem base -Recurse` |
| 实底 | `SAVE stack, sample, source TO base BY stack_id` | `Copy-Item 栈.md, samples, src base -Recurse` |
| 虚底 | `SAVE stack TO FILE '栈.md' -- 只存得下文本` | `$stack \| Set-Content 栈.md # 没有样品` |
| 无底 | `SAY stack WITH '未存，换了对话即失'` | `$stack \| Out-Host; Write-Warning '未存，换了对话即失'` |
| 内底 | `SELECT * FROM base -- 对话记录、历史版本在内` | `Get-ChildItem base -Recurse -Force` |
| 外底 | `SELECT * FROM base WHERE kind IN ('product', 'source')` | `Copy-Item product, src outer -Recurse # 先问“钦否？”` |
| 成品 | `SELECT * FROM base WHERE kind = 'product'` | `Get-ChildItem outer/product` |
| 交付 | `SELECT * FROM base WHERE kind = 'product' -- 同“成品”` | `Get-ChildItem outer/product # 同“成品”` |
| 存档 | `SAVE stack TO ARCHIVE ONLY WHERE changed` | `git add -u; git commit -m '只记变动'` |
| 刷档 | `SAVE stack TO ARCHIVE ONLY WHERE changed NOW` | `$writer.Flush()` |
| 读档 | `ASK user EACH item FROM log WHERE NOT settled` | `foreach ($x in $backlog) { Read-Host $x }` |
| 收好 | `SAVE stack TO ARCHIVE THEN STOP archive` | `$writer.Flush(); $writer.Close()` |
| 积压 | `SELECT * FROM log WHERE NOT settled` | `($log \| Where-Object { -not $_.Settled }).Count` |
| 消 | `UPDATE log SET settled = TRUE WHERE id = 5` | `$log[5].Settled = $true` |
| 撤销 | `ROLLBACK 1 STEP` | `git revert HEAD # 只退一步` |
| 进栈 | `INSERT INTO stack VALUES ('印本') AS DRAFT` | `$stack.Add(@{ Item = '印本'; State = 'draft' })` |
| 入栈 | `INSERT INTO stack AS CASE WHEN passed THEN READY ELSE DRAFT END` | `$x.State = if ($x.Approved -eq 'passed') { 'ready' } else { 'draft' }` |
| 补栈 | `INSERT INTO stack VALUES ('印本') AS DRAFT AFTER stack 2` | `$stack.Insert(2, @{ Item = '印本'; State = 'draft' })` |
| 转栈 | `DO sample ON stack 2 THEN ASK user` | `Copy-Item page.html samples/2.html` |
| 出样 | `DO sample ON stack 3 -- 只供查看，不改动` | `New-Sample 3 \| Out-Host` |
| 悬置 | `PAUSE stack 2 UNTIL user ANSWERS RETURNING ask, advice` | `$stack \| Where-Object State -eq pending \| Select-Object Id, Ask, Advice` |
| 注栈 | `MARK stack BY CONFIDENCE ONLY WHERE changed` | `Write-Host $new -ForegroundColor Blue # 或 Red、Gray` |
| 闯 | `DO advice ON stack 4 ON DOUBT DECIDE` | `$pending \| Where-Object Advice \| ForEach-Object { $_.State = 'ready' }` |
| 试闯 | `DRY RUN DO advice ON stack 4` | `Merge-Item 4 -WhatIf` |
| 彩排 | `DRY RUN DO ALL stack RETURNING flaws` | `$stack \| Merge-Item -WhatIf` |
| 通闯 | `SELECT COUNT(*) = 0 FROM stack WHERE state = 'pending' -- 是状态，不是命令` | `$allThrough = -not $pending` |
| 决行 | `COMMIT stack ELSE SAY '恕难决行。' WITH why` | `try { $stack \| Merge-Item } catch { "恕难决行。$_" }` |
| 填实 | `UPDATE stack SET mark = NULL -- 各色皆去` | `$stack \| ForEach-Object { $_.Mark = $null }` |
| 封栈 | `ASK user '封否？' WITH grey, red THEN LOCK stack` | `if ((Read-Host "灰 $grey 条，红 $red 条。封否？") -eq '封') { Lock-Stack }` |
| 回取 | `UPDATE stack SET state = 'draft' WHERE id = 5` | `$stack[5].State = 'draft' # 不删除` |
| 列栈 | `REPORT id, state, item FROM stack` | `$stack \| Format-Table Id, State, Item` |
| 排栈 | `REPORT ALL stack ORDER BY urgent DESC, id DESC KEEPING id` | `$stack \| Sort-Object Urgent, Id -Descending` |
| 栈顶 | `SELECT * FROM stack ORDER BY ord LIMIT 1` | `$stack[0]` |
| 栈底 | `SELECT * FROM stack ORDER BY ord DESC LIMIT 1` | `$stack[-1]` |
| 查栈 | `REPORT sealed, unsealed, pending, missed FROM stack` | `$stack \| Group-Object State -NoElement` |
| 捞 | `SELECT * FROM chat EXCEPT stack BY MEANING` | `$said \| Where-Object { $_ -notin $stack.Item }` |
| 点查 | `SELECT flaw, fix FROM doc LIMIT 5 THEN ASK user -- 准了才修` | `$doc \| Get-Random -Count 5 \| Find-Flaw # 准了才修` |
| 大栈 | `WHEN COUNT(stack) = 100 OPEN NEW stack` | `if ($stack.Count -ge 100) { New-Stack }` |
| 巨栈 | `WHEN COUNT(stack) = 1000 OPEN NEW giant_stack` | `$giant = 1..10 \| ForEach-Object { New-Stack }` |
| 爆栈 | `WHEN stack > capacity SAY '爆栈'` | `if ($size -gt $limit) { throw '爆栈' }` |
| 释出 | `SELECT * FROM stack -- 只供查看` | `Copy-Item draft/book.pdf preview/` |
| 主路 | `SELECT * FROM TRACK 1` | `git switch main` |
| 支路 | `SELECT * FROM TRACK 2` | `git switch side` |
| 并路 | `MERGE TRACK 2 INTO TRACK 1 ON CONFLICT ASK user` | `$side.Count; git merge side # 不一致处，由用户选` |
| 返话 | `SAY message THEN PAUSE UNTIL reply = '已回'` | `$message \| Set-Clipboard; $reply = Read-Host '对方原话'` |
| 列器 | `SELECT name, state FROM tools` | `Get-Tool \| Select-Object Name, State` |
| 接 | `GRANT USE ON calendar TO stack 1` | `$stack[1].Tools += '日历'` |
| 只读 | `GRANT SELECT ON calendar TO stack 1` | `$cal = [IO.File]::OpenRead('日历.ics')` |
| 可写 | `GRANT INSERT, UPDATE ON calendar TO stack 1 -- 不含删除` | `$cal = [IO.File]::OpenWrite('日历.ics')` |
| 断器 | `REVOKE ALL ON calendar FROM stack 1` | `$cal.Dispose()` |
| 遣 | `DO search BY helper RETURNING result ONLY` | `$job = Start-Job { Find-Record '旧档' }` |
| 候 | `PAUSE stack 1 UNTIL pictures = '已齐' THEN DO test` | `while (-not (Test-Path pictures)) { Start-Sleep 60 }; Test-It $it` |
| 定时 | `DO report EVERY DAY AT '08:00'` | `Register-ScheduledJob -Name report -Trigger (New-JobTrigger -Daily -At 8am) -ScriptBlock { Get-Progress }` |
| 限额 | `SET limit = '半小时' THEN REPORT BEFORE limit` | `$null = Wait-Job $job -Timeout 1800` |
