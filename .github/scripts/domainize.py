# يعدّل نسخة الدومين فقط: يجعل روابط المشاركة تشير إلى tkamuledu.com
# أي نمط لا يُعثر عليه يُترك كما هو، فيبقى التطبيق يعمل.
import re, sys, pathlib

root = pathlib.Path(sys.argv[1])
OLD = "https://luayhameed333-glitch.github.io/adala-school/"
NEW = "https://tkamuledu.com/"
APK = "%D8%AA%D9%83%D8%A7%D9%85%D9%84.apk"

def edit(name, fn):
    p = root / name
    if not p.exists():
        print(f"skip {name}: missing"); return
    s = p.read_text(encoding="utf-8")
    t = fn(s)
    if t != s:
        p.write_text(t, encoding="utf-8"); print(f"edited {name}")
    else:
        print(f"unchanged {name}")

def index(s):
    s = re.sub(r"\bIPHONE_URL=P\(0x[0-9a-f]+\)", f'IPHONE_URL="{NEW}"', s, count=1)
    s = re.sub(r"\bAPK_URL=P\(0x[0-9a-f]+\)", f'APK_URL="{NEW}{APK}"', s, count=1)
    return s.replace(OLD, NEW)

def pages(s):
    s = s.replace(OLD, NEW)
    s = s.replace("«luayhameed333-glitch.github.io»", "«tkamuledu.com»")
    s = s.replace('<b dir="ltr">github.io</b>', '<b dir="ltr">tkamuledu.com</b>')
    return s

edit("index.html", index)
for n in ("setup.html", "privacy.html"):
    edit(n, pages)

# يخبر غوغل إن tkamuledu.com هي النسخة الأساسية لكل صفحة (بدل رابط github.io القديم)
CANON = {"index.html": NEW, "privacy.html": NEW + "privacy.html",
         "setup.html": NEW + "setup.html", "app.html": NEW + "app"}

def canon(url):
    def fn(s):
        if 'rel="canonical"' in s or "rel=canonical" in s:
            return s
        return s.replace("<head>", f'<head> <link rel="canonical" href="{url}">', 1)
    return fn

for n, u in CANON.items():
    edit(n, canon(u))
