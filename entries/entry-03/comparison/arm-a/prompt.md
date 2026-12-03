# prompt.md

## 收到的指令（一字不差）

1. "把它的结构可视化出来。"
2. "只允许读上面这一个文件。**不要**打开 `/home/user/Doubao/chats/38456041501149186/work/spec/` 下任何文件，**不要**打开 `/home/user/Doubao/chats/38456041501149186/work/repo/entries/entry-03/` 下的 `demo/`、`skill/`、`comparison/` 任何文件，**不要**读 narration.md。"

补充任务原话（产出要求部分，照录）：

- "不要搜索网络，不要找这篇论文的原文或其他人的解读。"
- "不加额外方法、不加模板、不加框架说明；就按你自己的判断画。"
- "map.mmd — Mermaid 图（flowchart），外加 map.svg（用 `/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg` 渲染；渲染失败要写原因）。"

## 我实际做了什么

- 读取的文件：仅 `/home/user/Doubao/chats/38456041501149186/work/src/passage.txt`（一次 Read，全文 36 行，段落 P1–P11）。
- 读到的范围：Section 1 Introduction（P1–P3，p.1–p.2）与 Section 2 Literature review（P4–P11，p.2–p.3），止于 3. Method 之前。
- 工具：
  - Read（通读原文，未使用任何搜索/网络工具）；
  - Bash（创建输出目录、检查 `mmdc` 是否存在、渲染 SVG）；
  - Write（写 `prompt.md`、`map.mmd`、`output.md`、`selfcheck.md`）。
- 画图方式：按段落作为节点，按原文顺序与段间承接关系连边；实线表示原文明确读到的顺序/承接，虚线表示我推断的联系；未引入外部论文结构框架。
- 渲染命令：`/opt/vm/preinstall/npm-global/bin/mmdc -i map.mmd -o map.svg`（结果见 `map.svg` 与本目录日志；若失败，原因记录在 `output.md` / `selfcheck.md`）。
