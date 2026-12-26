#!/usr/bin/env python3
"""录制「安装 Summerwave 本体」演示图用的回放程序：`install.sh`。

打印的是 Summerwave 0.4.3 安装器的真实输出（文案、配色、提问位置都取自
Summerwave 仓库的 lib/install.sh，并对着一次真机运行逐行核对过），
只是不联网、不改本机安装 —— 所以每次录出来的画面都一样。

配合 ../shim/curl 使用，tape 里敲的仍是文档里那条 curl 安装命令
（见 ../install.tape）。安装软件包的那一份在 package.py。
"""

import sys
import time

RESET = "\x1b[0m"
YELLOW = "\x1b[33m"
SKY_BLUE = "\x1b[38;5;74m"

VERSION = "0.4.3@2026-12-26T0914Z"
PREFIX = "/opt/macwave"


def out(text=""):
    sys.stdout.write(text + "\n")
    sys.stdout.flush()


def pause(seconds):
    time.sleep(seconds)


def read_answer():
    """和安装器一样从 /dev/tty 读一行，没有终端时按回车（默认同意）处理。"""
    try:
        with open("/dev/tty", "r") as tty:
            return tty.readline().strip().lower()
    except OSError:
        return ""


def curl_bar(total_mb, seconds=2.6):
    """自带 Python 那一步用的是 `curl --progress-bar`：井号进度条。"""
    width = 68
    frames = max(2, int(seconds * 5))
    for i in range(frames + 1):
        frac = i / frames
        filled = int(round(frac * width))
        sys.stdout.write(f"{'#' * filled}{' ' * (width - filled)} {frac * 100:5.1f}%")
        sys.stdout.flush()
        time.sleep(seconds / frames)
        if i < frames:
            sys.stdout.write("\r")
    sys.stdout.write("\r\n")
    sys.stdout.flush()


def banner():
    out()
    for row in (
        "██╗    ██╗ █████╗ ██╗   ██╗███████╗",
        "██║    ██║██╔══██╗██║   ██║██╔════╝",
        "██║ █╗ ██║███████║██║   ██║█████╗  ",
        "██║███╗██║██╔══██║╚██╗ ██╔╝██╔══╝  ",
        "╚███╔███╔╝██║  ██║ ╚████╔╝ ███████╗",
        " ╚══╝╚══╝ ╚═╝  ╚═╝  ╚═══╝  ╚══════╝",
    ):
        out(f"{SKY_BLUE}{row}{RESET}")
    out()


def poem():
    rule = "~" * 80
    out(f"{SKY_BLUE}{rule}{RESET}")
    out()
    out(f"{SKY_BLUE}{'The tide rises, the tide falls...':^80}{RESET}")
    out()
    out(f"{SKY_BLUE}{rule}{RESET}")


def main():
    out()
    out(f"🌊 Install to {PREFIX} · agreement https://summerwave.org")
    out()
    out("🌊 Continue? [Y/n]")
    if read_answer() in ("n", "no"):
        out("🌊 You did not accept the agreement — nothing was changed.")
        return 1
    out()
    banner()
    out(f"🌊 Welcome to Summerwave {VERSION}!")
    out()
    out("🌊 Detected architecture: arm64")
    out(f"🌊 Fetching the {VERSION} tree")
    pause(1.6)
    out("🌊 117 file(s) downloaded, 0 already up to date (of 117).")
    out(f"🌊 Version saved to {PREFIX}/var/config.sh")
    out("🌊 Downloading the bundled Python 3.14.9 (about 26 MB)...")
    curl_bar(26.0)
    out("🌊 Using the bundled Python: python/3.14.9/bin/python3")
    out("🌊 Creating the private Python environment...")
    pause(0.8)
    out("🌊 Private Python environment ready: venv")
    out("🌊 Installing Python dependencies into the private environment (this can take a minute)...")
    pause(2.4)
    out("🌊 Launcher written: lib/wave (bin/wave → ../lib/wave)")
    out()
    out(f"🌊 Installed Summerwave {VERSION} to {PREFIX}")
    poem()
    out()
    out("🌊 Run this once to add wave to your PATH:")
    out()
    out(f"{YELLOW}    echo 'eval \"$({PREFIX}/lib/wave shellenv)\"' >> ~/.zprofile{RESET}")
    out()
    out("🌊 Then run this (or just open a new terminal window):")
    out()
    out(f"{YELLOW}    source ~/.zprofile{RESET}")
    out()
    return 0


if __name__ == "__main__":
    sys.exit(main())
