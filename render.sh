cd "$(dirname "$0")"; python build.py || exit 1
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"; D=$(pwd -W); P=$(cygpath -m "$(mktemp -d)")
s(){ "$CH" --headless=new --disable-gpu --hide-scrollbars --user-data-dir="$P" --virtual-time-budget=8000 "$@" >/dev/null 2>&1; }
s --default-background-color=00000000 --window-size=512,612 --screenshot="$D/draft/logo-mark.png" "file:///$D/draft/mark.html"
s --default-background-color=00000000 --window-size=1300,460 --screenshot="$D/draft/logo.png" "file:///$D/draft/logo.html"
for n in index what-we-do who-we-are contact; do
s --window-size=1296,3400 --screenshot="$D/draft/$n.png" "file:///$D/draft/$n.html"
s --window-size=520,4400 --screenshot="$D/draft/$n-phone.png" "file:///$D/draft/$n.html"; done
python - <<'PY'
from PIL import Image,ImageChops
def cut(f):
    im=Image.open(f).convert("RGB"); return im.crop((0,0,im.width,ImageChops.difference(im,Image.new("RGB",im.size,(255,255,255))).getbbox()[3]))
for f,b in (("logo-mark",(0,0,512,512)),("logo",None)):
    im=Image.open(f"draft/{f}.png").convert("RGBA"); im.crop(b or im.getbbox()).save(f"draft/{f}.png")
N=("index","what-we-do","who-we-are","contact")
for suf,w in(("",640),("-phone",400)):
    I=[cut(f"draft/{n}{suf}.png") for n in N]; I=[i.resize((w,i.height*w//i.width)) for i in I]
    a=Image.new("RGB",(4*w+120,max(i.height for i in I)+48),(150,150,150))
    for k,i in enumerate(I): a.paste(i,(24+k*(w+24),24))
    a.save(f"draft/all-pages{suf}.png")
PY
