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
