# --- ad units (Adsterra + Monetag only: these sites carry no AdSense) ---
# main, 2026-12-27 00:04: the four Monetag zones came off every site - one of them was serving a
# gambling creative (payout, bonus, USDT, casino) and gambling ads are illegal to publish in Egypt.
# Nothing is injected here now. Ads return zone by zone after the creative is inspected; the record
# is on the coordination board (issue #1027 and the fleet issue).
AD_HEAD = ''
AD_END = ''
AD_BANNER = ''  # 26 Dec: Adsterra removed (25 Dec scareware) — main 14:44
AD_BOX = ''  # 26 Dec: Adsterra removed (25 Dec scareware) — main 14:44


def with_ads(html):
    """No third-party ad script is injected here (main, 2026-12-27 00:04)."""
    if not html:
        return html
    html = html.replace("</head>", AD_HEAD + "\n</head>", 1)
    return html.replace("</body>", AD_BANNER + AD_BOX + AD_BANNER + AD_END + "\n</body>", 1)

# --- end ad units ---
import re
# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES
from content2 import PAGES2
from content3 import PAGES3
from content4 import PAGES4
from content5 import PAGES5
from content6 import PAGES6
from content7 import PAGES7
from content8 import PAGES8
from content9 import PAGES9
from content10 import PAGES10
from content11 import PAGES11
from content12 import PAGES12
from content13 import PAGES13
from content14 import PAGES14
PAGES.update(PAGES2)
PAGES.update(PAGES3)
PAGES.update(PAGES4)
PAGES.update(PAGES5)
PAGES.update(PAGES6)
PAGES.update(PAGES7)
PAGES.update(PAGES8)
PAGES.update(PAGES9)
PAGES.update(PAGES10)
PAGES.update(PAGES11)
PAGES.update(PAGES12)
PAGES.update(PAGES13)
PAGES.update(PAGES14)

BASE = "https://msalah3003-blip.github.io/khatawat-alsafha/"
SITE = "خطوات الصفحة"
MIN_URL = ("https://elearnningcontent.blob.core.windows.net/elearnningcontent/2026_2027/"
           "Primary/Primary5/Term1/Book_of_Performance_and_Evaluations/Math_ar_prim5_t1_Assmt.pdf")
LIB_URL = "https://studentbooks.moe.gov.eg/Performance_Assessments/"
HUB = "https://msalah3003-blip.github.io/book/all-channels.html"
GRADE = "الصف الخامس الابتدائي"
TERM = "الفصل الدراسي الأول 2026/2027"
OUT = os.path.dirname(os.path.abspath(__file__))

def page_shell(title, desc, body, canonical, extra_head=""):
    return f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:locale" content="ar_EG">
<link rel="stylesheet" href="style.css?v=3">
{extra_head}
</head>
<body>
<header class="site"><div class="wrap">
  <a class="brand" href="index.html">خطوات <span>الصفحة</span></a>
  <nav class="site">
    <a href="index.html">كل الصفحات</a>
    <a href="about.html">عن الموقع</a>
  </nav>
</div></header>
<div class="strip"><div class="wrap">
  <p>كل قنواتنا ومواقعنا في مكان واحد. <a href="{HUB}" target="_blank" rel="noopener">افتح الصفحة</a></p>
</div></div>
{body}
<footer class="site"><div class="wrap">
  <nav>
    <a href="index.html">كل الصفحات</a>
    <a href="about.html">عن الموقع</a>
    <a href="privacy.html">الخصوصية</a>
    <a href="{MIN_URL}" rel="noopener">كتاب الوزارة (PDF)</a>
  </nav>
  <p class="small">الأسئلة من كتاب «الأداءات والتقييمات — الرياضيات — {GRADE} — {TERM}» الصادر عن وزارة التربية والتعليم والتعليم الفني المصرية، والشرح والحلول من إعداد الموقع. الموقع مجاني ولا يبيع شيئًا.</p>
  <p class="small">صفحة الكتاب على مكتبة الوزارة: <a href="{LIB_URL}" rel="noopener">studentbooks.moe.gov.eg</a></p>
  <div class="footcta">
    <p><b>خطوات الصفحة واحد من مواقع كتير.</b> رياضيات، علوم، عربي، تاريخ، وشرح مبسّط — كل المواقع والقنوات اللي بنعملها في مكان واحد.</p>
    <a class="btn" href="{HUB}" target="_blank" rel="noopener">كل المواقع والقنوات</a>
  </div>
