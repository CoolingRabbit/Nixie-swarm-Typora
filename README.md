# Nixie Swarm · Typora Theme

复刻自 [Nixie Swarm](https://github.com/CoolingRabbit/Nixie-Swarm-Theme)（Typecho 博客主题）的 Typora 主题，包含暗色与亮色两个主题文件。

设计语言：GitHub 深灰蓝底 + 赤陶橙主强调 + 橄榄绿/铁锈辅色，搭配 Nixie 辉光管的暖橙点缀；亮色版为同色系暖纸白镜像。

## 预览

### Nixie Swarm（暗色）

![dark-1](assets/screenshots/dark-1.png)
![dark-2](assets/screenshots/dark-2.png)

### Nixie Swarm Light（亮色）

![light-1](assets/screenshots/light-1.png)
![light-2](assets/screenshots/light-2.png)

## 安装

1. 下载本仓库的两个 CSS 文件：`nixie-swarm.css`（暗色）与 `nixie-swarm-light.css`（亮色）
2. 打开 Typora → 偏好设置 → 外观 → 打开主题文件夹
3. 将两个 CSS 文件放入主题文件夹
4. 重启 Typora，在「主题」菜单中选择 `Nixie Swarm` 或 `Nixie Swarm Light`

## 主题特性

- **双主题**：暗色沿用博客原始变量（`#0D1117` 底 / `#D97757` 赤陶橙 / `#788C5D` 橄榄绿）；亮色为同色系暖纸白镜像（`#FAF6F2` 底，强调色加深保证对比度）
- **代码块**：暗色为终端风格深色底，亮色为浅色底；同时覆盖 CodeMirror（编辑器内实时高亮，`.cm-*`）与 highlight.js（导出 HTML，`.hljs-*`）两套高亮类
- **排版细节**：h2 暖橙侧边条、h3/h4 hover 显示 `#` 锚点、引用块橙边条、橄榄绿 mono 大写表头、键帽风格 `kbd`（渐变 + 3px 底边模拟键程）、链接辉光下划线、17px / 1.85 正文 / 46rem 栏宽、橙色选区
- **窗口联动**：Typora 侧栏、文件树等界面变量同步主题色

## 配色

### 暗色

| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-primary` | `#0D1117` | 主背景 |
| `--bg-secondary` | `#161B22` | 面板与辅助背景 |
| `--bg-code` | `#1E2530` | 行内代码 / 表头 |
| `--accent-clay` | `#D97757` | 主强调（赤陶橙） |
| `--accent-olive` | `#788C5D` | 提示符 / 行号 |
| `--accent-rust` | `#B04A3F` | 错误 |
| `--nixie-core` | `#FFD4B8` | Nixie 管芯 / 链接 hover |
| `--text-primary` / `--text-body` | `#E6EDF3` / `#C6CCD4` | 标题 / 正文 |

### 亮色

| 变量 | 色值 | 用途 |
|------|------|------|
| `--bg-primary` | `#FAF6F2` | 暖纸白主背景 |
| `--bg-secondary` | `#F3EDE7` | 面板与辅助背景 |
| `--bg-code` | `#EFE7DF` | 行内代码 / 表头 |
| `--accent-clay` | `#B85C3E` | 主强调（赤陶橙 · 加深） |
| `--accent-olive` | `#5E7147` | 提示符 / 行号 |
| `--accent-rust` | `#A04038` | 错误 |
| `--text-primary` / `--text-body` | `#26221E` / `#403A33` | 标题 / 正文 |

## License

[MIT](LICENSE)
