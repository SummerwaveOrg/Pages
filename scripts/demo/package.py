#!/usr/bin/env python3
"""录制「安装软件包」演示图用的回放程序：`wave install ffmpeg`。

打印的是 Summerwave 0.4.3 的真实输出（文案、配色、进度条格式都取自
Summerwave 仓库的 pkg/pkginstaller.py，并对着一次真机运行逐行核对过），
只是不联网、不改本机安装 —— 所以每次录出来的画面都一样。

配合 ../shim/wave 使用，tape 里敲的仍是 `wave install ffmpeg`
（见 ../package.tape）。安装本体的那一份在 install.py。
"""

import shutil
import sys
import time

RESET = "\x1b[0m"
GREEN = "\x1b[32m"
MAGENTA = "\x1b[35m"
CYAN = "\x1b[36m"
GREY = "\x1b[90m"
BRIGHT_RED = "\x1b[91m"

FPS = 4  # 进度条刷新频率（与真实下载大致相当）


def out(text=""):
    sys.stdout.write(text + "\n")
    sys.stdout.flush()


def pause(seconds):
    time.sleep(seconds)


def download_bar(name, total_mb, seconds=7.0):
    """`wave` 的进度条：亮色已下载、灰底、百分比、已下/总量、剩余时间。

    格式取自一次真实下载抓到的字节（\\r 原地重画，结束后恢复光标）。
    条宽跟着终端宽度走，免得换行把进度条撕成两行。
    """
    cols = shutil.get_terminal_size((80, 24)).columns
    overhead = 2 + 1 + len(name) + 1 + 1 + 4 + 1 + len(f"{total_mb:.1f}/{total_mb:.1f} MB") + 3 + 7
    width = max(20, min(45, cols - overhead))

    frames = max(2, int(seconds * FPS))
    sys.stdout.write("\x1b[?25l")
    for i in range(frames + 1):
        frac = i / frames
        sub = frac * width
        filled = int(sub)
        pct = int(frac * 100)
        done = total_mb * frac
        if frac <= 0:
            bar = GREY + "━" * width + RESET
            eta = "-:--:--"
        elif filled >= width:
            # 真实的最后一帧整条都是灰的，照抄
            bar = GREY + "━" * width + RESET
            eta = "0:00:00"
        else:
            # 填充按整格走，格子的头部用半格符号收尾：过半是亮色 ╸，否则灰色 ╺
            tip = BRIGHT_RED + "╸" + RESET if sub - filled >= 0.5 else GREY + "╺" + RESET
            bar = (BRIGHT_RED + "━" * filled + RESET + tip
                   + GREY + "━" * (width - filled - 1) + RESET)
            left = int(round((1 - frac) * seconds))
            eta = f"0:00:{left:02d}"
        sys.stdout.write(
            f"\x1b[2K🌊 {name} {bar} {MAGENTA}{pct:>3}%{RESET} "
            f"{GREEN}{done:.1f}/{total_mb:.1f} MB{RESET} • {CYAN}{eta}{RESET}"
        )
        sys.stdout.flush()
        if i < frames:
            sys.stdout.write("\r")
            time.sleep(seconds / frames)
    sys.stdout.write("\r\n\x1b[?25h")
    sys.stdout.flush()


def main():
    out("🌊 Fetching version info...")
    pause(0.7)
    out("🌊 Version info fetched successfully.")
    pause(0.5)
    download_bar("ffmpeg", 28.1)
    for line, color, wait in (
        ("🌊 Verifying SHA256...", None, 0.9),
        ("🌊 SHA256 verification passed!", GREEN, 0.4),
        ("🌊 Extracting package...", None, 0.7),
        ("🌊 Extraction successful!", None, 0.4),
        ("🌊 Running security checks...", None, 0.8),
        ("🌊 Successfully installed ffmpeg@9.0.2", GREEN, 0.5),
        ("🌊 Binary installed to: /opt/macwave/Shore/ffmpeg/9.0.2/ffmpeg", None, 0.25),
        ("🌊 Link created at: /opt/macwave/bin/ffmpeg", None, 0.25),
        ("🌊 Linked ffmpeg -> ffmpeg@9.0.2", None, 0),
    ):
        out(f"{color}{line}{RESET}" if color else line)
        pause(wait)
    return 0


if __name__ == "__main__":
    sys.exit(main())
