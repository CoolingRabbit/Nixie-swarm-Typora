# dev-log · Nixie Swarm Typora 主题

## 环境信息

```
Model：Kimi K3 · High
Harness：Kimi Code Desktop 1.7.1
```

## 2026-12-21 · v1.0.0 首次构建

### 目标

根据 Typecho 博客主题 Nixie Swarm（`C:\KimiCode-local\Nixie-Swarm-Theme-main`）复刻 Typora 主题，亮色与暗色各一个主题文件；代码块在亮色主题中保持浅色底、暗色主题中为深色底，并处理两套语法高亮（CodeMirror 编辑器内实时高亮 + highlight.js 导出高亮）。

### 产出

- `nixie-swarm.css`（暗色）：直接沿用博客 CSS 变量——`#0D1117` 深灰蓝底、`#D97757` 赤陶橙主强调、`#788C5D` 橄榄绿、`#B04A3F` 铁锈；代码块为终端风格暗底（`#0D1117` + `#30363D` 描边）；语法高亮沿用博客 hljs/GitHub Dark 系（关键字 `#FF7B72`、字符串 `#A5D6FF`、注释 `#D4A574`、内置 `#FFA657`、标签 `#7EE787`）。
- `nixie-swarm-light.css`（亮色）：同色系亮色镜像，暖纸白底 `#FAF6F2`；强调色按对比度加深（赤陶橙 `#B85C3E`、橄榄绿 `#5E7147`）；代码块浅色底（`#F6F1EB` + `#DDD3C9` 描边）；语法高亮按同角色映射为 GitHub Light 系（关键字 `#C93C37`、字符串 `#0A3069`、注释 `#93704A`、内置 `#953800`、标签 `#116329`）。

### 复刻的博客视觉细节

- h2 暖橙侧边条、h3/h4 hover 显示 `#` 锚点
- 引用块：暖橙左边条 + 半透明橙底，中文不斜体
- 表格：橄榄绿 mono 大写表头、斑马纹、圆角描边
- 链接：下划线滑入动画 + 辉光 text-shadow
- kbd：键帽风格（渐变 + 3px 底边模拟键程）
- 行内代码：橙字 + 深/浅代码底 + 细描边
- hr：64px 居中短分隔线；列表 marker 用赤陶橙
- 正文字号 17px、行高 1.85、最大栏宽 46rem（与博客正文一致）
- 选区：`rgba(217,119,87,0.35)` 橙色选区
- Typora 窗口/侧栏变量（`--bg-color`、`--side-bar-bg-color` 等）同步主题色

### 语法高亮双覆盖

- CodeMirror token（`.md-fences .cm-*`）：编辑器内实时渲染
- highlight.js 类（`.md-fences .hljs-*`）：导出 HTML / 复制为 HTML 时生效

### 验证

在 Kimi Code 内置浏览器中构建测试 HTML（`#write` 容器 + 模拟 hljs 类名）分别截图检查：暗色与亮色的标题、行内代码、链接、键帽、代码块高亮、引用块、表格、列表、分隔线均渲染正确。测试文件位于 `.tmp`，验证后已删除。

### 安装

