# Nixie Swarm · Typora Theme

配套 [Nixie Swarm（Typecho 博客主题）](https://github.com/CoolingRabbit/Nixie-Swarm-Theme) 的 Typora 主题，包含暗色 `nixie-swarm.css` 与亮色 `nixie-swarm-light.css` 两个独立主题文件。

设计语言：深灰蓝底 / 暖纸白底 + 赤陶橙主强调 + 橄榄绿、铁锈辅色 + 克制的 Nixie 灯管点缀。当前版本 v1.2.0。v1.1.0 起排版策略向博客 `layout.css`（v2.2）的细线、低圆角、少阴影风格收敛，并把 A4 PDF 导出与屏幕阅读分开调校；v1.2.0 为内部代码结构重构，视觉与排版效果保持不变。

## 预览

### Nixie Swarm（暗色）

![dark-1](assets/screenshots/dark-1.png)
![dark-2](assets/screenshots/dark-2.png)

### Nixie Swarm Light（亮色）

![light-1](assets/screenshots/light-1.png)
![light-2](assets/screenshots/light-2.png)

> **预览图同步说明**：上方图片路径对应的文件当前若仍显示宽松行距，说明它们是 v1.0.1 的历史截图。最新预览图与 A4 预览 PDF 已生成在本地发布 zip 中；由于本次通过 GitHub MCP 提交文本文件（接口仅按 UTF-8 字符串写入，无法无损传输二进制图片与 PDF），远端二进制截图暂未覆盖，后续用本地 `git push` 更新 `assets/screenshots/` 即可替换。

## 安装与升级

1. 下载两个 CSS 文件：`nixie-swarm.css`（暗色）与 `nixie-swarm-light.css`（亮色）。
2. 打开 Typora → 偏好设置 → 外观 → 打开主题文件夹。
3. 将两个 CSS 文件复制进去；覆盖旧版本同名文件前先备份原文件。
4. 重启 Typora，在「主题」菜单选择 `Nixie Swarm` 或 `Nixie Swarm Light`。

也可在「偏好设置 → 外观」中勾选系统浅色/深色模式分别使用对应主题。根目录附带的 `主题样式展示.md` 是主题专用测试稿，放到任意位置用 Typora 打开即可逐项检查。

## 源码目录与二次开发

日常安装只需要根目录的 `nixie-swarm.css` 和 `nixie-swarm-light.css`，它们是完全独立的纯 CSS 文件（不依赖 `@import` 外部文件，导出 HTML 内嵌样式时不会丢样式）。

这两个文件由仓库内的 `build.py`（仅依赖 Python 3 标准库）从 `src/` 目录生成：

```text
src/
  palette-light.css   亮色品牌色板、语义变量、Typora 宿主 UI 变量
  palette-dark.css    暗色品牌色板、语义变量、Typora 宿主 UI 变量
  components.css      亮色与暗色共享的屏幕组件样式
  print.css           亮色与暗色共享的 @media print 打印规则与印刷色板
build.py              生成脚本，同时强制校验两份产物的非调色板部分逐字节一致
```

- 想调整主题并长期维护：编辑 `src/` 下对应文件，运行 `python3 build.py` 生成两份根目录 CSS，再覆盖到 Typora 主题目录并重启。
- 只想检查根目录 CSS 是否和 `src/` 同步（例如手改了根目录文件后）：运行 `python3 build.py --check`，不同步时脚本会以非零状态退出。
- 在 `src/` 的选择器中，`@W` 是 `:is(#write, .ty-document)` 的简写占位符，构建时会自动展开并排版多选择器列表。

## v1.1.0 改动重点

- **A4 PDF 更紧凑**：打印正文字号改为 `10pt`（旧版在默认根字号下实测约 `12.8pt`），行高 `1.6`，段后 `0.52em`，列表项间距 `0.14em`；取消 `#write` 在打印时的固定 `46rem` 栏宽与内边距，消除页边距与正文栏宽叠加造成的窄栏。
- **纸张与打印底色分离**：`@media print` 下纸张为纯白，保留浅色代码块、表头、行内代码和引用的浅底色；暗色主题打印时也会切换到白底印刷色板，避免整页深色铺底。
- **键帽 `kbd` 基线对齐**：改为 `display: inline-block; vertical-align: baseline`，内部文字基线与正文文字基线一致（实测差值 `0px`），键帽总高度小于正文行高，不撑高所在行；打印时收敛为单层细边扁平键帽。
- **标题层级**：h1 配 56px 短灯管强调条，h2 保留 3px 赤陶橙侧条，h3–h6 依次递减；标题内的行内代码自动缩至 `0.88em`。
- **嵌套引用**：一级引用用赤陶橙 3px 边条，二级换用橄榄绿 2px 边条与独立浅底，三级退为中性 1px 细线，避免橙色块层层叠加。同时支持 Typora 1.8+ 的 GitHub Style Alert 五种类型。
- **行内代码**：4px 圆角浅底细边，字色与背景对比度提升（亮色下从旧版 `3.7:1` 提升到约 `5:1`）；修复块级代码内 `<code>` 被行内胶囊样式污染的问题。
- **列表间距与空白**：`li` 间距收到 `0.2em`（打印 `0.14em`），`li > p` 与嵌套列表不再叠加双倍边距；显式将 `li` 设为 `white-space: normal`，防止 Typora `.typora-export li` 的 `pre-wrap` 把标签间换行渲染成空行。无序列表三级依次为实心圆、空心圆、方块。

## v1.1.1 补丁：任务列表复选框对齐

- 修复 `li > :first-child { margin-top: 0 }`（`:is(#write, .ty-document)` 作用域使特异性达到 `(1,1,1)`）覆盖 `.md-task-list-item > input` 边距、导致复选框顶在列表项顶部的问题。
- 复选框改为显式 `width/height: 0.95em`、`margin: 0`，并用 `transform` 按首行行高的一半定位：紧凑列表、含 `<p>` 的松散列表、多行折行、引用内和嵌套任务列表的勾选框中心与首行中心差值均降到约 `0.1px`（修复前屏幕上约偏高 `6px`、打印偏高约 `3px`）。

## v1.2.0 内部结构重构（视觉零变化）

- **单一事实源**：此前两份 CSS 的屏幕规则除 3 行主题色差异外逐字重复，`@media print` 块 178 行 100% 重复，手工维护容易出现亮色改了暗色漏改。现在共享规则只维护一份（`src/components.css` 与 `src/print.css`），少数主题差异（h1 灯管微光、diff 增删底色）通过 CSS 变量参数化。
- **三层变量引用链**：品牌调色板（`--bg-primary`、`--accent-clay` 等）→ 内容语义变量（`--paper-bg`、`--ink-body` 等）→ 组件规则。原先 14 个定义后未被引用的品牌变量现已全部接入引用链，调整品牌色板即可联动下游组件。
- **宿主变量隔离**：Typora 侧栏、窗口按钮等宿主 UI 变量只引用不受打印覆盖的品牌色板变量，避免在 `@media print` 覆盖语义色板时发生间接染色。
- **任务列表定位参数化**：列表行高收敛为 `--lh-li` 变量（屏幕 `1.68`、打印 `1.56`），复选框纵向偏移统一由 `calc(var(--lh-li) * 0.5em - 0.475em)` 推导，不再为屏幕和打印分别手写魔数。
- **冗余清理与选择器精简**：删除 3 条被完全覆盖或重复的冗余规则，清理打印块内重复声明；同特异性分组选择器改用 `:is()` 合并；多选择器列表统一每行一条排版。
- **打印分页补齐**：无 `id="write"` 的 `.ty-document` 渲染容器下，连续相邻标题之间补齐 `break-before: avoid` 分页保护（此前只对 `#write` 生效）。

## 推荐 PDF 导出设置

官方限制与选项说明见 Typora 官方文档 [Export](https://support.typora.io/Export/)：

1. **Windows / Linux 用户请使用亮色主题导出 PDF**：官方明确说明这两个平台的 Typora PDF 导出只支持亮色主题。本主题的暗色版虽然写了白底打印规则，但在 Windows / Linux 的 PDF 导出器中无法直接选用暗色主题。
2. 打开 **文件 → 导出 → PDF**，或在 **偏好设置 → 导出 → PDF** 中设置：
   - **纸张大小**：`A4`。
   - **页边距**：四边 `18mm` 起步较紧凑；如果需要开启页眉 / 页脚，上下边距建议 `20mm` 以上，给页眉页脚留出空间。
   - **Page Break Between Top Headings（顶级标题间分页）**：普通流程文档建议关闭；多章节手册希望每个一级标题另起一页时再开启。
   - **导出主题**：选择 `Nixie Swarm Light`（即使当前编辑界面使用暗色主题，也可在 PDF 导出项里单独指定亮色主题导出）。
3. 主题刻意**不写死 `@page` 的 `size` 与 `margin`**，纸张大小和页边距仍由你在导出面板里控制，避免与页眉页脚或自定义纸张冲突（官方 `base.css` 同样注释掉了固定 `@page` 边距）。
4. 如果觉得 10pt 还想再大一点，推荐在 `nixie-swarm-light.user.css` 中只改打印根字号：

```css
@media print {
  html { font-size: 10.5pt; } /* 默认 10pt，可改为 10.5pt 或 11pt */
}
```

## 自定义微调（不改动主主题文件）

Typora 加载顺序为：内置基础样式 → 当前主题 CSS → `base.user.css` → `{主题名}.user.css`（见官方 [Add Custom CSS](https://support.typora.io/Add-Custom-CSS/)）。因此可以在主题文件夹新建：

- `nixie-swarm.user.css`：只覆盖暗色主题；
- `nixie-swarm-light.user.css`：只覆盖亮色主题。

常用片段：

```css
/* 调整屏幕正文的行高与段距 */
#write {
  line-height: 1.8; /* 主题默认 1.72 */
  --lh-li: 1.8; /* 列表行高（默认 1.68），任务列表勾选框会自动跟随行高居中 */
}
#write p {
  margin-bottom: 0.9em; /* 主题默认 0.8em */
}

/* 打印时段距微调 */
@media print {
  #write p { margin-bottom: 0.6em; }
}
```

### Alert 提示块与中文标签

主题支持 GitHub Style Alert（`> [!NOTE]` 等五种）。需要在 **偏好设置 → Markdown** 中勾选 **GitHub Style Alert** 才会渲染为 Alert，未开启时会按普通引用块显示（官方说明见 [Typora 1.8](https://support.typora.io/What's-New-1.8/)）。

默认标题文字沿用 Typora 的英文标签（Note / Tip / Important / Warning / Caution），如需改成中文，可把官方提供的方式放进对应的 `.user.css`：

```css
.md-alert-text-note .md-alert-text-container:after { content: "说明"; }
.md-alert-text-tip .md-alert-text-container:after { content: "提示"; }
.md-alert-text-important .md-alert-text-container:after { content: "重要"; }
.md-alert-text-warning .md-alert-text-container:after { content: "警告"; }
.md-alert-text-caution .md-alert-text-container:after { content: "注意"; }
```

## 主题特性

- **双套语法高亮**：覆盖编辑器与源代码模式的 CodeMirror（`.cm-*`）及导出 HTML / PDF 的 highlight.js（`.hljs-*`）。
- **代码块自动换行**：延续 v1.0.1 的长行自动换行策略，编辑器和导出版本均不出现横向滚动条。
- **系统字体栈**：无远程字体请求，`--monospace` 与 `--md-char-color` 等 Typora 内置变量同步设置。
- **细节组件**：细线圆角表格、橄榄绿等宽表头、低干扰链接滑入下划线、目录面板、脚注、行内数学公式与上下标行高修正。
- **减少动效兜底**：`prefers-reduced-motion: reduce` 下关闭链接与目录的过渡动画。
- **窗口联动**：侧栏、文件树选中态、搜索高亮、主按钮等 Typora UI 变量同步主题色；主按钮文字对比度 ≥ 4.5:1。
- **选择器作用域**：正文组件统一收在 `:is(#write, .ty-document)` 下（兼容 Typora 1.x 的 `#write` 与新版渲染容器的 `.ty-document`），避免污染弹窗、菜单等 UI 元素。

## 配色

品牌色保持与博客一致；为文字单独设置的 `--accent-clay-ink` / `--accent-olive-ink` 是为了满足普通文字 4.5:1 的 WCAG AA 对比度要求（色条与边框仍用原色）。

### 暗色

| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-primary` | `#0D1117` | 主背景 |
| `--bg-secondary` | `#161B22` | 面板与辅助背景 |
| `--code-block-bg` | `#0B0F14` | 代码块终端底 |
| `--accent-clay` | `#D97757` | 主强调（色条、边框） |
| `--accent-clay-ink` | `#D97757` | 链接、行内代码文字（深底对比度 5:1 以上） |
| `--accent-olive` / `--olive-ink` | `#788C5D` / `#8FA86F` | 引用层级 / 表头与标记文字 |
| `--accent-rust` | `#B04A3F` | 铁锈辅色 |
| `--nixie-core` / `--nixie-glow` | `#FFD4B8` / `#FF6B35` | 灯管暖芯 / 辉光 |
| `--text-primary` / `--text-body` | `#E6EDF3` / `#C6CCD4` | 标题 / 正文 |

### 亮色

| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-primary` | `#FAF6F2` | 屏幕暖纸白背景（打印为纯白 `#FFFFFF`） |
| `--bg-secondary` | `#F3EDE7` | 面板与辅助背景 |
| `--code-block-bg` | `#F7F2EC` | 代码块暖底 |
| `--accent-clay` | `#B85C3E` | 主强调（色条、边框） |
| `--accent-clay-ink` | `#A4462B` | 链接、行内代码文字（对比度约 5:1） |
| `--accent-olive` / `--olive-ink` | `#5E7147` / `#4E613B` | 引用层级 / 表头文字（对比度约 5.6:1） |
| `--accent-rust` | `#A04038` | 铁锈辅色 |
| `--nixie-core` / `--nixie-glow` | `#8C3B20` / `#D97757` | 深陶橙焦点 / 灯管点缀 |
| `--text-primary` / `--text-body` | `#26221E` / `#403A33` | 标题 / 正文 |

## 验证说明

v1.1.0 在 Linux 沙箱的 Chromium 中叠加 Typora 官方主题工具包的 `base.css`、`base-control.css`、`codemirror.css` 与模拟导出 DOM 进行测试，包含：

- `kbd` 文字基线与相邻正文基线像素差测量（暗色、亮色、打印均为 `0px`）；
- `@media print` 下的计算样式检查与 A4（`595.92 × 842.88 pt`）PDF 导出；
- 导出 PDF 的字号（pt）提取、纸张背景像素采样与逐页人工查看；
- 官方主题工具包内含 CodeMirror 行号结构的页面防横向溢出检查。

v1.2.0 结构重构额外做了零回归对比：在宽屏（1280px）、窄屏响应式（640px）与打印三种模式下，对 9 个场景共 3861 个元素节点的全量标准计算样式与几何坐标做前后 diff（差异为 0），并将亮色/暗色下的装机 SOP 与主题展示稿共 4 份 PDF 按 150 DPI 逐像素比对（4 份页数不变、像素差异均为 0）。测试覆盖了容器为 `#write` 与无 ID 的 `.ty-document` 两种结构。

沙箱中没有运行 Typora 桌面客户端本体。首次在本机升级后，建议用 Typora 的 `主题样式展示.md` 与「视图 → 切换开发者工具」（`F12`）做一次客户端内复核。

## License

[MIT](LICENSE)
