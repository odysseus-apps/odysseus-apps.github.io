#!/usr/bin/env python3
"""Writes the static pages (English and Arabic landing pages, and the two link pages).
Run from the repository root: python3 tools/generate.py. Edit the text here, not in the HTML."""
import html, math, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
APK = "https://github.com/odysseus-apps/odysseus-android/releases/latest/download/odysseus.apk"
REPO = "https://github.com/odysseus-apps/odysseus-android"
FP = "7A:BF:BA:B3:45:66:A8:3C:DC:CD:B2:FB:FE:35:11:15:C4:50:A8:C7:3F:6E:DE:AF:28:3A:3B:7D:8A:32:6C:0D"
CSP = "default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; base-uri 'none'; form-action 'none'"
e = html.escape

def svg(d): return f'<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
ICONS = {
 "web": svg('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>'),
 "text": svg('<path d="M4 6h16M4 12h10M4 18h14"/>'),
 "image": svg('<rect x="3" y="4" width="18" height="16" rx="3"/><circle cx="9" cy="10" r="1.8"/><path d="m4 18 5-5 4 4 3-3 4 4"/>'),
 "timer": svg('<circle cx="12" cy="13" r="8"/><path d="M12 9v4l3 2M9 2h6"/>'),
 "person": svg('<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4.5 4-6.5 8-6.5s7 2 8 6.5"/>'),
 "lock": svg('<rect x="5" y="11" width="14" height="10" rx="2.5"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
}
DOWN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M6.5 10 12 15.5 17.5 10M4 20h16"/></svg>'
WAVE = "M0 50 " + " ".join(f"L{x} {50 + 30*math.sin(2*math.pi*x/400):.1f}" for x in range(4, 801, 4))

def P(*parts): return '<span class="path">' + ' › '.join(e(x) for x in parts) + '</span>'

C = {}
C["en"] = dict(
 lang="en", dir="ltr", file="index.html", pre="", shot="",
 title="Odysseus: tie yourself to the mast. A free Android self-control app",
 desc="A free, private Android app that helps you keep a promise to yourself. Choose how long. Until then, nothing on your phone can quietly undo it. Works without internet.",
 nav=[("#how","How it works"),("#install","Install"),("#permissions","Set up"),("#security","Security")],
 cta="Download for Android", cta2="How to install",
 tag_hero="Free. Private. Open source.",
 h1="Tie yourself to the mast.",
 lead="Odysseus is a free Android app that helps you keep a promise to yourself. You choose how long. Until the time is up, nothing on your phone can quietly undo it.",
 facts=["Android 11 or newer","Works without internet","No account, no ads"],
 tied="Tied", left="left in this session",
 see_tag="Screens", see_h="See it on your phone", see_p="Calm, dark and quiet. It never names what it protects you from.",
 shots=[("04-warning","A calm pause when something is blocked."),("02-home-tied","Your timer, always in view."),("07-untie-pin","A partner you trust can untie you early with a PIN."),("08-settings","You choose your own rules.")],
 how_h="How it works", how_tag="Three steps",
 how=[("Choose what to block","Websites, words and pictures on the screen. You set the rules once, while you are calm."),
      ("Tie yourself","Pick a time from 15 minutes to 30 days. Until it ends, the rules cannot be switched off."),
      ("Untie when the time is up","It unties by itself. For a real emergency, a person you trust can untie you early with a PIN.")],
 feat_h="What it does", feat_tag="Features",
 feats=[("web","Blocks websites in every browser","Choose from lists of adult, gambling and social media sites. Allow the ones you trust."),
        ("text","Blocks words","English, Arabic, and Arabic written in Latin letters."),
        ("image","Checks pictures on the screen","Done on your phone. Nothing is saved and nothing is sent."),
        ("timer","A timer you cannot cheat","Restarting the phone does not shorten it. Neither does changing the clock."),
        ("person","A partner who can untie you early","Optional. A person you trust holds a PIN for emergencies."),
        ("lock","Private by design","It has no way to go online, and it never names what it protects you from.")],
 br_h="Breathe before you decide", br_p="When an urge comes, Odysseus slows you down with a breathing screen: four seconds in, four seconds out. Most urges pass in a few minutes.", br_in="In", br_out="Out",
 inst_h="Install it in five steps", inst_tag="Install", inst_p="Odysseus is not in an app store, so Android asks a few extra questions. They are normal for any app that does not come from Google Play.",
 inst=[("Download the file","Tap Download. Your browser may warn that this type of file can harm your device. Tap Download anyway. The file is called odysseus.apk and is about 75 MB."),
       ("Let your browser install apps (only if asked)","If Android says your phone is not allowed to install unknown apps from this source, tap Settings, turn on Allow from this source, then go back."),
       ("Open the file and tap Install","Open odysseus.apk from the notification or the Downloads folder, then tap Install."),
       ("If Google Play Protect objects","Tap More details, then Install anyway. If there is no such button, follow the pictures below."),
       ("Open Odysseus","The setup starts. Next comes the permission guide: Odysseus needs four things turned on before it can tie you.")],
 pp_sum="Play Protect blocks the install? See it step by step",
 pp_img="assets/img/playprotect-en.svg", pp_alt="Eleven pictures: open Google Play, tap your picture, tap Play Protect, tap the gear, turn scanning off, install Odysseus, then turn scanning back on.",
 pp_why_h="Why this happens", pp_why="Google Play Protect checks apps that do not come from Google Play. Odysseus comes from GitHub and asks for two strong permissions, which Play Protect is careful about. It does not mean the app was found harmful.",
 pp_safe_h="Is turning it off dangerous?", pp_safe="Turning scanning off for a minute to install one app you trust is a normal way to install apps from outside Google Play. Turn it back on right after, and only do this for apps you trust.",
 per_h="Turn on four things", per_tag="Permission guide",
 per_p="Odysseus can only protect you if Android lets it see the screen and stops it being removed while you are tied. The app walks you through these in order. If you prefer, do them yourself here. The names of menus differ a little between phones; you can also type the name into the search box at the top of Settings.",
 perms=[
  ("1","Screen access (Accessibility)","So Odysseus can notice a blocked site, word or picture on the screen. It is read on the phone and never saved or sent.",
   ["In Odysseus, tap the Screen access button. Or open "+P("Settings","Accessibility")+".","Find Odysseus. It may be under Installed apps or Downloaded apps.","Turn on Use Odysseus.","Tap Allow."],
   "Switch greyed out, or a message says the setting is restricted? Use the box below."),
  ("2","Device admin","So Odysseus cannot be uninstalled while you are tied. When you are untied you can remove it freely.",
   ["In Odysseus, tap the Device admin button.","Read the screen, then tap Activate this device admin app.","By hand: search Settings for Device admin apps (usually under "+P("Settings","Security")+"), then choose Odysseus and Activate."],""),
  ("3","Notifications","So it can show your timer and warnings. Android 13 and newer ask for this.",
   ["When asked, tap Allow.","If you tapped Don't allow: "+P("Settings","Apps","Odysseus","Notifications")+", then turn it on."],""),
  ("4","Battery: unrestricted","So Android does not close Odysseus to save power. Without this, protection can stop after a few hours.",
   ["In Odysseus, tap the Battery button and choose Allow.","By hand: "+P("Settings","Apps","Odysseus","Battery")+", then choose Unrestricted (on some phones: Don't optimise or No restrictions)."],"")],
 al_h="Switch greyed out? Remove the restriction", al_why="Android 13 and newer protect Accessibility for apps installed outside a store, so the switch can be greyed out, or you see a message such as “Restricted setting” or “For your security, this setting is currently unavailable”. It is not a fault and it does not mean the app is unsafe. You lift it once, like this:",
 al=["Open "+P("Settings","Apps","Odysseus")+". Shortcut: press and hold the Odysseus icon, then tap App info.","Tap the three dots ⋮ at the top right.","Tap Allow restricted settings. Confirm with your fingerprint or phone PIN if asked.","Go back to "+P("Settings","Accessibility")+" and turn Odysseus on."],
 al_tip="Can’t see the three dots? Go back and try to turn the switch on once. Android then shows the option. On some phones the dots only appear after that first try.",
 br2_h="Your phone brand matters", br2_p="Some brands close apps in the background more aggressively. If protection stops after a while, turn these on. Names differ between versions.",
 brands=[("Samsung",[P("Settings","Battery","Background usage limits","Never sleeping apps")+": add Odysseus.",P("Settings","Apps","Odysseus","Battery")+": Unrestricted."]),
         ("Xiaomi, Redmi, POCO",[P("Settings","Apps","Manage apps","Odysseus")+": turn on Autostart.","Battery saver: No restrictions.","In Recents, pull the Odysseus card down and tap the lock."]),
         ("Oppo, Realme, OnePlus",[P("Settings","Battery","App battery management","Odysseus")+": allow background activity and auto launch."]),
         ("Huawei, Honor",[P("Settings","Battery","App launch","Odysseus")+": choose Manage manually, then turn on all three switches."]),
         ("Vivo, iQOO",[P("Settings","Battery","Background power consumption")+": allow Odysseus."]),
         ("Pixel and other plain Android",[P("Settings","Apps","Odysseus","App battery usage")+": Unrestricted."])],
 ok_h="Check that it worked", ok=["Open Odysseus. The setup screen shows which of the four are on.","The Tie button works only when screen access and device admin are on.","Try a short tie first, such as 15 minutes, and open a site you blocked to see it work."],
 sec_h="Security and permissions", sec_tag="Your privacy",
 sec_p="Odysseus has no internet permission. That means it cannot send anything anywhere, even if it wanted to. There is no account, no advertising and no tracking. What you set up stays on your phone, encrypted.",
 perm_h="What it asks for, and why",
 permlist=[("Accessibility","Lets Odysseus see what is on this phone’s screen so it can block. Read on the phone, never saved or sent."),
           ("Device admin","Stops the app being uninstalled while you are tied."),
           ("Notifications","Shows your timer and warnings."),
           ("Run at start and stay on","Keeps protection on after a restart and asks Android not to stop it to save battery."),
           ("Full-screen alerts","Shows the blocking screen over other apps.")],
 no_h="What it never asks for", no=["Internet","Camera","Microphone","Contacts","Location","Photos and files","SMS and calls"],
 ver_sum="Check the file yourself", ver_p="Every release is signed with the same key. The fingerprint (SHA-256) of the signing certificate is:", ver_p2="Each release page also lists the file checksum. The code is open source (GPL-3.0), so anyone can read how it works.",
 faq_h="Questions", faq_tag="FAQ",
 faq=[("Protection stopped after a few hours. What now?","Your phone closed Odysseus to save battery. Set Battery to Unrestricted and follow the tips for your phone brand above."),
      ("Accessibility turned itself off.","Do the restricted-settings step above, then turn Odysseus on again. Also check the battery setting."),
      ("Can I uninstall it while I am tied?","No. That is the point. When the timer ends, or your partner untied you, you can."),
      ("How do I remove Odysseus?","Wait until you are untied. Then turn off device admin in "+P("Settings","Security","Device admin apps")+" (choose Odysseus, then Deactivate). Optionally turn Odysseus off in "+P("Settings","Accessibility")+". Then uninstall it like any app. If Uninstall is greyed out, you are still tied or device admin is still on."),
      ("What if I need to untie early?","If you set a partner PIN, the person you chose can enter it. If you did not, you wait for the timer."),
      ("Does it work on iPhone?","Not yet. Odysseus is for Android 11 or newer.")],
 final_h="Keep the promise you made while calm.", final_p="Free, private and open source.",
 f_code="Source code", f_rel="All releases", f_issue="Report a problem", f_lic="Licence", other="/ar/")

C["ar"] = dict(
 lang="ar", dir="rtl", file="ar/index.html", pre="../", shot="ar-",
 title="أوديسيوس: اربط نفسك إلى الصاري. تطبيق مجاني لضبط النفس على أندرويد",
 desc="تطبيق أندرويد مجاني وخاص يعينك على الوفاء بعهدك مع نفسك. تختار المدّة، وإلى أن تنتهي لا يستطيع شيء في هاتفك أن ينقض عهدك خفية. يعمل بلا إنترنت.",
 nav=[("#how","كيف يعمل"),("#install","التثبيت"),("#permissions","الإعداد"),("#security","الأمان")],
 cta="نزّل التطبيق لأندرويد", cta2="كيف أثبّته",
 tag_hero="مجاني. خاص. مفتوح المصدر.",
 h1="اربط نفسك إلى الصاري.",
 lead="أوديسيوس تطبيق مجاني لأندرويد يعينك على الوفاء بعهدك مع نفسك. تختار المدّة، وإلى أن تنتهي لا يستطيع شيء في هاتفك أن ينقض عهدك خفية.",
 facts=["أندرويد 11 أو أحدث","يعمل بلا إنترنت","بلا حساب ولا إعلانات"],
 tied="مربوط", left="باقٍ في هذه الجلسة",
 see_tag="لقطات", see_h="شاهده على هاتفك", see_p="هادئ وداكن وساكن. ولا يذكر أبدًا ممّ يحميك.",
 shots=[("04-warning","وقفة هادئة حين يُحجب شيء."),("02-home-tied","مؤقّتك أمامك دائمًا."),("07-untie-pin","شريك تثق به يستطيع فكّ ربطك مبكرًا بالرمز."),("08-settings","تختار قواعدك بنفسك.")],
 how_h="كيف يعمل", how_tag="ثلاث خطوات",
 how=[("اختر ما تريد حجبه","المواقع والكلمات والصور على الشاشة. تضع القواعد مرّة واحدة وأنت هادئ."),
      ("اربط نفسك","اختر مدّةً من 15 دقيقة إلى 30 يومًا. وإلى أن تنتهي لا يمكن إيقاف القواعد."),
      ("تنحلّ إذا انقضى الوقت","ينحلّ الربط من تلقاء نفسه. وعند الضرورة القصوى يستطيع من تثق به أن يحلّك قبل الوقت برمز سرّي.")],
 feat_h="ماذا يفعل", feat_tag="المزايا",
 feats=[("web","يحجب المواقع في كل متصفّح","اختر من قوائم المواقع الإباحية والقمار والتواصل الاجتماعي، واسمح بما تثق به."),
        ("text","يحجب الكلمات","بالإنجليزية والعربية والعربية المكتوبة بحروف لاتينية."),
        ("image","يفحص الصور على الشاشة","يتمّ ذلك على هاتفك. ولا يُحفظ شيء ولا يُرسَل شيء."),
        ("timer","مؤقّت لا يُخدَع","إعادة تشغيل الهاتف لا تقصّر المدّة، وتغيير الساعة لا يقصّرها."),
        ("person","شريك يحلّك قبل الوقت","اختياري. شخص تثق به يحمل رمزًا سرّيًّا للطوارئ."),
        ("lock","خاصّ بطبعه","ليس له سبيل إلى الإنترنت، ولا يذكر ممّ يحميك.")],
 br_h="تنفّس قبل أن تقرّر", br_p="إذا هاجمتك رغبة، أبطأ بك أوديسيوس بشاشة تنفّس: أربع ثوانٍ شهيقًا وأربع زفيرًا. وأكثر الرغبات تزول في دقائق.", br_in="شهيق", br_out="زفير",
 inst_h="ثبّته في خمس خطوات", inst_tag="التثبيت", inst_p="أوديسيوس ليس في متجر تطبيقات، فيسألك أندرويد أسئلةً زائدة. وهي معتادة لكل تطبيق لا يأتي من متجر Google Play.",
 inst=[("نزّل الملف","اضغط «تنزيل». وقد يحذّرك المتصفّح من أن هذا النوع من الملفات قد يضرّ جهازك. فاضغط «تنزيل على أي حال». واسم الملف odysseus.apk وحجمه نحو 75 ميغابايت."),
       ("اسمح للمتصفّح بتثبيت التطبيقات (إن طُلب منك)","إن قال أندرويد إن هاتفك لا يسمح بتثبيت تطبيقات غير معروفة من هذا المصدر، فاضغط «الإعدادات» وشغّل «السماح من هذا المصدر» ثم ارجع."),
       ("افتح الملف واضغط «تثبيت»","افتح odysseus.apk من الإشعار أو من مجلد التنزيلات، ثم اضغط «تثبيت»."),
       ("إن اعترض Google Play Protect","اضغط «مزيد من التفاصيل» ثم «تثبيت على أي حال». وإن لم يوجد هذا الزرّ فاتبع الصور أدناه."),
       ("افتح أوديسيوس","يبدأ الإعداد. ثم يأتي دليل الأذونات: يحتاج أوديسيوس إلى تشغيل أربعة أمور قبل أن يربطك.")],
 pp_sum="هل يمنع Play Protect التثبيت؟ هذه الخطوات بالصور",
 pp_img="../assets/img/playprotect-ar.svg", pp_alt="إحدى عشرة صورة: افتح متجر Google Play، اضغط صورتك، اضغط Play Protect، اضغط الترس، أوقف الفحص، ثبّت أوديسيوس، ثم أعد تشغيل الفحص.",
 pp_why_h="لماذا يحدث هذا", pp_why="يفحص Google Play Protect التطبيقات التي لا تأتي من متجر Google Play. وأوديسيوس يأتي من GitHub ويطلب إذنين قويّين، وهما ما يحتاط منه Play Protect. وليس معنى ذلك أنه وجد التطبيق ضارًّا.",
 pp_safe_h="هل في إيقافه خطر؟", pp_safe="إيقاف الفحص دقيقةً لتثبيت تطبيق تثق به طريقة معتادة لتثبيت التطبيقات من خارج المتجر. وأعد تشغيله بعد ذلك مباشرة، ولا تفعل هذا إلا مع تطبيق تثق به.",
 per_h="شغّل أربعة أمور", per_tag="دليل الأذونات",
 per_p="لا يستطيع أوديسيوس أن يحميك إلا إذا سمح له أندرويد برؤية الشاشة ومنعه من الإزالة وأنت مربوط. وسيرشدك التطبيق إلى هذه الأمور بالترتيب. وإن شئت فافعلها بنفسك هنا. وأسماء القوائم تختلف قليلًا بين الهواتف؛ ويمكنك كتابة الاسم في خانة البحث أعلى الإعدادات.",
 perms=[
  ("1","إمكانية الوصول (Accessibility)","ليلاحظ أوديسيوس موقعًا أو كلمة أو صورة محجوبة على الشاشة. وتُقرأ على الهاتف ولا تُحفظ ولا تُرسَل.",
   ["في أوديسيوس اضغط زرّ «إمكانية الوصول»، أو افتح "+P("الإعدادات","إمكانية الوصول")+".","ابحث عن أوديسيوس. وقد يكون تحت «التطبيقات المثبّتة» أو «التطبيقات التي نزّلتها».","شغّل «استخدام أوديسيوس».","اضغط «السماح»."],
   "المفتاح رمادي، أو تقول الرسالة إن الإعداد مقيّد؟ استعمل المربّع أدناه."),
  ("2","مشرف الجهاز (Device admin)","لكيلا يمكن حذف أوديسيوس وأنت مربوط. فإذا انحللتَ فلك أن تزيله بحرّية.",
   ["في أوديسيوس اضغط زرّ «مشرف الجهاز».","اقرأ الشاشة ثم اضغط «تفعيل تطبيق مشرف الجهاز هذا».","يدويًّا: ابحث في الإعدادات عن «تطبيقات مشرف الجهاز» (وهي غالبًا في "+P("الإعدادات","الأمان")+")، ثم اختر أوديسيوس وفعّله."],""),
  ("3","الإشعارات","ليُظهر مؤقّتك وتنبيهاتك. ويطلبها أندرويد 13 وما بعده.",
   ["حين يُطلب منك اضغط «السماح».","إن ضغطت «عدم السماح»: "+P("الإعدادات","التطبيقات","أوديسيوس","الإشعارات")+"، ثم شغّلها."],""),
  ("4","البطارية: بلا قيود","لكيلا يغلق أندرويد أوديسيوس لتوفير الطاقة. وبدون هذا قد تتوقف الحماية بعد ساعات.",
   ["في أوديسيوس اضغط زرّ «البطارية» واختر «السماح».","يدويًّا: "+P("الإعدادات","التطبيقات","أوديسيوس","البطارية")+"، ثم اختر «بلا قيود» (وفي بعض الهواتف: «عدم التحسين» أو «بدون قيود»)."],"")],
 al_h="المفتاح رمادي؟ أزِل القيد", al_why="يحمي أندرويد 13 وما بعده «إمكانية الوصول» من التطبيقات المثبّتة من خارج المتجر، فقد يكون المفتاح رماديًّا، أو تظهر رسالة مثل «إعداد مقيّد» أو «لأمانك، هذا الإعداد غير متاح حاليًّا». وليس هذا عطلًا ولا يعني أن التطبيق غير آمن. وترفعه مرّة واحدة هكذا:",
 al=["افتح "+P("الإعدادات","التطبيقات","أوديسيوس")+". واختصارًا: اضغط مطوّلًا على أيقونة أوديسيوس ثم «معلومات التطبيق».","اضغط النقاط الثلاث ⋮ أعلى الشاشة.","اضغط «السماح بالإعدادات المقيّدة». وأكّد ببصمتك أو رمز هاتفك إن طُلب.","ارجع إلى "+P("الإعدادات","إمكانية الوصول")+" وشغّل أوديسيوس."],
 al_tip="لا ترى النقاط الثلاث؟ ارجع وحاول تشغيل المفتاح مرّة واحدة، فيُظهر أندرويد الخيار. وفي بعض الهواتف لا تظهر النقاط إلا بعد هذه المحاولة.",
 br2_h="ماركة هاتفك مهمّة", br2_p="تغلق بعض الماركات التطبيقات في الخلفية بشدّة. فإذا توقفت الحماية بعد حين فشغّل هذه الخيارات. وتختلف الأسماء بين الإصدارات.",
 brands=[("سامسونغ",[P("الإعدادات","البطارية","حدود الاستخدام في الخلفية","التطبيقات التي لا تنام أبدًا")+": أضف أوديسيوس.",P("الإعدادات","التطبيقات","أوديسيوس","البطارية")+": بلا قيود."]),
         ("شاومي وريدمي وبوكو",[P("الإعدادات","التطبيقات","إدارة التطبيقات","أوديسيوس")+": شغّل «التشغيل التلقائي».","توفير البطارية: بلا قيود.","في شاشة التطبيقات الأخيرة اسحب بطاقة أوديسيوس للأسفل واضغط القفل."]),
         ("أوبو وريلمي ون بلس",[P("الإعدادات","البطارية","إدارة بطارية التطبيقات","أوديسيوس")+": اسمح بالنشاط في الخلفية والتشغيل التلقائي."]),
         ("هواوي وهونر",[P("الإعدادات","البطارية","تشغيل التطبيق","أوديسيوس")+": اختر «الإدارة اليدوية» ثم شغّل المفاتيح الثلاثة."]),
         ("فيفو وآي كيو",[P("الإعدادات","البطارية","إدارة استهلاك الطاقة في الخلفية")+": اسمح لأوديسيوس."]),
         ("بكسل وأندرويد الصافي",[P("الإعدادات","التطبيقات","أوديسيوس","استخدام بطارية التطبيق")+": بلا قيود."])],
 ok_h="تحقّق من أنه يعمل", ok=["افتح أوديسيوس. فتُظهر شاشة الإعداد أيّ الأمور الأربعة مفعَّل.","لا يعمل زرّ الربط إلا إذا شُغّل الوصول إلى الشاشة ومشرف الجهاز.","جرّب ربطًا قصيرًا أولًا، كـ 15 دقيقة، وافتح موقعًا حجبتَه لترى الحجب."],
 sec_h="الأمان والأذونات", sec_tag="خصوصيتك",
 sec_p="ليس لأوديسيوس إذن الإنترنت. فلا يستطيع أن يرسل شيئًا إلى أحد ولو أراد. ولا حساب ولا إعلانات ولا تتبّع. وما تضبطه يبقى في هاتفك مشفَّرًا.",
 perm_h="ماذا يطلب ولماذا",
 permlist=[("إمكانية الوصول","يتيح لأوديسيوس أن يرى ما على شاشة هذا الهاتف ليحجب. يُقرأ على الهاتف ولا يُحفظ ولا يُرسَل."),
           ("مشرف الجهاز","يمنع إزالة التطبيق ما دمتَ مربوطًا."),
           ("الإشعارات","تُظهر المؤقّت والتنبيهات."),
           ("التشغيل عند البدء والبقاء","يُبقي الحماية بعد إعادة التشغيل ويطلب من أندرويد ألّا يوقفه لتوفير البطارية."),
           ("التنبيهات بملء الشاشة","تُظهر شاشة الحجب فوق التطبيقات الأخرى.")],
 no_h="ما لا يطلبه أبدًا", no=["الإنترنت","الكاميرا","الميكروفون","جهات الاتصال","الموقع","الصور والملفات","الرسائل والمكالمات"],
 ver_sum="تحقّق من الملف بنفسك", ver_p="كلّ إصدار موقَّع بالمفتاح نفسه. وبصمة (SHA-256) شهادة التوقيع هي:", ver_p2="وصفحة كل إصدار تعرض أيضًا بصمة الملف. والشفرة مفتوحة المصدر (GPL-3.0)، فلكل أحد أن يقرأ كيف تعمل.",
 faq_h="أسئلة", faq_tag="الأسئلة الشائعة",
 faq=[("توقفت الحماية بعد ساعات. ماذا أفعل؟","أغلق هاتفك أوديسيوس لتوفير البطارية. اجعل «البطارية» بلا قيود، واتبع نصائح ماركة هاتفك أعلاه."),
      ("أُغلقت «إمكانية الوصول» من تلقاء نفسها.","نفّذ خطوة «الإعدادات المقيّدة» أعلاه، ثم شغّل أوديسيوس مرّة أخرى. وراجع إعداد البطارية أيضًا."),
      ("هل أستطيع إزالته وأنا مربوط؟","لا. وهذا هو المقصود. فإذا انتهى المؤقّت، أو حلّك شريكك، فلك ذلك."),
      ("كيف أزيل أوديسيوس؟","انتظر حتى تنحلّ. ثم أوقف مشرف الجهاز من "+P("الإعدادات","الأمان","تطبيقات مشرف الجهاز")+" (اختر أوديسيوس ثم «إلغاء التفعيل»). ويمكنك أيضًا إيقافه من "+P("الإعدادات","إمكانية الوصول")+". ثم احذفه كأي تطبيق. وإن كان زرّ الحذف رماديًّا فأنت ما زلت مربوطًا أو مشرف الجهاز ما زال مفعّلًا."),
      ("ماذا إن احتجتُ إلى الحلّ قبل الوقت؟","إن وضعتَ رمزًا سرّيًّا للشريك أدخله من اخترتَه. وإن لم تضعه فانتظر المؤقّت."),
      ("هل يعمل على آيفون؟","ليس بعد. أوديسيوس لأندرويد 11 أو أحدث.")],
 final_h="أوفِ بالعهد الذي قطعتَه وأنت هادئ.", final_p="مجاني وخاص ومفتوح المصدر.",
 f_code="الشفرة المصدرية", f_rel="كل الإصدارات", f_issue="أبلغ عن مشكلة", f_lic="الرخصة", other="/")

def head(c, title, desc, extra=""):
    p = c["pre"]
    return (f'<!doctype html>\n<html lang="{c["lang"]}" dir="{c["dir"]}">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<meta http-equiv="Content-Security-Policy" content="{CSP}">\n<meta name="referrer" content="no-referrer">\n<title>{e(title)}</title>\n<meta name="description" content="{e(desc)}">\n'
            f'<meta name="theme-color" content="#000000"><meta name="color-scheme" content="dark">\n<link rel="icon" href="{p}assets/img/logo.svg" type="image/svg+xml">\n'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="website">\n'
            f'<link rel="preload" href="{p}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>\n{extra}<script src="{p}assets/boot.js"></script>\n<link rel="stylesheet" href="{p}assets/style.css">\n</head>\n')

def phone(src, alt, cls="phone"):
    return f'<div class="{cls}"><img src="{src}" alt="{e(alt)}" width="480" height="1041" decoding="async"></div>'

def steps(items, nested=False):
    out = '<ol class="steps">'
    for a, b in items: out += f'<li class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></li>'
    return out + '</ol>'

def landing(k):
    c = C[k]; p = c["pre"]
    en = k == "en"
    shot = lambda n: f'{p}assets/img/shots/{c["shot"]}{n}.webp'
    o = [head(c, c["title"], c["desc"], '<link rel="alternate" hreflang="en" href="https://odysseus-apps.github.io/">\n<link rel="alternate" hreflang="ar" href="https://odysseus-apps.github.io/ar/">\n'), '<body>\n']
    o.append(f'<header class="top"><div class="wrap bar"><a class="word" href="{"./" if en else "./"}"><img src="{p}assets/img/logo.svg" alt="" width="34" height="34">ODYSSEUS</a>'
             f'<nav class="nav" aria-label="Sections">{"".join(f"<a href={chr(34)}{h}{chr(34)}>{e(t)}</a>" for h, t in c["nav"])}</nav>'
             f'<nav class="lang" aria-label="Language"><a href="/" hreflang="en" lang="en" data-set-lang="en" aria-current="{str(en).lower()}">English</a><a href="/ar/" hreflang="ar" lang="ar" data-set-lang="ar" aria-current="{str(not en).lower()}">العربية</a></nav></div></header>\n<main>\n')
    # hero
    o.append(f'<div class="wrap hero"><div><span class="tag rv">{e(c["tag_hero"])}</span><h1 class="rv d1 mt-m">{e(c["h1"])}</h1><p class="lead rv d2">{e(c["lead"])}</p>'
             f'<div class="cta-row rv d3"><a class="btn pri" href="{APK}">{DOWN}<span>{e(c["cta"])}</span></a><a class="btn sec" href="#install">{e(c["cta2"])}</a></div>'
             f'<ul class="pills rv d3">{"".join(f"<li>{e(f)}</li>" for f in c["facts"])}</ul></div>'
             f'<div class="stage"><div class="glow"></div>{phone(shot("02-home-tied"), c["shots"][1][1], "phone big")}'
             f'<div class="live" aria-hidden="true"><span class="pill">{e(c["tied"])}</span><span class="clock" id="clock">23:41:00</span><small>{e(c["left"])}</small></div></div></div>\n')
    # screenshots
    o.append(f'<section id="see" class="band"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["see_tag"])}</span><h2>{e(c["see_h"])}</h2><p>{e(c["see_p"])}</p></div><div class="shots">'
             + "".join(f'<figure class="shot rv d{i} m0">{phone(shot(n), t)}<p>{e(t)}</p></figure>' for i, (n, t) in enumerate([c["shots"][0], c["shots"][2], c["shots"][3]], 1)) + '</div></div></section>\n')
    # how
    o.append(f'<section id="how"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["how_tag"])}</span><h2>{e(c["how_h"])}</h2></div><div class="grid g3">'
             + "".join(f'<div class="card rv d{i}"><span class="big-n">{i}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(c["how"], 1)) + '</div></div></section>\n')
    # features
    o.append(f'<section id="features" class="band"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["feat_tag"])}</span><h2>{e(c["feat_h"])}</h2></div><div class="grid g3">'
             + "".join(f'<div class="card rv">{ICONS[i]}<h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, a, b in c["feats"]) + '</div></div></section>\n')
    # breathe
    o.append(f'<section><div class="wrap breathe"><div class="rv"><span class="tag">Breathe</span><h2 class="mt-s">{e(c["br_h"])}</h2><p class="mist mt-s">{e(c["br_p"])}</p></div>'
             f'<div class="wave rv d1" role="img" aria-label="{e(c["br_h"])}"><svg viewBox="0 0 800 100" preserveAspectRatio="none" aria-hidden="true"><path d="{WAVE}" fill="none" stroke="#fff" stroke-width="2.5" vector-effect="non-scaling-stroke"/></svg><div class="lbl">{e(c["br_in"])} · {e(c["br_out"])}</div></div></div></section>\n')
    # install
    o.append(f'<section id="install" class="band"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["inst_tag"])}</span><h2>{e(c["inst_h"])}</h2><p>{e(c["inst_p"])}</p></div>{steps(c["inst"])}'
             f'<details class="rv"><summary>{e(c["pp_sum"])}</summary><div><img class="guide" src="{c["pp_img"]}" alt="{e(c["pp_alt"])}" loading="lazy"><h4>{e(c["pp_why_h"])}</h4><p>{e(c["pp_why"])}</p><h4 class="mt-s">{e(c["pp_safe_h"])}</h4><p>{e(c["pp_safe"])}</p></div></details>'
             f'<div class="cta-row"><a class="btn pri" href="{APK}">{DOWN}<span>{e(c["cta"])}</span></a></div></div></section>\n')
    # permissions
    pc = ""
    for n, name, why, st, note in c["perms"]:
        pc += (f'<div class="card rv"><span class="big-n">{n}</span><h3>{e(name)}</h3><p class="why">{e(why)}</p><ol class="sub">' + "".join(f"<li>{s}</li>" for s in st) + '</ol>' + (f'<p class="muted"><b>!</b> {e(note)}</p>' if note else '') + '</div>')
    o.append(f'<section id="permissions"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["per_tag"])}</span><h2>{e(c["per_h"])}</h2><p>{e(c["per_p"])}</p></div><div class="pc">{pc}</div>'
             f'<div class="alert rv"><span class="pill">!</span><h3 class="mt-s">{e(c["al_h"])}</h3><p class="mist">{e(c["al_why"])}</p><ol class="sub">' + "".join(f"<li>{s}</li>" for s in c["al"]) + f'</ol><p class="muted">{e(c["al_tip"])}</p></div>'
             f'<div class="sec-head rv mt-l"><h2 class="h2s">{e(c["br2_h"])}</h2><p>{e(c["br2_p"])}</p></div>'
             + "".join(f'<details class="rv"><summary>{e(b)}</summary><div><ul class="sub">' + "".join(f"<li>{s}</li>" for s in tips) + '</ul></div></details>' for b, tips in c["brands"])
             + f'<div class="card rv mt-xl"><h3>{e(c["ok_h"])}</h3><ul class="sub">' + "".join(f"<li>{e(s)}</li>" for s in c["ok"]) + '</ul></div></div></section>\n')
    # security (inverted)
    o.append(f'<section id="security" class="invert"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["sec_tag"])}</span><h2>{e(c["sec_h"])}</h2><p>{e(c["sec_p"])}</p></div>'
             f'<div class="grid g2"><div class="rv"><h3>{e(c["perm_h"])}</h3><dl class="perm">' + "".join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in c["permlist"]) + f'</dl></div>'
             f'<div class="rv d1"><h3>{e(c["no_h"])}</h3><ul class="pills">' + "".join(f"<li>{e(n)}</li>" for n in c["no"]) + f'</ul><details class="mt-xl"><summary>{e(c["ver_sum"])}</summary><div><p>{e(c["ver_p"])}</p><p><code>{FP}</code></p><p>{e(c["ver_p2"])}</p></div></details></div></div></div></section>\n')
    # faq
    o.append(f'<section id="faq"><div class="wrap"><div class="sec-head rv"><span class="tag">{e(c["faq_tag"])}</span><h2>{e(c["faq_h"])}</h2></div>'
             + "".join(f'<details class="rv"><summary>{e(q)}</summary><div><p>{a}</p></div></details>' for q, a in c["faq"]) + '</div></section>\n')
    # final
    o.append(f'<section class="band final"><div class="wrap"><div class="sec-head rv"><h2>{e(c["final_h"])}</h2><p>{e(c["final_p"])}</p></div><div class="cta-row rv d1"><a class="btn pri" href="{APK}">{DOWN}<span>{e(c["cta"])}</span></a></div></div></section>\n</main>\n')
    o.append(f'<footer><div class="wrap"><span>ODYSSEUS</span><span><a href="{REPO}">{e(c["f_code"])}</a> · <a href="{REPO}/releases">{e(c["f_rel"])}</a> · <a href="{REPO}/issues">{e(c["f_issue"])}</a> · <a href="{REPO}/blob/main/LICENSE">{e(c["f_lic"])} GPL-3.0</a></span></div></footer>\n<script src="{p}assets/site.js"></script>\n</body>\n</html>\n')
    return "".join(o)

LINK = {
 "pair": dict(en=("Add your partner", "Tap the button to open Odysseus. It will ask you to confirm before anything changes.", "Open Odysseus"),
              ar=("إضافة الشريك", "اضغط الزرّ لفتح أوديسيوس. وسيسألك التأكيد قبل أن يتغيّر شيء.", "افتح أوديسيوس")),
 "untie": dict(en=("Enter your partner's code", "Tap the button to open Odysseus with the code filled in. You still tap Untie yourself.", "Open Odysseus"),
               ar=("أدخل رمز الشريك", "اضغط الزرّ لفتح أوديسيوس والرمز مكتوب فيه. وأنت من يضغط «حلّ» بنفسك.", "افتح أوديسيوس")),
}
MSG = {"en": dict(bad="This link looks incomplete. Ask your partner to send it again.", desk="Odysseus is for Android phones. Open this link on the phone that has Odysseus.", get="Don't have Odysseus yet?", dl="Download it"),
       "ar": dict(bad="يبدو هذا الرابط ناقصًا. اطلب من شريكك أن يرسله مرّة أخرى.", desk="أوديسيوس لهواتف أندرويد. افتح هذا الرابط على الهاتف الذي فيه أوديسيوس.", get="ليس عندك أوديسيوس بعد؟", dl="نزّله")}

def linkpage(mode):
    base = dict(lang="en", dir="ltr", pre="../")
    o = [head(base, "Odysseus", "Opens the Odysseus app.", '<meta name="robots" content="noindex">\n'), f'<body data-mode="{mode}">\n<main class="wrap linkcard card">\n<img src="../assets/img/logo.svg" alt="" width="72" height="72">\n']
    for l in ("en", "ar"):
        h, p, b = LINK[mode][l]; m = MSG[l]; d = ' dir="rtl"' if l == "ar" else ""
        o.append(f'<div data-l="{l}" lang="{l}"{d} hidden>\n<h1>{e(h)}</h1>\n<div data-s="ok" hidden><p class="mist">{e(p)}</p><a id="open" class="btn pri" href="#">{e(b)}</a><p class="muted">{e(m["get"])} <a href="/{"ar/" if l=="ar" else ""}#install">{e(m["dl"])}</a></p></div>\n'
                 f'<p data-s="bad" hidden>{e(m["bad"])}</p><p data-s="desktop" hidden>{e(m["desk"])}</p>\n</div>\n')
    o.append('<noscript><p>Open this link in a browser that allows JavaScript, or copy the whole link and paste it in Odysseus (Settings, Partner, Add a partner).</p><p dir="rtl" lang="ar">افتح هذا الرابط في متصفّح يسمح بالجافاسكربت، أو انسخ الرابط كلّه والصقه في أوديسيوس.</p></noscript>\n</main>\n<script src="../assets/go.js"></script>\n</body>\n</html>\n')
    return "".join(o)

def write(rel, text):
    f = ROOT / rel; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(text, encoding="utf-8")
write("index.html", landing("en")); write("ar/index.html", landing("ar"))
write("p/index.html", linkpage("pair")); write("u/index.html", linkpage("untie"))
print("pages written")
