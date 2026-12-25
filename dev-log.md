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

## 2026-12-24 · v1.2.0 代码结构整体重构（零视觉回归）

- 背景：v1.1.0 与 v1.1.1 的功能修补已稳定，但两份 CSS 存在手工双写维护的结构风险。本次只做代码结构与可维护性重构，不改变既有视觉与排版。
- 重构前静态体检结果：
  - 两份文件各 826 行；去掉 `:root` 后，屏幕部分 17KB 代码仅 3 行不同（`h1::after` 发光阴影、`.hljs-deletion`/`.hljs-addition` 透明度），`@media print` 部分 178 行 100% 逐字节相同。
  - 定义了 103 个自定义属性，其中品牌色板层有 14 个变量（`--bg-secondary`、`--bg-code`、`--bg-terminal`、`--border`、`--text-*`、`--accent-clay-*` 等）定义后从未被 `var()` 引用，语义变量直接抄写了重复 hex 字面值。
  - `:is(#write, .ty-document)` 字面量出现 114 次（约占总字符数 10%）；存在 3 条冗余规则：独立的 checkbox `accent-color` 规则（已被高优先级复选框规则覆盖）、打印态复选框 `transform` 覆写（与行高魔数重复耦合）、打印态重复的 `#write` 首标题 `margin-top: 0`。
  - 复选框纵向偏移把行高一半写死为魔数（屏幕 `0.84em`、打印 `0.78em`），修改列表行高需手工同步多处。
  - 打印块 `:root` 变量块缩进为 2 空格与相邻 4 空格不一致，存在行尾空格；打印连续标题分页保护只写了 `#write` 分支，漏了 `.ty-document`。
- 架构决策与刻意不用的方案：
  - 不拆成根目录 CSS 用 `@import` 引公共文件：Typora 导出 HTML 勾选内嵌样式时不会把外部相对路径 `@import` 内联进去。改为保留两份自包含根目录 CSS，仓库内提供 `src/` + `build.py` 生成，并在构建时断言两份产物非 `:root` 部分逐字节相等。
  - 不使用原生 CSS 嵌套与 `@scope`：需兼容较旧 Typora 的 Electron 内核；源码里用 `@W` 简写，构建时展开为 `:is(#write, .ty-document)` 标准平铺 CSS。
  - 不把 `:is(#write, .ty-document)` 统一改成 `:where(...)` 或全部加 ID 加权：前者会丧失对 Typora `base.css`（如 `.typora-export li`）的压制力；后者会让容器 `.ty-document` 在打印时特异性超过裸写的 `.ty-document` 打印规则（实测导致屏幕 `padding` 在打印下反杀打印 `padding: 0`）。因此容器选择器 `#write, .ty-document` 保持与打印块对称的写法。
- 分层变量约束（本次重构实测总结出的关键机制）：
  - 自定义属性在定义它的元素上完成 `var()` 替换；未被 `@media print :root` 直接覆盖的下游变量，若引用了被打印覆盖的上游变量，会在打印媒体重新求值时跟着变（例如 `--active-file-text-color: var(--link-hover)` 会在打印下因 `--link-hover` 变为 `#9C4A2F` 而变色；暗色 `--alert-note-bar: var(--accent)` 也会因 `--accent` 变化而改变 Alert 边条色）。
  - 因此规定：L1 品牌调色板变量不在 `@media print` 中覆盖；L2 语义变量从 L1 派生并在打印色板中按需覆盖；Typora 宿主 UI 变量与 Alert 五色局部变量只引用 L1 品牌变量或固定色值，不引用 L2 语义变量。
- 落地改动：
  - 新增 `src/palette-light.css`、`src/palette-dark.css`、`src/components.css`、`src/print.css` 与零第三方依赖的 `build.py`（支持 `--check` 防手改漂移、`--out-dir` 指定输出目录）。
  - 14 个原先悬空的品牌变量全部接入 `var()` 引用链；h1 灯管阴影与 hljs 增删底色抽成变量后，亮暗共享规则差异从 3 行降为 0 行。
  - 复选框 transform 统一为 `translate(-1.45em, calc(var(--lh-li) * 0.5em - 0.475em))`，与 v1.1.1 的屏幕/打印偏移数学等价。
  - 删除 3 条冗余规则与打印块内重复属性声明，合并同特异性分组选择器，修复 `:root` 打印块缩进与行尾空格，补全 `.ty-document` 下连续标题 `break-before: avoid`。
