#!/usr/bin/env python3
"""final/ 의 problems.md 또는 solutions.md → PDF 하나.

사용: uv run --with markdown-it-py python final/tools/build_pdf.py SRC.md OUT.pdf
markdown-it → Chrome headless(맑은 고딕). 장(h1)마다 새 쪽, 문제(h2) 하나는 쪽 사이에서 잘리지 않는다.
HTML은 Windows 임시 폴더에 쓰고 지운다(Chrome이 WSL 경로를 못 읽는다).
"""
import re, sys, subprocess, pathlib
from markdown_it import MarkdownIt

CHROME = "/mnt/c/Program Files/Google/Chrome/Application/chrome.exe"
TMP = pathlib.Path("/mnt/c/Users/sihun/AppData/Local/Temp")
CSS = """
@page { size: A4; margin: 16mm 16mm; }
body { font-family: "Malgun Gothic","맑은 고딕",sans-serif; font-size: 10.5pt; line-height: 1.5; color:#111; }
h1 { font-size: 17pt; border-bottom: 2px solid #333; padding-bottom: 4px; margin: 0 0 10px; page-break-before: always; }
h1:first-of-type { page-break-before: auto; font-size: 20pt; }
h2 { font-size: 12.5pt; color:#1a3d6d; margin: 0 0 6px; }
section.q { break-inside: avoid; page-break-inside: avoid; border-top: 1px dashed #aaa; padding: 12px 0 6px; }
p { margin: 5px 0; }
code { font-family: Consolas,"D2Coding",monospace; font-size: 9.5pt; background:#f3f3f3; padding:0 3px; border-radius:2px; }
pre { background:#f6f8fa; border:1px solid #ddd; border-radius:4px; padding:7px 10px; line-height:1.4; white-space:pre-wrap; margin:6px 0; }
pre code { background:none; padding:0; font-size:9pt; }
table { border-collapse: collapse; font-size: 9.5pt; margin: 6px 0; } th,td { border:1px solid #bbb; padding:2px 8px; }
blockquote { border-left: 4px solid #c9a227; background:#fffbe6; margin:6px 0; padding:2px 12px; }
"""

def main(src, out):
    md = pathlib.Path(src).read_text(encoding="utf-8")
    # PDF에서는 저장소 상대 링크가 동작하지 않으므로 글자만 남긴다
    md = md.replace(" 해답: [solutions.md](solutions.md)", "")
    md = re.sub(r"^문제: \[problems\.md\]\(problems\.md\)\n", "", md, flags=re.M)
    md = re.sub(r"^(복습: )\[([^\]]*)\]\([^)]*\)", r"\1\2", md, flags=re.M)
    html = MarkdownIt("commonmark").enable("table").render(md).replace("<hr />", "")
    parts = re.split(r"(?=<h[12]>)", html)
    body = "".join(f'<section class="q">{p}</section>' if p.startswith("<h2>") else p for p in parts)
    h = TMP / "final_build_pdf.html"
    h.write_text(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>', encoding="utf-8")
    w = lambda p: subprocess.check_output(["wslpath", "-w", str(p)]).decode().strip()
    try:
        subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={w(out)}", w(h)], check=True, capture_output=True)
    finally:
        h.unlink(missing_ok=True)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