两个 CSS 已复制到 `%APPDATA%\Typora\themes\`，重启 Typora 后主题菜单出现 `Nixie Swarm`（暗）与 `Nixie Swarm Light`（亮）。源文件保留在本目录作为版本源。

## 2026-12-21 · 上传至 GitHub

- 应主人要求将主题上传至 https://github.com/CoolingRabbit/Nixie-swarm-Typora（账号 CoolingRabbit，与本主题归属一致，空仓库）
- 新增 `README.md`（安装说明、特性、双配色表、四张预览截图）与 `LICENSE`（MIT，主人默认偏好）
- 预览截图复制自本次验证截图，置于 `assets/screenshots/`
- 本目录初始化为 git 仓库（分支 main，user：CoolingRabbit），首次提交 `ff21765`，经 git push 上传
- 文件夹内发现主人放入的「主题样式展示.md」（Warm White 主题测试文档，与本主题无关），已从提交排除并保留在本地

## 2026-12-21 · v1.0.1 代码块去除滚动条

- 问题：v1.0.0 沿用博客网页端「超长代码横向滚动」的行为（`white-space: pre; overflow-x: auto`），导致 Typora 中代码块长行出现横向滚动条，主人反馈不想要
- 修改：两个主题文件的 `.md-fences` 改为 `white-space: pre-wrap; overflow-wrap: anywhere; word-break: break-word; overflow-x: hidden`，长行自动换行；同时给 `.md-fences .CodeMirror-line` 加换行规则，覆盖编辑器内 CodeMirror 渲染
- 已同步至 `%APPDATA%\Typora\themes\` 并推送 GitHub

## 2026-12-24 · v1.1.0 排版收紧、基线对齐与 A4 PDF 重构

### 背景

主人反馈四点问题：A4 PDF 文字太大、行距过多；`kbd` 与正文文字不在同一水平；希望优化标题、嵌套引用、行内代码与列表行间距。配色与视觉特征继续对齐 `Nixie-Swarm-Theme` 博客仓库（已读取私有仓库 `design-spec.md`、`style.css` v2.2.0 与 `layout.css` v2.2.0），设计方向沿用博客 `layout.css` 的细线、6px 以内圆角、弱阴影与 mono 标签体系。

### 根因定位

1. **A4 过松**：旧版 `#write` 固定 `17px / 1.85`（行盒 31.45px ≈ 23.6pt），段后 `1.5em`（25.5px ≈ 19.1pt），`li` 间距 `0.4em`；`#write` 有 32px 左右内边距，和 Typora 导出页边距、`body.typora-export` 内边距叠加；h1–h4 用 `rem` 而主题未定义根字号，继承 `base.css` 的 `html { font-size: 14px }`。
2. **`kbd` 错位**：旧版用 `padding: 1px 8px 2px` + 3px 底边，未设 `display` 与 `vertical-align`，继承 Typora `base.css` 的 `vertical-align: middle`，内部文字随键帽外框几何中心偏移；同时 `code, tt` 未指定基线对齐。
3. **嵌套引用与列表**：所有层级引用共用 4px 橙条、橙色底与 14px 22px 内边距，嵌套后叠色并吃掉横向宽度；`base.css` 对 `li p` 设了 `0.5rem` 上下边距，与嵌套列表外边距叠加。
4. **导出新发现（实测抓到）**：
   - Typora `base.css` 的 `.typora-export li` 默认 `white-space: pre-wrap`，会把 `<li>` 内标签间换行渲染成真空行，造成序号单独占一行、列表项间距异常放大。主题必须给 `li` 显式设置 `white-space: normal`。
   - 暗色主题 `:root { color-scheme: dark }` 在 Chromium 打印时会将页面画布渲染为 `#121212`，即便 `html, body` 背景改为白色，页边距外圈仍是深灰。需在 `@media print :root` 设置 `color-scheme: light` 并加 `@page { background: #FFFFFF; }`。
   - `:is(#write, .ty-document)` 特异性为 `(1,0,0)`，代码块内 `pre code` 复位若只写 `.ty-document pre code` 会输给行内代码规则；多选择器经辅助函数生成时也必须逐个加作用域，不能给整串只加一次前缀。

### 官方约束核对（来自 `typora/support.typora.io`）

- Windows / Linux 的 Typora PDF 导出与打印**只支持亮色主题**（`Export` 文档原文）。
- 纸张尺寸和页边距由「偏好设置 → 导出 → PDF」设置；页眉页脚需要足够上下边距。因此主题不写死 `@page` 的 `size` / `margin`（与官方 `base.css` 注释掉固定边距的做法一致）。
- Typora 自定义主题规范建议默认字号放在 `html`，元素用 `rem` / `em`，以便偏好设置中的自定义字号生效；本版设 `html { font-size: 15px }`、`#write { font-size: 1rem }`，打印 `html { font-size: 10pt }`。
- 代码围栏官方语言列表不含 `batch` / `bat`，Windows 批处理按 `text` 展示比误用 `shell` 更准确。
- GitHub Style Alert（Typora 1.8+）需在偏好设置中启用；DOM 类名为 `blockquote.md-alert.md-alert-{type}` 与 `.md-alert-title`、`.md-alert-text-container`。

