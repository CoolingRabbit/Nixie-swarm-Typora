#!/usr/bin/env python3
"""构建 Nixie Swarm Typora 三款主题 CSS。

用法：
    python3 build.py                 # 从 src/ 生成根目录三款 CSS
    python3 build.py --check         # 只校验根目录 CSS 与 src/ 一致，不写入（用于防手改漂移）
    python3 build.py --out-dir DIR   # 输出到指定目录（便于测试）

设计约束：
    - 产物是完整独立的纯 CSS，不使用 @import 外链，保证 Typora 导出 HTML 内嵌样式时完整。
    - 亮色与暗色共享 components.css 与 print.css，主题差异只通过 :root 变量表达；
      构建时强制断言两份产物除首个 :root 块以外逐字节相同。
"""

import argparse
import re
import sys
import textwrap
from pathlib import Path

SCOPE = ":is(#write, .ty-document)"
GENERATED_NOTE = " * 本文件由 build.py 从 src/ 生成，直接手改会被覆盖（调样式建议改 src/ 后运行 python3 build.py）"


def split_top_level(text, sep=","):
    """按顶层分隔符切分，忽略括号与引号内部的分隔符。"""
    parts, buf, depth, quote = [], [], 0, None
    i = 0
    while i < len(text):
        ch = text[i]
        if quote:
            buf.append(ch)
            if ch == "\\" and i + 1 < len(text):
                buf.append(text[i + 1])
                i += 2
                continue
            if ch == quote:
                quote = None
        elif ch in ('"', "'"):
            quote = ch
            buf.append(ch)
        elif ch == "(":
            depth += 1
            buf.append(ch)
        elif ch == ")":
            depth -= 1
            buf.append(ch)
        elif ch == sep and depth == 0:
            parts.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        i += 1
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def format_block_body(body):
    """保留规则体原有结构，清理行尾空格与多余空行。"""
    lines = [ln.rstrip() for ln in body.strip("\n").splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if len(lines) <= 1:
        return "{ " + (lines[0].strip() if lines else "") + " }"
    body_dedented = textwrap.dedent("\n".join(lines)).strip("\n")
    indented = "\n".join(("  " + ln if ln.strip() else "") for ln in body_dedented.splitlines())
    return "{\n" + indented + "\n}"


def render_css_fragment(text):
    """展开 @W 作用域占位符，把多选择器列表排版为每行一条（@media 块递归处理）。"""
    text = text.replace("@W", SCOPE)
    out, i, n = [], 0, len(text)
    while i < n:
        if text.startswith("/*", i):
            end = text.index("*/", i) + 2
            out.append(text[i:end])
            i = end
            continue
        if text[i].isspace():
            i += 1
            continue
        brace = text.index("{", i)
        head_raw = text[i:brace]
        # 规则头里可能混有前置注释，原样抽出保留
        notes = re.findall(r"/\*.*?\*/", head_raw, flags=re.S)
        head_clean = re.sub(r"/\*.*?\*/", " ", head_raw, flags=re.S).strip()
        for note in notes:
            out.append(note)
        head_clean = " ".join(head_clean.split())
        selectors = split_top_level(head_clean, ",")
        formatted_head = ",\n".join(selectors) if len(selectors) > 1 else selectors[0]

        # 找到匹配的右大括号（考虑嵌套块）
        depth, j, quote = 1, brace + 1, None
        while j < n and depth > 0:
            if text.startswith("/*", j):
                j = text.index("*/", j) + 2
                continue
            ch = text[j]
            if quote:
                if ch == "\\":
                    j += 2
                    continue
                if ch == quote:
                    quote = None
            elif ch in ('"', "'"):
                quote = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
            j += 1
        inner = text[brace + 1:j - 1]
        if formatted_head.startswith("@media") or formatted_head.startswith("@supports"):
            rendered_inner = render_css_fragment(inner).strip("\n")
            out.append(formatted_head + " {\n" + indent_lines(rendered_inner, "  ") + "\n}")
        else:
            out.append(formatted_head + " " + format_block_body(inner))
        i = j
    return "\n\n".join(out) + "\n"


def indent_lines(text, prefix):
    return "\n".join((prefix + ln if ln.strip() else "") for ln in text.splitlines())


def strip_first_root_block(css_text):
    start = css_text.index(":root {")
    brace = css_text.index("{", start)
    depth, i = 1, brace + 1
    while i < len(css_text) and depth > 0:
        if css_text[i] == "{":
            depth += 1
        elif css_text[i] == "}":
            depth -= 1
        i += 1
    return css_text[i:]


def build_one(palette_text, body_text):
    palette_text = palette_text.replace(" * License: MIT\n", " * License: MIT\n" + GENERATED_NOTE + "\n", 1)
    return palette_text.rstrip() + "\n\n" + body_text.strip() + "\n"


def read_rendered(src_dir, name):
    return render_css_fragment((src_dir / name).read_text(encoding="utf-8")).strip()


def build_all(src_dir):
    components = read_rendered(src_dir, "components.css")
    print_block = read_rendered(src_dir, "print.css")
    shared_body = components + "\n\n" + print_block

    outputs = {}
    for kind, filename in [("light", "nixie-swarm-light.css"), ("dark", "nixie-swarm.css")]:
        palette = (src_dir / f"palette-{kind}.css").read_text(encoding="utf-8")
        css = build_one(palette, shared_body)
        if "@W" in css:
            raise RuntimeError(f"{filename} 中残留未展开的 @W 占位符")
        outputs[filename] = css

    # 结构自检：亮暗两份产物去掉各自 :root 变量块后必须逐字节一致
    if strip_first_root_block(outputs["nixie-swarm-light.css"]) != strip_first_root_block(outputs["nixie-swarm.css"]):
        raise RuntimeError("亮色与暗色共享规则发生分叉：非 :root 部分不一致，请检查调色板变量映射")

    # 黑白打印版：共享骨架 + 黑白材质覆写 + 共享打印几何 + 黑白打印色板补充
    mono_components = read_rendered(src_dir, "components-print.css")
    mono_print = read_rendered(src_dir, "print-print.css")
    mono_body = "\n\n".join([components, mono_components, print_block, mono_print])
    mono_palette = (src_dir / "palette-print.css").read_text(encoding="utf-8")
    mono_css = build_one(mono_palette, mono_body)
    if "@W" in mono_css or components not in mono_css:
        raise RuntimeError("黑白打印版生成校验失败：共享骨架缺失或存在未展开的 @W")
    outputs["nixie-swarm-print.css"] = mono_css
    return outputs


def main():
    parser = argparse.ArgumentParser(description="生成 Nixie Swarm Typora 三款主题 CSS")
    parser.add_argument("--check", action="store_true", help="只检查已生成文件是否与 src/ 一致，不写入")
    parser.add_argument("--out-dir", type=Path, default=None, help="输出目录，默认仓库根目录")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent
    out_dir = args.out_dir or repo_root
    outputs = build_all(repo_root / "src")

    failed = False
    for filename, content in outputs.items():
        target = out_dir / filename
        if args.check:
            existing = target.read_text(encoding="utf-8") if target.exists() else None
            if existing != content:
                print(f"[不一致] {target} 与 src/ 生成结果不同，请运行 python3 build.py")
                failed = True
            else:
                print(f"[一致] {filename}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")
            print(f"已生成 {target}（{len(content.encode('utf-8'))} 字节，{len(content.splitlines())} 行）")

    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