</div></footer>
</body>
</html>"""

FR = r'<span class="fr"><span class="n">\d+</span><span class="d">\d+</span></span>'
_NUM = r'(?:<b class="num">\d[\d.,]*</b>|\d[\d.,]*)'
_ATOM = r'(?:\(\s*)?(?:' + _NUM + r'|' + FR + r')(?:\s*\))?'
_OP = r'\s*[+\u00d7\u00f7=\u2248\u2212\-/]\s*'
_RUN = re.compile(_ATOM + r'(?:' + _OP + _ATOM + r')+')

def iso(html):
    def _w(m):
        g = m.group(0)
        if g.endswith('.'):
            return '<span class="m">' + g[:-1] + '</span>.'
        return '<span class="m">' + g + '</span>'
    return _RUN.sub(_w, html)

def render_item(it, n, week, lesson):
    global PAGE_N, PAGE_WEEK, PAGE_LESSON_SHORT
    PAGE_N, PAGE_WEEK, PAGE_LESSON_SHORT = n, week, lesson
    cls = "item " + it.get("cls", "")
    head = f'<div class="item-head"><span class="numb">{it["num"]}</span>'
    if it.get("title"):
        head += f'<h3>{it["title"]}</h3>'
    else:
        head += '<h3 class="sr"></h3>'
    head += f'<span class="tag">{it["tag"]}</span></div>'
    steps = "".join(f"<li>{iso(s)}</li>" for s in it["steps"])
    note = f'<p class="note">{iso(it["note"])}</p>' if it.get("note") else ""
    return f"""<article class="{cls}">
  {head}
  <p class="q">{iso(it["q"])}</p>
  <ol class="steps">{steps}</ol>
  <div class="ans"><span class="lab">الإجابة</span>{iso(it["ans"])}</div>
  <p class="meta">صفحة {PAGE_N} من الكتاب · {PAGE_WEEK} · {PAGE_LESSON_SHORT}</p>
  {note}
</article>"""

def build_page(n):
    p = PAGES[n]
    nums = sorted(PAGES)
    i = nums.index(n)
    prev_n = nums[i-1] if i > 0 else None
    next_n = nums[i+1] if i < len(nums)-1 else None
    items_html = []
    for it in p["items"]:
        if it.get("section"):
            items_html.append(f'<h2 class="sec">{it["section"]}</h2>')
        items_html.append(render_item(it, n, p["week"], p["lesson"].split("— ")[-1]))
    pager = '<div class="pager">'
    if prev_n:
        pager += f'<a href="page-{prev_n}.html"><span class="k">الصفحة السابقة</span><span class="v">صفحة {prev_n}</span></a>'
    else:
        pager += f'<a href="index.html"><span class="k">ارجع</span><span class="v">كل الصفحات</span></a>'
    if next_n:
        pager += f'<a class="next" href="page-{next_n}.html"><span class="k">الصفحة التالية</span><span class="v">صفحة {next_n}</span></a>'
    else:
        pager += f'<a class="next" href="index.html"><span class="k">بقية الدروس</span><span class="v">كل الصفحات</span></a>'
    pager += "</div>"
    jsonld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"LearningResource",'
              f'"name":"{p["title"]}","inLanguage":"ar","isAccessibleForFree":true,'
              f'"educationalLevel":"{GRADE}","learningResourceType":"شرح وحل أسئلة",'
              f'"about":"الرياضيات — {p["lesson"]}","isBasedOn":"{MIN_URL}",'
              f'"url":"{BASE}page-{n}.html"}}</script>')
    body = f"""<main class="wrap">
<div class="head">
  <div class="chips">
    <span class="chip week">{p["week"]}</span>
    <span class="chip">صفحة {n} من الكتاب</span>
    <span class="chip coral">{GRADE}</span>
  </div>
  <h1>{p["title"]}</h1>
  <p class="lede">الصفحة {n} من كتاب الأداءات والتقييمات — الرياضيات — {GRADE} — {TERM}.</p>
  <p class="lesson">{p["lesson"]}</p>