- 零回归验证（环境：沙箱 Chromium + Typora 官方 `base.css` / `base-control.css` / `codemirror.css` + 模拟导出 DOM，未运行 Typora 桌面客户端本体）：
  - 9 个测试场景：暗/亮 × 容器类型（`#write`、`.ty-document`、`#write.typora-export-content`）× 屏幕 1280px / 窄屏 640px / `@media print`，每场景 429 个 DOM 元素节点。
  - 全量对比约 370 个标准 CSS 计算属性（含 `::before` / `::after` / `::marker` 伪元素）及 `getBoundingClientRect()` 坐标：8 个场景标准属性与坐标差异均为 **0**；第 9 个场景（无 ID 的 `.ty-document` 打印态）仅有预期的 6 项连续相邻标题 `break-before` 从 `auto` 变为 `avoid`（即本次补全的分页修复），坐标差异为 0。
  - 自定义属性计算值除新增的 4 个变量（`--lh-li`、`--h1-glow-shadow`、`--syn-del-bg`、`--syn-add-bg`）外，其余 103 个原有变量前后完全一致。
  - 用亮色与暗色分别导出装机 SOP 和主题样式展示稿共 4 份 A4 PDF，页数与 v1.1.1 相同（4 页 / 5 页），150 DPI 渲染逐像素对比差异像素数为 **0**。
  - 浏览器 CSSOM 解析叶子规则数：重构前 162 条，重构后 159 条，差值 -3 恰好等于人工确认删除的 3 条冗余规则，无格式化误删。

## 2026-12-25 · v1.3.0 新增黑白打印专用主题 Nixie Swarm Print

- 需求来源：主人需要黑白打印机专用版本，并明确不能是原主题简单去色（否则与彩色文件直接黑白打印无区别）。
- 去色问题分析：赤陶橙（`#B85C3E`）与橄榄绿（`#5E7147`）灰度明度接近，彩色版一级橙色引用与二级橄榄绿引用转灰后层级趋同；浅彩底转灰成脏纹；表头浅灰底对比弱；Typora 导出复选框带 `disabled` 被 UA 画成浅灰框。
- 设计方案（纯墨排印风，屏幕与打印统一白底灰阶，屏幕即打样）：
  - 新文件 `nixie-swarm-print.css`（Typora 菜单显示 `Nixie Swarm Print`）；`color-scheme: light`，规避 Windows / Linux PDF 导出只支持亮色主题的官方限制。
  - 墨度：正文/标题/代码/表头字对比度 `21:1`（`#000` on `#FFF`）；代码注释 `#595959`（对比度约 `7.0:1`）；脚注覆盖 `base.css` 的 `.footnotes { opacity: 0.8 }` 为 `1`，防止整块发灰。
  - 线型层级：引用三级为 `3px solid #000` → `2px dashed #000` → `1px solid #595959`；Alert 五类用左边线线型与宽度区分（Note `3px solid`、Tip `4px double`、Important `5px solid`、Warning `3px dashed`、Caution `5px double`），中途曾尝试给 Important/Caution 加单边 `border-top`/`border-bottom`，截图检查呈半拉横框线视觉断裂，已改为纯左边线。
  - 组件材质：表头黑底白字去斑马纹改细灰横线；行内代码白底细框；链接纯黑下划线（`.md-toc a` 覆写无下划线避免目录琐碎）；键帽白底黑框 2px 下沿；`mark` 反白；`hr` 加粗 2px。
  - 自绘复选框：`appearance: none` + `1.3px` 黑框白底 + 内联 data URI SVG 黑色对勾（`checked` 时背景显示），`opacity: 1` 覆盖 disabled 样式，打印 `print-color-adjust: exact` 保留对勾。
  - 代码高亮：keyword / built_in / title / built-in 加 `font-weight: 700`，注释保持常规字重 `#595959`。
- 构建集成：新增 `src/palette-print.css`、`src/components-print.css`、`src/print-print.css`；`build.py` 组装顺序为共享 `components.css` → `components-print.css` → 共享 `print.css` → `print-print.css`（末层覆盖共享打印块中的彩色 `:root` 值、`h1::after` 背景与链接下划线色）。亮暗共享规则不变，仅文件头版本号随仓库升为 `1.3.0`（已用 diff 确认亮色 CSS 与 v1.2.0 仅版本号一行不同）。
- 验证（沙箱 Chromium + Typora 官方 base.css，未运行 Typora 桌面客户端本体）：
  - SOP 黑白版 A4（四边 18mm）导出 **4 页**，字号集合与彩色亮色版逐项相同（正文 `10pt`）；主题展示稿黑白与彩色均为 6 页，分页位置一致。
  - 生成「彩色直接转灰」与「黑白设计版」同页对比图及局部放大图检查：表格、代码、引用、复选框清晰度差异显著。
  - 仓库新增 `.gitignore` 沿用；二进制对比图（`compare-detail-p4.png`、`compare-full-p1.png` 合成说明见 README）、`mono-1.png` 截图与黑白预览 PDF 仅收录于本地 zip，不上传远端。
