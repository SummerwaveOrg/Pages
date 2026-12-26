#!/bin/sh
# 录一张演示图：vhs 出 mp4（不带外壳）→ 叠上 macOS 窗口外壳 → 转 GIF。
#
#   scripts/demo/record.sh package    # images/demo1.gif（wave install ffmpeg）
#   scripts/demo/record.sh install    # images/demo2.gif（安装器）
#
# 需要 vhs（brew install vhs ttyd）、ffmpeg、Pillow（python3 -m pip install pillow）。
# 输出固定 1560x1072（2 倍像素，页面按 780x536 显示）；外壳见 chrome.py。
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../.." && pwd)

case "${1:-}" in
    package) tape=package.tape; mp4=/tmp/sw-demo1.mp4; out="$root/images/demo1.gif" ;;
    install) tape=install.tape; mp4=/tmp/sw-demo2.mp4; out="$root/images/demo2.gif" ;;
    *) echo "usage: $0 package|install" >&2; exit 2 ;;
esac

vhs "$here/$tape"
python3 "$here/chrome.py" /tmp/sw-chrome.png

ffmpeg -y -loglevel error -i "$mp4" -i /tmp/sw-chrome.png -filter_complex "\
[0:v]crop=1560:1022:0:0,pad=1560:1072:0:50:white[body];\
[body][1:v]overlay=0:0,fps=15,split[a][b];\
[b]palettegen=stats_mode=diff[p];\
[a][p]paletteuse=dither=none[out]" -map "[out]" "$out"
echo "$out"