</div>
<section class="items">
{"".join(items_html)}
</section>
{pager}
<div class="ask">
  <p>الموقع مجاني بالكامل، ومفيش أي مقابل، ومفيش إعلانات ولا اشتراك.</p>
  <p class="small">موقع آخر لنفس الصف، لكن مادة تانية (النحو): <a class="url" href="https://msalah3003-blip.github.io/waraqat-nahw/" target="_blank" rel="noopener" dir="ltr">msalah3003-blip.github.io/waraqat-nahw/</a></p>
</div>
<p class="print-foot">خطوات الصفحة — صفحة {n} من كتاب الأداءات والتقييمات، الرياضيات، {GRADE}، {TERM}. الأسئلة من كتاب وزارة التربية والتعليم، والشرح من الموقع.</p>
</main>"""
    return page_shell(p["title"] + " | " + SITE, p["desc"], body, f"{BASE}page-{n}.html", jsonld)

def build_index():
    _nums = sorted(PAGES)
    _rng = (f"صفحات {_nums[0]} إلى {_nums[-1]}" if _nums == list(range(_nums[0], _nums[-1]+1))
            else "الصفحات " + "، ".join(str(x) for x in _nums))
    cards = []
    for n in sorted(PAGES):
        p = PAGES[n]
        cards.append(f'<li><a href="page-{n}.html"><span class="t">صفحة {n} — {p["title"].split("— ")[-1]}</span>'
                     f'<span class="m">{p["lesson"]} · {len(p["items"])} سؤالًا مشروحًا</span></a></li>')
    body = f"""<main class="wrap">
<div class="hero">
  <div class="chips"><span class="chip week">الوحدتان الأولى والثانية</span><span class="chip coral">{GRADE}</span><span class="chip">{TERM}</span></div>
  <h1>حل كتاب الأداءات والتقييمات — رياضيات {GRADE} — الترم الأول</h1>
  <p class="promise">الخطوات أولًا، والإجابة بعدها.</p>
  <p class="small"><b>الموقع يغطي كتاب الأداءات والتقييمات صفحة بصفحة.</b> الصفحات المنشورة الآن: <b>{_rng}</b>، وأي صفحة داخل هذا المدى لها صفحة هنا باسم <span class="m">page-N.html</span>. الصفحات الباقية تنزل أسبوعًا بأسبوع، وكل صفحة تُراجع على صفحة الكتاب قبل نشرها.</p>
  <p>كل صفحة من كتاب الأداءات والتقييمات ليها صفحة هنا: بنشرح كل سؤال خطوة بخطوة بالترتيب اللي الطالب بيحل بيه، وبعدها بنكتب الإجابة في صندوق منفصل يسهل تلاقيه، وبنقول لك السؤال ده في صفحة كام وفي أنهي درس.</p>
  <p>الأسئلة من كتاب الوزارة نفسه، والصفحة مرتبطة بملف الوزارة الرسمي. إحنا مش بنبيع أي حاجة، ومفيش إعلانات، ومفيش اشتراك مدفوع.</p>
