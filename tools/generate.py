#!/usr/bin/env python3
"""Writes the static pages (English and Arabic landing pages, and the two link pages). Run from the repository root: python3 tools/generate.py"""
import html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
APK = "https://github.com/odysseus-apps/odysseus-android/releases/latest/download/odysseus.apk"
REPO = "https://github.com/odysseus-apps/odysseus-android"
FP = "7A:BF:BA:B3:45:66:A8:3C:DC:CD:B2:FB:FE:35:11:15:C4:50:A8:C7:3F:6E:DE:AF:28:3A:3B:7D:8A:32:6C:0D"
CSP = "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'none'; form-action 'none'"
e = html.escape

DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M6.5 10 12 15.5 17.5 10M4 20h16"/></svg>'
ICONS = {
 "web": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/></svg>',
 "text": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6h16M4 12h10M4 18h14"/></svg>',
 "image": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="m4 18 5-5 4 4 3-3 4 4"/></svg>',
 "timer": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/></svg>',
 "person": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4-6.5 8-6.5s7 2 8 6.5"/></svg>',
 "lock": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>',
}

C = {
"en": dict(
 lang="en", dir="ltr", file="index.html", prefix="",
 title="Odysseus: tie yourself to the mast",
 desc="A free, private Android app that helps you keep a promise to yourself. Choose how long. Until then, nothing on your phone can quietly undo it. Works without internet.",
 skip="Skip to content", switch_en="English", switch_ar="العربية",
 h1="Tie yourself to the mast.",
 lead="Odysseus is a free Android app that helps you keep a promise to yourself. You choose how long. Until the time is up, nothing on your phone can quietly undo it.",
 cta="Download for Android",
 facts=["Free and open source", "Android 11 or newer", "Works without internet"],
 ring_t="02:14:00", ring_l="Tied. Time left.",
 how_h="How it works", how_p="Three steps. You do the first two when you are calm.",
 how=[("Choose what to block","Websites, words and pictures on the screen. You pick the rules once."),
      ("Tie yourself","Choose a time from 15 minutes to 30 days. Until it ends, the rules cannot be switched off."),
      ("Untie when the time is up","It unties by itself. For a real emergency, a person you trust can untie you early with a PIN.")],
 inst_h="Install it in five steps", inst_p="Odysseus is not in an app store, so Android asks a few extra questions. They are normal.",
 inst=[("Download","Tap the Download button. Your browser may say that this type of file can be harmful. Tap Download anyway."),
       ("Open the file","Open odysseus.apk from your notifications or the Downloads folder. If Android asks, allow your browser to install apps."),
       ("If Google Play Protect objects","Tap More details, then Install anyway. If there is no such button, open the pictures below."),
       ("Open Odysseus and follow the setup","It asks you to turn on two things: Accessibility and Device admin. On Android 13 or newer you may first need App info, then the three dots, then Allow restricted settings."),
       ("Tie yourself","Choose how long, and you are done.")],
 pp_sum="Play Protect blocks the install? See it step by step",
 pp_img="assets/img/playprotect-en.svg", pp_alt="Eleven pictures: open Google Play, tap your picture, tap Play Protect, tap the gear, turn scanning off, install Odysseus, then turn scanning back on.",
 pp_why_h="Why this happens", pp_why="Google Play Protect checks apps that do not come from Google Play. Odysseus comes from GitHub and asks for two strong permissions, which Play Protect is careful about. It does not mean the app was found harmful.",
 pp_safe_h="Is turning it off dangerous?", pp_safe="Turning scanning off for a minute to install one app you trust is a normal way to install apps from outside Google Play. Turn it back on right after. Only do this for apps you trust.",
 feat_h="What it does",
 feats=[("web","Blocks websites in every browser","Choose from lists of adult, gambling and social media sites. You can also allow sites you trust."),
        ("text","Blocks words","English, Arabic, and Arabic written in Latin letters."),
        ("image","Checks pictures on the screen","Done on your phone. Nothing is saved and nothing is sent."),
        ("timer","A timer you cannot cheat","Restarting the phone does not shorten it, and changing the clock does not either."),
        ("person","A partner who can untie you early","Optional. A person you trust holds a PIN for emergencies."),
        ("lock","Private by design","The app never names what it protects you from. It has no way to go online.")],
 sec_h="Security and permissions",
 sec_p="Odysseus has no internet permission. That means it cannot send anything anywhere, even if it wanted to. There is no account, no advertising and no tracking. What you set up stays on your phone, encrypted.",
 perm_h="What it asks for, and why",
 perms=[("Accessibility","Lets Odysseus see what is on this phone's screen, such as web addresses and text, so it can block. It is read on the phone, and never saved or sent."),
        ("Device admin","Stops the app from being uninstalled while you are tied. When you are untied, you are free to remove it."),
        ("Notifications","Shows your timer and warnings."),
        ("Run at start and stay on","Keeps protection on after a restart, and asks Android not to stop it to save battery."),
        ("Full-screen alerts","Shows the blocking screen over other apps.")],
 no_h="What it never asks for", no=["Internet","Camera","Microphone","Contacts","Location","Photos and files","SMS and calls"],
 ver_sum="Check the file yourself", ver_p="Every release is signed with the same key. The fingerprint (SHA-256) of the signing certificate is:", ver_p2="Each release page also lists the file checksum.",
 oss="Odysseus is open source (GPL-3.0). Anyone can read how it works.",
 faq_h="Questions",
 faq=[("Can I uninstall it while I am tied?","No. That is the point. When the timer ends, or your partner untied you, you can."),
      ("Does it work on iPhone?","Not yet. Odysseus is for Android 11 or newer."),
      ("What if I need to untie early?","If you set a partner PIN, the person you chose can enter it. If you did not set one, you wait for the timer."),
      ("Is it safe to install from GitHub?","The app is open source and signed with one key. You can check the fingerprint above, and read the code.")],
 f_code="Source code", f_rel="All releases", f_issue="Report a problem", f_lic="Licence",
 other_href="/ar/", other_lang="ar",
),
"ar": dict(
 lang="ar", dir="rtl", file="ar/index.html", prefix="../",
 title="أوديسيوس: اربط نفسك إلى الصاري",
 desc="تطبيق أندرويد مجاني وخاص يعينك على الوفاء بعهدك مع نفسك. تختار المدّة، وإلى أن تنتهي لا يستطيع شيء في هاتفك أن ينقض عهدك خفية. يعمل بلا إنترنت.",
 skip="تخطَّ إلى المحتوى", switch_en="English", switch_ar="العربية",
 h1="اربط نفسك إلى الصاري.",
 lead="أوديسيوس تطبيق مجاني لأندرويد يعينك على الوفاء بعهدك مع نفسك. تختار المدّة، وإلى أن تنتهي لا يستطيع شيء في هاتفك أن ينقض عهدك خفية.",
 cta="نزّل التطبيق لأندرويد",
 facts=["مجاني ومفتوح المصدر", "أندرويد 11 أو أحدث", "يعمل بلا إنترنت"],
 ring_t="02:14:00", ring_l="أنت مربوط. الوقت المتبقي.",
 how_h="كيف يعمل", how_p="ثلاث خطوات. وأوّلها وثانيها تفعلهما وأنت هادئ.",
 how=[("اختر ما تريد حجبه","المواقع والكلمات والصور على الشاشة. تضع القواعد مرّة واحدة."),
      ("اربط نفسك","اختر مدّةً من 15 دقيقة إلى 30 يومًا. وإلى أن تنتهي لا يمكن إيقاف القواعد."),
      ("تنحلّ إذا انقضى الوقت","ينحلّ الربط من تلقاء نفسه. وعند الضرورة القصوى يستطيع من تثق به أن يحلّك قبل الوقت برقم سرّي.")],
 inst_h="ثبّته في خمس خطوات", inst_p="أوديسيوس ليس في متجر تطبيقات، فيسألك أندرويد أسئلةً زائدة. وهي أمر معتاد.",
 inst=[("نزّل الملف","اضغط زرّ التنزيل. وقد يحذّرك المتصفّح من هذا النوع من الملفات. فاضغط «نزّل على أي حال»."),
       ("افتح الملف","افتح odysseus.apk من الإشعارات أو من مجلد التنزيلات. وإن سأل أندرويد فاسمح للمتصفّح بتثبيت التطبيقات."),
       ("إن اعترض Google Play Protect","اضغط «مزيد من التفاصيل» ثم «تثبيت على أي حال». وإن لم يوجد هذا الزرّ فافتح الصور أدناه."),
       ("افتح أوديسيوس واتبع الإعداد","يطلب منك تشغيل أمرين: «إمكانية الوصول» و«مشرف الجهاز». وفي أندرويد 13 فما فوق قد تحتاج أوّلًا إلى «معلومات التطبيق» ثم النقاط الثلاث ثم «السماح بالإعدادات المقيّدة»."),
       ("اربط نفسك","اختر المدّة وانتهى الأمر.")],
 pp_sum="هل يمنع Play Protect التثبيت؟ هذه الخطوات بالصور",
 pp_img="../assets/img/playprotect-ar.svg", pp_alt="إحدى عشرة صورة: افتح متجر Google Play، اضغط صورتك، اضغط Play Protect، اضغط الترس، أوقف الفحص، ثبّت أوديسيوس، ثم أعد تشغيل الفحص.",
 pp_why_h="لماذا يحدث هذا", pp_why="يفحص Google Play Protect التطبيقات التي لا تأتي من متجر Google Play. وأوديسيوس يأتي من GitHub ويطلب إذنين قويّين، وهما ما يحتاط منه Play Protect. وليس معنى ذلك أنّه وجد التطبيق ضارًّا.",
 pp_safe_h="هل في إيقافه خطر؟", pp_safe="إيقاف الفحص دقيقةً لتثبيت تطبيق تثق به طريقة معتادة لتثبيت التطبيقات من خارج المتجر. وأعد تشغيله بعد ذلك مباشرة. ولا تفعل هذا إلا مع تطبيق تثق به.",
 feat_h="ماذا يفعل",
 feats=[("web","يحجب المواقع في كل متصفّح","اختر من قوائم المواقع الإباحية والقمار والتواصل الاجتماعي. ويمكنك أن تسمح بمواقع تثق بها."),
        ("text","يحجب الكلمات","بالإنجليزية والعربية والعربية المكتوبة بحروف لاتينية."),
        ("image","يفحص الصور على الشاشة","يتمّ ذلك على هاتفك. ولا يُحفظ شيء ولا يُرسَل شيء."),
        ("timer","مؤقّت لا يُخدَع","إعادة تشغيل الهاتف لا تقصّر المدّة، وتغيير الساعة لا يقصّرها أيضًا."),
        ("person","شريك يحلّك قبل الوقت","اختياري. شخص تثق به يحمل رقمًا سرّيًّا للطوارئ."),
        ("lock","خاصّ بطبعه","لا يذكر التطبيق ممّ يحميك. وليس له سبيل إلى الإنترنت.")],
 sec_h="الأمان والأذونات",
 sec_p="ليس لأوديسيوس إذن الإنترنت. فلا يستطيع أن يرسل شيئًا إلى أحد ولو أراد. ولا حساب ولا إعلانات ولا تتبّع. وما تضبطه يبقى في هاتفك مشفَّرًا.",
 perm_h="ماذا يطلب ولماذا",
 perms=[("إمكانية الوصول","يتيح لأوديسيوس أن يرى ما على شاشة هذا الهاتف، كعناوين المواقع والنصوص، ليحجب. وتُقرأ على الهاتف ولا تُحفظ ولا تُرسَل."),
        ("مشرف الجهاز","يمنع إزالة التطبيق ما دمتَ مربوطًا. فإذا انحللتَ فلك أن تزيله."),
        ("الإشعارات","تُظهر المؤقّت والتنبيهات."),
        ("التشغيل عند البدء والبقاء","يُبقي الحماية بعد إعادة التشغيل، ويطلب من أندرويد ألّا يوقفه لتوفير البطارية."),
        ("التنبيهات بملء الشاشة","تُظهر شاشة الحجب فوق التطبيقات الأخرى.")],
 no_h="ما لا يطلبه أبدًا", no=["الإنترنت","الكاميرا","الميكروفون","جهات الاتصال","الموقع","الصور والملفات","الرسائل والمكالمات"],
 ver_sum="تحقّق من الملف بنفسك", ver_p="كلّ إصدار موقَّع بالمفتاح نفسه. وبصمة (SHA-256) شهادة التوقيع هي:", ver_p2="وصفحة كل إصدار تعرض أيضًا بصمة الملف.",
 oss="أوديسيوس مفتوح المصدر (GPL-3.0). ولكل أحد أن يقرأ كيف يعمل.",
 faq_h="أسئلة",
 faq=[("هل أستطيع إزالته وأنا مربوط؟","لا. وهذا هو المقصود. فإذا انتهى المؤقّت، أو حلّك شريكك، فلك ذلك."),
      ("هل يعمل على آيفون؟","ليس بعد. أوديسيوس لأندرويد 11 أو أحدث."),
      ("ماذا إن احتجتُ إلى الحلّ قبل الوقت؟","إن وضعتَ رقمًا سرّيًّا للشريك أدخله من اخترتَه. وإن لم تضعه فانتظر المؤقّت."),
      ("هل التثبيت من GitHub آمن؟","التطبيق مفتوح المصدر وموقَّع بمفتاح واحد. ويمكنك أن تطابق البصمة أعلاه وأن تقرأ الشفرة.")],
 f_code="الشفرة المصدرية", f_rel="كل الإصدارات", f_issue="أبلغ عن مشكلة", f_lic="الرخصة",
 other_href="/", other_lang="en",
),
}

