#!/usr/bin/env python3
"""生成演示图用的 macOS 窗口外壳（标题栏 + 红黄绿三个点 + 分隔线 + 圆角）。

VHS 自己画的 window bar 只剩三个小圆点，没有标题栏底色也没有分隔线
（0.8 / 0.12 / 2.0 三个版本都一样），所以外壳自己做：输出一张和成片等大
（1560x1072，2 倍像素）的透明 PNG，窗口内部透明，录好的终端画面从下面透出来。

尺寸取自旧版演示图量出来的像素（780 宽时圆点直径 12、圆心 y=16.5、间距 19，
标题栏高 35、分隔线在 y≈33），这里整体乘 2。

依赖：Pillow（`python3 -m pip install pillow`）。一般不用单独跑 —— 见 record.sh。
"""

import sys

from PIL import Image, ImageChops, ImageDraw

W, H = 1560, 1072
RADIUS = 20
BAR_H = 70
SEP_H = 2
DOT_R = 12
DOT_Y = 33
DOT_X = (35, 73, 111)
DOT_COLORS = ((255, 95, 87), (254, 188, 46), (40, 200, 64))
BAR_FILL = (238, 238, 240)
SEP_FILL = (226, 226, 230)
PAGE_BG = (255, 255, 255)


def build(path):
    # 窗口外（圆角以外）填白，窗口内除了标题栏都保持透明，让录好的画面透出来
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, H - 1], radius=RADIUS, fill=255)

    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    outside = ImageChops.invert(mask)
    img.paste(Image.new("RGBA", (W, H), PAGE_BG + (255,)), (0, 0), outside)

    body = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    bdraw = ImageDraw.Draw(body)
    bdraw.rectangle([0, 0, W, BAR_H], fill=BAR_FILL + (255,))
    bdraw.rectangle([0, BAR_H, W, BAR_H + SEP_H], fill=SEP_FILL + (255,))
    for x, color in zip(DOT_X, DOT_COLORS):
        bdraw.ellipse([x - DOT_R, DOT_Y - DOT_R, x + DOT_R, DOT_Y + DOT_R], fill=color + (255,))

    img.paste(body, (0, 0), ImageChops.multiply(body.split()[3], mask))
    img.save(path)
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/sw-chrome.png"
    print(build(out))
