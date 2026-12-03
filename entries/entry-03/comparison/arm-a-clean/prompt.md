# prompt.md

## Original instruction (verbatim)

> 请把下面这段文字的结构可视化出来。
>
> 唯一输入文件：
> `/home/user/Doubao/chats/38456041501149186/work/src/passage.txt`
>
> 限制：
> - 只读这一个文件。不要打开 `/home/user/Doubao/chats/38456041501149186/work/` 下的 `spec/`，也不要打开 `repo/entries/entry-03/` 下任何子目录（那里有别人的成果，会污染这次）。
> - 不上网，不查找这篇论文的原文或他人的解读。
> - 不添加任何方法论、模板或检查清单，就按你自己的判断画。
>
> 产出（写进 `/home/user/Doubao/chats/38456041501149186/work/repo/entries/entry-03/comparison/arm-a-clean/`，不要 commit / push）：
> 1. `prompt.md` — 把你收到的这一句指令原样写下，并记录你实际做了什么。
> 2. `map.mmd` 与 `map.svg`（`/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg`；失败要写原因）。
> 3. `output.md` — 一段英文说明：这张图里每个节点是什么、每条边代表什么关系、哪些是原文明确写出来的，哪些是你自己推断的。
> 4. `notes.md` — 英文，两三行：你读这段文字时最先注意到的是什么、你决定不画的是什么。
>
> 返回：产物绝对路径、节点数与边数、其中带页码标注的节点与边各多少、你认为图中最不确定的一处关系是什么。

## What I actually did

1. Read only `/home/user/Doubao/chats/38456041501149186/work/src/passage.txt` (P1–P11, p.1–p.3). Did not open `spec/`, other `repo/entries/entry-03/` subdirectories, or any external source.
2. Split the passage into its two stated sections (Section 1 Introduction = P1–P3; Section 2 Literature review = P4–P11), then into paragraph-level nodes and content-level child nodes.
3. Wrote `map.mmd` as a Mermaid flowchart: section nodes → paragraph nodes (each tagged `[Pn] p.x`) → child nodes carrying the arguments, cited studies, concerns, and the research question. Solid edges show within-paragraph containment and paragraph-to-paragraph flow; one dotted edge marks a cross-reference I inferred.
4. Rendered `map.svg` with `/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg`; exit code 0, no render failure.
5. Counted nodes/edges programmatically and recorded explicit vs inferred relations in `output.md`, and reading notes in `notes.md`.
6. No commit or push was performed.