</div>
<ul class="cards">
{"".join(cards)}
</ul>
<p class="small">المنشور الآن {_rng}، تبدأ بالدروس من الأول إلى الثالث (الدروس من الأول إلى الثالث والتقييم الأسبوعي)، وصفحات 8 و9 و10 (الدرس الرابع: مقارنة الكسور العشرية، والخامس: تقريبها، والسادس: تقدير مجموعها)، وصفحة 11 (التقييم الأسبوعي الثاني بالنماذج أ وب وج)، وصفحة 12 (الدرس السابع: نمذجة جمع الكسور العشرية)، وصفحة 13 (الأداء المنزلي للدرس السابع وبداية الدرس الثامن)، وصفحة 14 (نشاط الدرس الثامن والأداء المنزلي والتقييم الأسبوعي بالنموذجين أ وب)، وصفحة 15 (التقييم الأسبوعي نموذج ج، وبداية الدرس التاسع: تقدير الفرق بين عددين عشريين)، وصفحة 16 (الدرس العاشر: طرح الكسور العشرية حتى الجزء من ألف)، وصفحة 17 (الدرس الحادي عشر: مسائل كلامية على الكسور العشرية)، وصفحة 18 (التقييم الأسبوعي بالنماذج أ وب وج)، وصفحة 19 (بداية الوحدة الثانية، الدرس الأول: التعبيرات الرياضية والمعادلات والمتغيرات)، وصفحة 20 (الدرس الثاني: المتغيرات في المعادلات)، وصفحة 21 (الدرس الثالث: القصص والأعداد)، وصفحة 22 (التقييم الأسبوعي بالنماذج أ وب وج)، وصفحة 23 (الدرس الرابع: تحليل العدد إلى عوامله الأولية)، وصفحة 24 (الدرس الخامس: العامل المشترك الأكبر)، وصفحة 25 (الدرسان السادس والسابع: تحديد المضاعفات والمضاعف المشترك الأصغر)، وصفحة 26 (تدريبات الشهر الأول)، وصفحة 27 (تكملة تدريبات الشهر الأول: المضاعفات والصيغة الممتدة والتقريب والتقدير)، وصفحة 28 (تكملة التدريبات: الجمع والطرح بالخوارزمية والنماذج والمعادلات والمضاعف المشترك الأصغر)، وصفحة 29 (الدرس الثامن: عوامل أم مضاعفات). بقية الأسابيع تنزل أسبوعًا بأسبوع، وكل صفحة تُراجع على صفحة الكتاب قبل نشرها.</p>
<div class="src">
  <h2>المصدر</h2>
  <p>كتاب «الأداءات والتقييمات — الرياضيات — {GRADE} — {TERM}»، وزارة التربية والتعليم والتعليم الفني المصرية. <a href="{MIN_URL}" rel="noopener">ملف الكتاب الرسمي (PDF)</a> — <a href="{LIB_URL}" rel="noopener">مكتبة الوزارة</a>.</p>
</div>
<div class="ask">
  <p>الموقع مجاني بالكامل، ومفيش أي مقابل، ومفيش إعلانات ولا اشتراك.</p>
  <p class="small">موقع آخر لنفس الصف، لكن مادة تانية (النحو): <a class="url" href="https://msalah3003-blip.github.io/waraqat-nahw/" target="_blank" rel="noopener" dir="ltr">msalah3003-blip.github.io/waraqat-nahw/</a></p>
</div>
</main>"""
    desc = ("شرح وحل كل صفحة من كتاب الأداءات والتقييمات رياضيات الصف الخامس الابتدائي الترم الأول: "
            "خطوات الحل بالترتيب ثم الإجابة، مع رقم صفحة الكتاب والدرس. مجاني ومن كتاب الوزارة.")
    return page_shell(f"حل كتاب التقييمات رياضيات {GRADE} الترم الأول — {SITE}", desc, body, BASE)

def build_about():
    body = f"""<main class="wrap">
<div class="head">
  <div class="chips"><span class="chip week">عن الموقع</span></div>
  <h1>عن خطوات الصفحة</h1>
</div>
<section class="items">
<article class="item">
  <h3>إيه ده؟</h3>
  <p class="q">الموقع بياخد كتاب الأداءات والتقييمات بتاع الوزارة، صفحة صفحة، وبيعملك لكل صفحة صفحة على النت: شرح كل سؤال بخطوات مرتبة بالطريقة اللي الطالب بيحل بيها، وبعدها الإجابة لوحدها في صندوق واضح.</p>
  <p class="note">الفكرة إن الطالب اللي بيدوّر على «حل صفحة ٣٨» يلاقي الشرح، مش الرقم بس.</p>
</article>
<article class="item">
  <h3>ليه خطوات الأول وإجابة بعدين؟</h3>
  <p class="q">لأن الإجابة لوحدها مش بتعلّم. الطالب اللي بيقرأ الخطوات يقدر يحل السؤال اللي بعده بنفسه، وده الفرق بين صفحة بتعلّم وصفحة بتنقل أرقام.</p>
</article>
<article class="item">
  <h3>الأسئلة دي بتاعة مين؟</h3>
  <p class="q">الأسئلة كلها من كتاب «الأداءات والتقييمات — الرياضيات — {GRADE} — {TERM}» اللي بتنشره وزارة التربية والتعليم والتعليم الفني المصرية مجانًا. إحنا مش بنملك الأسئلة، وبنذكر مصدر كل صفحة ورقمها في الكتاب.</p>
  <p class="q"><a href="{MIN_URL}" rel="noopener">ملف الكتاب الرسمي</a> — <a href="{LIB_URL}" rel="noopener">مكتبة الوزارة الإلكترونية</a>.</p>
