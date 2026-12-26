# images/demo1.gif ——「Install Packages」里的那张图：`wave install ffmpeg`
#
# 录制：`scripts/demo/record.sh package|install`（vhs 录 mp4 → chrome.py 叠外壳 → ffmpeg 转 GIF）
# 单独用 vhs 只出没有外壳的 mp4。原命令：在 Pages/ 目录下 `vhs scripts/demo/package.tape`
# 依赖：vhs + ttyd（brew install vhs ttyd）
#
# 画面里的输出由 scripts/demo/package.py + install.py 回放（文案/配色/进度条格式取自
# Summerwave 0.4.3 的真实输出），所以不联网、不改本机安装，每次录出来都一样。
# 回放程序见 package.py / install.py。
Output "/tmp/sw-demo1.mp4"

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
Set TypingSpeed 45ms

# 提示符设成文档里的样子，不留录制机器的用户名和主机名；
# PATH 前面放 scripts/demo/shim，让 `wave` 走到回放程序
Hide
Type 'export PATH="$PWD/scripts/demo/shim:$PATH"; cd ~; unsetopt PROMPT_SP; export PROMPT="you@macbook %~ %% "'
Enter
Type "clear"
Enter
Sleep 300ms
Show

Sleep 600ms
Type "wave install ffmpeg"
Enter
Sleep 16s
