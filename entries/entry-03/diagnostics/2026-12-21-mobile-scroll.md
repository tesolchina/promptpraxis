# Entry 03 手机端滚动卡死 · 诊断记录（2026-12-21）

线上：https://procomm.ieee.org/ai-resources/prompt-and-praxis/entry03/ （WP page 14120）
Issue：tesolchina/promptpraxis#31
状态：只做诊断，未改线上。

## 页面结构（三层 iframe）

1. WP 外壳：procomm.ieee.org，iframe `#pp-entry-frame`（class `pp-embed-frame`），
   初始高度 640px，监听 `pp-height` postMessage 回传高度。
2. 外层 embed：https://workshops.aitutor.ink/blog-ieee/03-embed.html?v=3 （跨域）
3. 两个内层面板：`entry03-skill.html`、`entry03-jwa.html`（与外层同域），
   包在默认折叠的 `<details class="e3-panel-toggle">` 里，`scrolling="no"`，CSS `min-height:420px`。

## 已排查（未发现显式滚动锁）

- 三份 embed 静态文件：body/html/容器均无 `overflow:hidden`、`position:fixed`、`100vh`、
  `touch-action` 锁定；内层面板响应式断点已把多列网格收成单列（720px）。
- 主题样式表 `ieee-dci/style.css`、`css/styles.css`、`js/scripts.js`：
  移动端只有 `body{overflow-x:hidden}`（横向）；移动端菜单 `#main-nav` 默认
  `hidden-sm hidden-xs`，打开由 JS 加 inline `display:block !important`，关闭 `.hide()`。
- Masterslider JS 未在本页入队（body class 残留）。
- 外壳祖先链（iframe → e3body → entry-content → … → body → html）：
  全部 `overflow:visible`、`position:static`。
- 无头 Chromium 390×844（is_mobile + has_touch）：外壳 scrollHeight 8729，
  无任何元素宽出视口；控制台无面板相关 JS 报错（仅有 403/404/503 资源噪音）。

## 最可疑机制（待真机证实，勿当结论）

iOS Safari / 部分安卓内核对嵌套、跨域 iframe 有已知的触摸滚动分派限制：
手指在 iframe 区域内拖动时，滚动事件常不回到外层页面；桌面鼠标滚轮会穿过 iframe，
所以桌面正常。若 iframe 回传高度滞后于真实内容，被裁剪区域就成为触摸死区，
表现为「上下都动不了」；刷新后测量时序变化，偶发恢复。

已知 WebKit 长期行为记录：
- WebKit bug 149264：iOS 会「flatten」iframe，避免用户困在嵌套滚动层；跨域分派仍有边界。
- Ionic 论坛 2020：iframe 滚到底后父页面在 iOS Safari/Chrome 不再滚，桌面与安卓正常。

## 已确认的遗留小问题（无害）

外壳里一段滚动深度上报脚本查找 `#pp-frame`，实际 id 是 `pp-entry-frame`，
脚本拿到的 frame 恒为 null，不产生锁定；可顺手修正选择器。

## 当前环境复现边界

- bu 浏览器后端没有移动端仿真/CDP 设备覆盖。
- vm 无头 Chromium 是桌面内核，无法复现 iOS 触摸分派。
- 未确认：用户用的是 iOS Safari、安卓 Chrome 还是微信内置浏览器；
  卡住时页眉/页脚区域能否滚动；卡住前是否点开过移动端菜单。

## 修复方向（待拍板）

A. 先真机复测收集信号：浏览器/系统、iframe 外区域能否滚、控制台报错、菜单状态。
B. 小修：改选择器错配；高度链路加兜底（details 展开/ResizeObserver 后强制重测）。
C. 结构修复：窄视口把 embed 内容改为同域内嵌（去掉跨域 iframe 这层），
   或手机端给独立全屏页链接；改动最大、最稳。