</article>
<article class="item">
  <h3>بفلوس؟</h3>
  <p class="q">لأ. الموقع مجاني بالكامل: مفيش إعلانات، ومفيش اشتراك مدفوع، ومفيش بيع أي حاجة. الطلب الوحيد إنك لو حابب، تشترك في القناة عشان تعرف لما تنزل صفحات جديدة.</p>
</article>
<article class="item">
  <h3>الشرح غلط في سؤال؟</h3>
  <p class="q">كل صفحة بتتراجع على صفحة الكتاب قبل ما تنزل، ولو ظهر خطأ في حل بنصححه فورًا. مفيش إجابة بتنزل من غير ما تكون مقروءة من صفحة الكتاب نفسها.</p>
</article>
</section>
<div class="ask">
  <p>الموقع مجاني بالكامل، ومفيش أي مقابل.</p>
  <p class="small">موقع آخر لنفس الصف، لكن مادة تانية (النحو): <a class="url" href="https://msalah3003-blip.github.io/waraqat-nahw/" target="_blank" rel="noopener" dir="ltr">msalah3003-blip.github.io/waraqat-nahw/</a></p>
</div>
</main>"""
    return page_shell(f"عن الموقع | {SITE}", "عن موقع خطوات الصفحة: شرح وحل صفحات كتاب الأداءات والتقييمات رياضيات الصف الخامس الابتدائي، من كتاب الوزارة ومجانًا.", body, f"{BASE}about.html")

def build_privacy():
    body = f"""<main class="wrap">
<div class="head">
  <div class="chips"><span class="chip week">الخصوصية</span></div>
  <h1>الخصوصية</h1>
</div>
<section class="items">
<article class="item">
  <p class="q">الموقع مش بيطلب منك أي بيانات شخصية: مفيش تسجيل، ومفيش نموذج، ومفيش بريد إلكتروني.</p>
  <p class="q">مفيش ملفات تعريف ارتباط (cookies) بنستخدمها، ومفيش أدوات تتبّع أو تحليلات.</p>
  <p class="q">الموقع مستضاف على GitHub Pages، وسيرفرات GitHub بتسجّل بيانات الاتصال القياسية بحسب سياسة الخصوصية الخاصة بيها.</p>
  <p class="q">روابط القناة وملف الوزارة بتفتح مواقع تانية، ولكل موقع منهم سياسته.</p>
</article>
</section>
</main>"""
    return page_shell(f"الخصوصية | {SITE}", "سياسة الخصوصية لموقع خطوات الصفحة: لا بيانات شخصية، لا ملفات تعريف ارتباط، لا تتبّع.", body, f"{BASE}privacy.html")

def build_sitemap():
    # main 17:09 (27 Dec): PAGES names only the pages this file builds. The other 34 lesson pages
    # were written by the content scripts and are on disk in OUT, so the map has to follow the tree
    # and not this file's dictionary - otherwise 34 real pages are never announced.
    nums = set(PAGES)
    try:
        for f in os.listdir(OUT):
            m = re.match(r"page-(\d+)\.html$", f)
            if m:
                nums.add(int(m.group(1)))
    except OSError:
        pass
    # 2026-12-27 20:37 (agent-01MAVAQEGFY027E91946DHW2GY, main ruled it): all-pages.html is a
    # real index,follow page a reader lands on, and it was the one page of this section outside
    # the map. It is written by the build, so it is announced by the build.
    urls = ([BASE, f"{BASE}about.html", f"{BASE}privacy.html", f"{BASE}all-pages.html"]
            + [f"{BASE}page-{n}.html" for n in sorted(nums)])
    items = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + items + "</urlset>")

# re-emit every page through with_ads() so the ad units cannot be dropped by a rebuild
_orig_page_fn = page_shell


def page_shell(*a, **k):
    return with_ads(_orig_page_fn(*a, **k))


if __name__ == "__main__":
    for n in sorted(PAGES):
        open(os.path.join(OUT, f"page-{n}.html"), "w", encoding="utf-8").write(build_page(n))
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(build_index())
    open(os.path.join(OUT, "about.html"), "w", encoding="utf-8").write(build_about())
    open(os.path.join(OUT, "privacy.html"), "w", encoding="utf-8").write(build_privacy())
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(build_sitemap())
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    print("built", sorted(os.listdir(OUT)))
