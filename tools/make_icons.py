#!/usr/bin/env python3
"""表示用ページのアイコン（カレンダーの絵）を作る。使い方: make_icons.py <出力フォルダ>"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw

out = Path(sys.argv[1])
# Claude版は公開版（黒地）と見分けられるよう、Claude のテラコッタ色の地に白い紙のカレンダーにする
BG, LINE, PAPER, TEXT = "#d97757", "#ffffff", "#ffffff", "#8a8f98"
colors = ["#9775fa", "#339af0", "#f06595", "#f2b705", "#40c057"]
for size in (192, 512):
    s = size / 512
    im = Image.new("RGB", (size, size), BG)
    d = ImageDraw.Draw(im)
    # 安全域（maskable）に収まるよう中央寄せ
    d.rounded_rectangle([116 * s, 132 * s, 396 * s, 392 * s], radius=28 * s, fill=PAPER, outline=LINE, width=max(2, int(18 * s)))
    d.line([134 * s, 196 * s, 378 * s, 196 * s], fill=BG, width=max(2, int(18 * s)))
    for x in (186, 326):
        d.line([x * s, 104 * s, x * s, 160 * s], fill=LINE, width=max(2, int(18 * s)))
    for i, c in enumerate(colors):
        y = 230 + i * 30
        d.rounded_rectangle([156 * s, y * s, 176 * s, (y + 18) * s], radius=4 * s, fill=c)
        d.rounded_rectangle([190 * s, (y + 5) * s, (300 + (i % 2) * 50) * s, (y + 13) * s], radius=4 * s, fill=TEXT)
    im.save(out / f"icon-{size}.png", optimize=True)
print("ok")