def head(c, title, desc, extra=""):
    p = c["prefix"]
    return (f'<!doctype html>\n<html lang="{c["lang"]}" dir="{c["dir"]}">\n<head>\n<meta charset="utf-8">\n'
            f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<meta http-equiv="Content-Security-Policy" content="{CSP}">\n<meta name="referrer" content="no-referrer">\n'
            f'<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n'
            f'<meta name="theme-color" content="#1d5c63">\n<link rel="icon" href="{p}assets/img/logo.svg" type="image/svg+xml">\n'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">\n'
            f'{extra}<link rel="stylesheet" href="{p}assets/style.css">\n</head>\n')

def landing(k):
    c = C[k]; p = c["prefix"]
    en_cur = "true" if k == "en" else "false"; ar_cur = "true" if k == "ar" else "false"
    alt = ('<link rel="alternate" hreflang="en" href="https://odysseus-apps.github.io/">\n'
           '<link rel="alternate" hreflang="ar" href="https://odysseus-apps.github.io/ar/">\n')
    o = [head(c, c["title"], c["desc"], alt), '<body>\n']
    o.append(f'<div class="wrap"><header class="top"><a class="brand" href="{p or "./"}"><img src="{p}assets/img/logo.svg" alt="" width="40" height="40">Odysseus</a>'
             f'<nav class="lang" aria-label="Language"><a href="/" hreflang="en" lang="en" data-set-lang="en" aria-current="{en_cur}">{c["switch_en"]}</a>'
             f'<a href="/ar/" hreflang="ar" lang="ar" data-set-lang="ar" aria-current="{ar_cur}">{c["switch_ar"]}</a></nav></header></div>\n<main>\n')
    # hero
    o.append(f'<div class="wrap hero"><div><h1>{e(c["h1"])}</h1><p class="lead">{e(c["lead"])}</p>'
             f'<a class="cta" href="{APK}">{DOWN}<span>{e(c["cta"])}</span></a>'
             f'<ul class="facts">{"".join(f"<li>{e(f)}</li>" for f in c["facts"])}</ul></div>'
             f'<div class="ring" role="img" aria-label="{e(c["ring_l"])} {c["ring_t"]}"><svg viewBox="0 0 200 200" aria-hidden="true"><circle class="track" cx="100" cy="100" r="92"/><circle class="arc" cx="100" cy="100" r="92"/></svg>'
             f'<div class="in" aria-hidden="true"><span class="t">{c["ring_t"]}</span><span class="l">{e(c["ring_l"])}</span></div></div></div>\n')
    # how
    o.append(f'<section class="band" id="how"><div class="wrap"><h2>{e(c["how_h"])}</h2><p class="muted">{e(c["how_p"])}</p><ol class="steps">'
             + "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in c["how"]) + '</ol></div></section>\n')
    # install
    o.append(f'<section id="install"><div class="wrap"><h2>{e(c["inst_h"])}</h2><p class="muted">{e(c["inst_p"])}</p><ol class="steps">'
             + "".join(f'<li><h3>{e(a)}</h3><p>{e(b)}</p></li>' for a, b in c["inst"]) + '</ol>'
             f'<details><summary>{e(c["pp_sum"])}</summary><div><img src="{c["pp_img"]}" alt="{e(c["pp_alt"])}" loading="lazy">'
             f'<h3>{e(c["pp_why_h"])}</h3><p>{e(c["pp_why"])}</p><h3>{e(c["pp_safe_h"])}</h3><p>{e(c["pp_safe"])}</p></div></details>'
             f'<a class="cta" href="{APK}">{DOWN}<span>{e(c["cta"])}</span></a></div></section>\n')
    # features
    o.append(f'<section class="band" id="features"><div class="wrap"><h2>{e(c["feat_h"])}</h2><div class="grid">'
             + "".join(f'<div class="feat">{ICONS[i]}<h3>{e(a)}</h3><p class="muted">{e(b)}</p></div>' for i, a, b in c["feats"]) + '</div></div></section>\n')
    # security
    o.append(f'<section id="security"><div class="wrap"><h2>{e(c["sec_h"])}</h2><p>{e(c["sec_p"])}</p><h3 class="sp">{e(c["perm_h"])}</h3><dl class="perm">'
             + "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["perms"]) + f'</dl><h3 class="sp">{e(c["no_h"])}</h3><ul class="no">'
             + "".join(f'<li>{e(n)}</li>' for n in c["no"]) + f'</ul><details><summary>{e(c["ver_sum"])}</summary><div><p>{e(c["ver_p"])}</p><p><code>{FP}</code></p><p>{e(c["ver_p2"])}</p></div></details>'
             f'<p class="muted">{e(c["oss"])}</p></div></section>\n')
    # faq
    o.append(f'<section class="band" id="faq"><div class="wrap"><h2>{e(c["faq_h"])}</h2>'
             + "".join(f'<details><summary>{e(q)}</summary><div><p>{e(a)}</p></div></details>' for q, a in c["faq"]) + '</div></section>\n</main>\n')
    o.append(f'<footer><div class="wrap"><span>Odysseus</span><span><a href="{REPO}">{e(c["f_code"])}</a> · <a href="{REPO}/releases">{e(c["f_rel"])}</a> · '
             f'<a href="{REPO}/issues">{e(c["f_issue"])}</a> · <a href="{REPO}/blob/main/LICENSE">{e(c["f_lic"])} GPL-3.0</a></span></div></footer>\n'
             f'<script src="{p}assets/lang.js"></script>\n</body>\n</html>\n')
    return "".join(o)

LINK = {
 "pair": dict(en=("Add your partner", "Tap the button to open Odysseus. It will ask you to confirm before anything changes.", "Open Odysseus"),
              ar=("إضافة الشريك", "اضغط الزرّ لفتح أوديسيوس. وسيسألك التأكيد قبل أن يتغيّر شيء.", "افتح أوديسيوس")),
 "untie": dict(en=("Enter your partner's code", "Tap the button to open Odysseus with the code filled in. You still tap Untie yourself.", "Open Odysseus"),
               ar=("أدخل رمز الشريك", "اضغط الزرّ لفتح أوديسيوس والرمز مكتوب فيه. وأنت من يضغط «حلّ» بنفسك.", "افتح أوديسيوس")),
}
MSG = {"en": dict(bad="This link looks incomplete. Ask your partner to send it again.", desk="Odysseus is for Android phones. Open this link on the phone that has Odysseus.",
                  get="Don't have Odysseus yet?", dl="Download it"),
       "ar": dict(bad="يبدو هذا الرابط ناقصًا. اطلب من شريكك أن يرسله مرّة أخرى.", desk="أوديسيوس لهواتف أندرويد. افتح هذا الرابط على الهاتف الذي فيه أوديسيوس.",
                  get="ليس عندك أوديسيوس بعد؟", dl="نزّله")}

def linkpage(mode):
    base = dict(lang="en", dir="ltr", prefix="../")
    o = [head(base, "Odysseus", "Opens the Odysseus app.", '<meta name="robots" content="noindex">\n'), f'<body data-mode="{mode}">\n<main class="card">\n<img src="../assets/img/logo.svg" alt="" width="64" height="64">\n']
    for l in ("en", "ar"):
        h, p, b = LINK[mode][l]; m = MSG[l]; d = ' dir="rtl"' if l == "ar" else ""
        o.append(f'<div data-l="{l}" lang="{l}"{d} hidden>\n<h1 class="h">{e(h)}</h1>\n'
                 f'<div data-s="ok" hidden><p>{e(p)}</p><a id="open" class="cta" href="#">{e(b)}</a><p class="muted">{e(m["get"])} <a href="/{"ar/" if l=="ar" else ""}#install">{e(m["dl"])}</a></p></div>\n'
                 f'<p data-s="bad" hidden>{e(m["bad"])}</p><p data-s="desktop" hidden>{e(m["desk"])}</p>\n</div>\n')
    o.append('<noscript><p>Open this link in a browser that allows JavaScript, or copy the whole link and paste it in Odysseus (Settings, Partner, Add).</p><p dir="rtl" lang="ar">افتح هذا الرابط في متصفّح يسمح بالجافاسكربت، أو انسخ الرابط كلّه والصقه في أوديسيوس.</p></noscript>\n</main>\n<script src="../assets/go.js"></script>\n</body>\n</html>\n')
    return "".join(o)

def write(rel, text):
    f = ROOT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding="utf-8")

write("index.html", landing("en")); write("ar/index.html", landing("ar"))
write("p/index.html", linkpage("pair")); write("u/index.html", linkpage("untie"))
print("pages written")
