# images/demo2.gif ——「Install Summerwave」里的那张图：跑安装器
#
# 录制：`scripts/demo/record.sh package|install`（vhs 录 mp4 → chrome.py 叠外壳 → ffmpeg 转 GIF）
# 单独用 vhs 只出没有外壳的 mp4。原命令：在 Pages/ 目录下 `vhs scripts/demo/install.tape`
# 依赖：vhs + ttyd（brew install vhs ttyd）
#
# 敲的是文档里的那条 curl 命令；scripts/demo/shim/curl 把它换成回放程序，
# 于是不联网也能录到一样的画面（见 scripts/demo/package.py + install.py）。
Output "/tmp/sw-demo2.mp4"

# 白底 + 标准 ANSI 配色：wave 用的就是 31/32/33/35/36/90/91 这些基本色，
# 换成别的主题会把颜色重映射一遍，和真实终端里看到的对不上
Set Theme "Terminal Basic"
Set Shell "zsh"
Set FontFamily "SF Mono"
Set FontSize 29
Set Width 1560
Set Height 1072
Set Padding 36
Set Framerate 20
Set PlaybackSpeed 1.5
Set TypingSpeed 25ms

Hide
Type 'export PATH="$PWD/scripts/demo/shim:$PATH"; cd ~; unsetopt PROMPT_SP; export PROMPT="you@macbook %~ %% "'
Enter
Type "clear"
Enter
Sleep 300ms
Show

Sleep 600ms
Type "curl -fsSL https://github.com/SummerwaveOrg/Summerwave/releases/latest/download/install.sh -o install.sh && /bin/bash install.sh"
Enter
Wait+Screen@30s /Continue\? \[Y\/n\]/
Sleep 500ms
Type "Y"
Enter
Sleep 22s