### 关键参数（屏幕 → A4 打印）

| 项目 | v1.0.1 | v1.1.0 屏幕 | v1.1.0 打印 |
| --- | --- | --- | --- |
| 根字号 `html` | 继承 14px | 15px | 10pt（13.333px） |
| 正文 `#write` | 17px | 15px（`1rem`） | 10pt（`1rem`） |
| 正文行高 | 1.85（31.45px） | 1.72（25.8px） | 1.6（约 16pt） |
| 段后间距 | `1.5em`（25.5px） | `0.8em`（12px） | `0.52em`（约 5.2pt） |
| 列表项间距 | `0.4em` | `0.2em` | `0.14em` |
| h1 / h2 / h3 | 26.6 / 21 / 17.92px | 27.75 / 20.4 / 17.25px | 17.2 / 13.4 / 11.4pt |
| 代码块字号 / 行高 | 0.86rem / 1.7 | 0.86rem（12.9px）/ 1.62 | 0.82rem（8.2pt）/ 1.52 |
| 页背景 | 暖纸白铺满正文区 | 暖纸白 / 深灰蓝 | 纯白，暗色主题同样切白底 |
| `#write` 宽度与内边距 | 46rem + 32px | 46rem + 40px | `max-width: none`、零内边距 |

### 对比度修正

- 亮色行内代码文字从 `#B85C3E`（在 `#EFE7DF` 上约 3.7:1）改为 `#A4462B`（在代码底 `#F1E9E1` 上 5.01:1、纸底上 5.6:1）。
- 亮表头文字从 `#5E7147`（在 `#EFE7DF` 上 4.37:1）改为 `#4E613B`（在新表头底 `#F0E8DF` 上 5.59:1）。
- 亮色语法注释色从 `#93704A`（4.05:1）调深为 `#82613C`（在代码底上约 5:1）。
- 五种 Alert 标题文字（叠加各自浅底后）亮色最低 5.21:1、暗色最低 5.91:1。
- 主按钮文字：暗色用 `#0D1117` 配 `#D97757`（6.06:1），亮色用 `#FFFFFF` 配 `#B85C3E`（4.53:1）。

### 验证结果

环境：沙箱 Chromium + Typora 官方 `typora-theme-toolkit` 的 `base.css` / `base-control.css` / `codemirror.css`，代码围栏用 highlight.js 生成 `.hljs-*` DOM 模拟导出，未运行 Typora 桌面客户端本体。

- CSS 自定义属性引用检查：两份主题均无未定义的 `var(--*)`。
- `kbd` 文字基线与相邻正文基线差：屏幕亮色、屏幕暗色各测 8 个样本，全部为 `0px`；键帽外框高 `20.75px`，小于 `25.8px` 行高，不撑高行盒。打印态基线差同样为 `0px`。
- 同一篇整理后的安装流程稿，A4 四边 18mm 页边距导出：v1.0.1 亮色主题为 **12 页**，v1.1.0 为 **4 页**（原文档 + v1.0.1 为 10 页）。PDF 正文实测字号从 `12.8pt` 降至 `10pt`。
- `主题样式展示.md` 用 v1.1.0 亮色导出 A4 为 **5 页**，标题无页尾孤行、短代码块不跨页拆分、表格行不跨页断行。
- 暗色主题 `@media print` 纸张四角像素采样均为 `(255, 255, 255)`，代码 token 自动切换为浅色高对比色板。
- 官方工具包 `lorem.html`（含真实 CodeMirror 行号 DOM）渲染检查：无横向滚动溢出。

### 产出与仓库边界

