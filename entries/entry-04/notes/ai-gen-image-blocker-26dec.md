# Entry 04 草稿 · 豆包生成图去标记 / 加 QR — 阻塞备忘（26 Dec 2026）

## 背景

- 飞书草稿：`NC4Ud7RvRoUEwJxh80hcxsWlnIf`，标题 *Entry 04 draft — your turn: reading, judging, remixing*，rev 370。
- 用户反馈：文档里一张豆包生成图带 "Doubao AI generated" 标记，想去掉；并讨论是否在图上加二维码。
- 关联：Entry 03 封面图已在 `procomm-microlearning` 仓用纯像素 inpaint + PIL 叠 QR 跑通（见该仓 `gen_entry03_card.py`），脚本可复用。

## 本轮核实事实（VM 侧）

- OpenAPI 拉取文档共 388 个 block；块类型计数：text/heading/todo/list/table 等常规类型之外，唯一非标准块是 `block_type 999`，`block_id = doxcnE8Woxd0b6MJsddHkpXSIWg`，服务端返回 `undefined: {}`，**未下发 image element 或 file_token**。
- 该块即用户所说豆包生成图的判断**待用户确认**（API 不可见，未在浏览器目视核对）。
- 已尝试且未成功：
  - `docs +media-download --token <block_id>` → `1063001 invalid parameter`（块 id 不是 file_token）。
  - CLI fetch（xml / markdown）均无 `<img>` / `![]()` 图片语法；无评论 sidecar。
- 浏览器：VM profile 无飞书登录态，被 `accounts.feishu.cn` 登录页拦截；bu 只挂到该 VM profile，看不到本机 in-app 浏览器的其他标签。

## 机制判断（飞书一般情况，未实测本图）

- 块级 "AI 生成" 标签：不写进图片像素，下载为本地 PNG 后标签不随文件走。
- 图内像素水印 / 角标：下载后仍在，需纯像素 inpaint / 改色擦除；**不调用 AI 生图重做**。
- 加二维码不需要生图模型：`qrcode` + PIL 生成、白底圆角贴入图角、裁剪放大后 OpenCV 解码校验（Entry 03 已验证可行）。

## 待 Simon 决策（未授权前不动手）

1. 取图方式：① 直接把原图作为附件发到对话（推荐，闭环最快）；② 扫码登录 VM 浏览器后由 agent 进文档下载。
2. "DSH" 指代：是否就是纯代码 PIL 叠 QR；若是另一个具体工具/服务，需写明全称与用途。
3. 04 二维码目标 URL：04 线上页尚未发布；可选项为暂不加 QR、指向现有 04 HTML 梗概链接、或按 entry04 线上路径预留占位。

## 边界

- 本轮未重跑 hint-timing-sim 管道、未做多种子/消融、未选会议、未投稿、未联系会议方。
- 凭证不进仓库/issue/评论；去标记只用纯像素，不调生图模型。
