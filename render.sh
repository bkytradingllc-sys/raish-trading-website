cd "$(dirname "$0")"; python build.py || exit 1
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"; D=$(pwd -W); P=$(cygpath -m "$(mktemp -d)")
s(){ "$CH" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$P" --virtual-time-budget=8000 "$@" >/dev/null 2>&1; }
s --default-background-color=00000000 --window-size=512,512 --screenshot="$D/docs/logo-mark.png" "file:///$D/logo-src/mark.html"
s --default-background-color=00000000 --window-size=1430,300 --screenshot="$D/docs/logo.png" "file:///$D/logo-src/full.html"
s --window-size=1280,3000 --screenshot="$D/logo-src/desktop.png" "file:///$D/docs/index.html"
s --window-size=520,3400 --screenshot="$D/logo-src/narrow.png" "file:///$D/docs/index.html"
ls -la docs logo-src