- 更新 `nixie-swarm.css`、`nixie-swarm-light.css`（版本号 `1.1.0`，文件名不变，可直接覆盖安装）。
- 重写 `README.md`，补充 PDF 导出建议、`.user.css` 微调方式、Alert 开关与中文标签片段、对比度参数与验证边界。
- 新增根目录 `主题样式展示.md`（替换原先残留的 Warm White 文案与 `#0E70DF` 蓝色参数，改为 Nixie Swarm 专用测试稿）与 `preview/主题样式展示-A4预览.pdf`。
- 重新生成四张 `1600×1050` 横版预览图和一张 A4 预览图，均在 Chromium 渲染生成，非 Typora 客户端截屏。
- 主人的内部装机 SOP 与内部密码未放入本公开主题仓库文件内。

## 2026-12-24 · 补充：SOP 确认意见与 v1.1.0 推送边界

- 主人确认装机 SOP 最终口径：先修改计算机名为固定资产编号再激活（使微软账户绑定的设备名称准确显示为固定资产编号）；领取自带权益与 Office 绑定统一使用「统一微软账户」；分区表固定使用 `GUID`（GPT），无 Legacy + MBR 老机器；批处理与配置脚本文件名统一修正为 `Bandizip Setting - YYYYMMDD.reg`，扩展快捷方式为 `Edge扩展 - AdGuard`；移除激活用微软账户改为「在 Windows 账户设置中找到并移除」，不写死具体页签路径。SOP 含内部信息，仍不进入本公开仓库。
- v1.1.0 文本文件（`nixie-swarm.css`、`nixie-swarm-light.css`、`README.md`、`dev-log.md`、`主题样式展示.md`）通过 GitHub MCP `push_files` 提交至 `main` 分支。
- 已核对官方 `github-mcp-server` 源码：`push_files` 以 `TreeEntry.Content`（默认 UTF-8）写文件，`create_or_update_file` 将字符串转为 `[]byte(content)`，二者均不适合传输二进制 PNG/PDF（会造成非 UTF-8 字节损坏）。因此远端 `assets/screenshots/*.png` 保留 v1.0.1 历史文件不冒充新图，README 预览区已写明该状态；新渲染的 5 张截图与 `preview/主题样式展示-A4预览.pdf` 均包含在本地 `Nixie-swarm-Typora-v1.1.0.zip` 中，可用本地 `git push` 无损补齐并去掉 README 中的同步说明。

## 2026-12-24 · v1.1.1 任务列表复选框水平对齐修复

- 问题：主人发现任务列表复选框与文字不在同一水平线上。
- 实测定位：在浏览器中测量勾选框中心与首行文字行盒中心，旧版屏幕差值为 `-6px`（勾选框偏高 6px），打印差值为 `-3px`；`input` 计算 `margin-top` 为 `0px`。
- 根因：主题列表清理规则 `:is(#write, .ty-document) li > :first-child { margin-top: 0 }` 特异性为 `(1,1,1)`，高于 `.md-task-list-item > input` 的 `(0,1,1)`；复选框 `<input>` 恰好是 `<li>` 的第一个子元素，上边距被强制归零，`top: 0` 时勾选框贴到了 `<li>` 顶部。
- 修复：为任务复选框单独设置 `:is(#write, .ty-document) .md-task-list-item > input[type="checkbox"]`（特异性 `(1,1,2)`），显式 `box-sizing: border-box; width: 0.95em; height: 0.95em; margin: 0; padding: 0`，以 `transform: translate(-1.45em, calc(0.84em - 0.475em))` 对齐屏幕行高 1.68 的首行中心；打印态行高 1.56 对应偏移 `calc(0.78em - 0.475em)`。同时将该规则加入打印色彩保留列表。
- 验证（Chromium + Typora 官方 base.css / base-control.css）：紧凑文本、含 `<kbd>` / `<code>` 行、多行折行首行、`<p>` 包裹松散项、引用内任务、普通列表嵌套任务共 6 种场景，屏幕亮色与暗色 `lineCenterDelta` 均为 `+0.1px`，勾选框右缘与文字间距 `7.5px`，不撑高行盒。
