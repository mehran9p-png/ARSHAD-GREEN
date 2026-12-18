"""Educational structural and conceptual SVG figures for Subject 3: Management Theories."""


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. mgmt-13-schools-scott.svg: Scott 2x2 Organization Typology + Historical Timeline
    c = Canvas(
        "دسته‌بندی اسکات و سیر تحول مکاتب مدیریت",
        "جدول چهارگونهٔ ریچارد اسکات بر پایهٔ محورهای باز/بسته و عقلایی/طبیعی همراه با روند زمانی شکل‌گیری مکاتب مدیریت.",
        h=446,
    )
    c.header("دسته‌بندی چهارگانهٔ اسکات و سیر مکاتب مدیریت", "گذر تاریخی از نگریستن به درون سازمان (بسته) به تعامل پیوسته با محیط (باز)")
    cw = [132, 210, 210]
    rows = [
        ["سیستم بسته (بی‌توجه به محیط)", "گونهٔ ۱: کلاسیک (تیلور، فایول، وبر)", "گونهٔ ۲: روابط انسانی (مایو، بارنارد)"],
        ["سیستم باز (تعامل با محیط)", "گونهٔ ۳: اقتضایی (لارنس، تامپسون)", "گونهٔ ۴: بوم‌شناسی، نهادی، منابع"],
    ]
    c.table(24, 78, sum(cw), 40, rows, cw, header=["مرز / جهت", "عقلایی (هدف و ساختار رسمی)", "طبیعی (روابط، بقا و نیروها)"], font_size=8.3)

    c.rect(24, 212, 552, 204, fill=P["CARD"], stroke=P["GRID"], rx=12)
    c.text(300, 234, "سیر تکامل چهارگانهٔ نظریه‌های سازمان و تصویر انسان", size=11.6, fill=P["PURPLE"])
    stages = [
        ("۱. کلاسیک (۱۹۰۰)", "کارایی، انسان اقتصادی", P["SOFT_P"], P["PURPLE"], 446),
        ("۲. روابط انسانی", "هاثورن، انسان اجتماعی", P["SOFT_G"], P["GREEN"], 306),
        ("۳. سیستمی و کمی", "سیستم باز و بازخورد", P["SOFT_Y"], P["GOLD"], 166),
        ("۴. اقتضایی و نوین", "تناسب، آشوب، فرانوگرا", P["SOFT_P"], P["PURPLE"], 26),
    ]
    for title, sub, bg, st, x in stages:
        c.box_label(x, 252, 128, 72, title, sub, fill=bg, stroke=st, tsize=9.8, ssize=8.2)
    for x1, x2 in [(444, 436), (304, 296), (164, 156)]:
        c.line(x1, 288, x2, 288, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.text(300, 352, "تصویر کلیدی: اقتصادی (کلاسیک) ← اجتماعی (نئوکلاسیک) ← پیچیده (سیستمی) ← موقعیت‌سنج (اقتضایی)", size=9.2, fill=P["INK"])
    c.text(300, 376, "نگرش هچ: کلاسیک (عینیت) ← نوگرا (مدل علّی) ← تفسیری (ساخت معنا) ← فرانوگرا (کلاژ و نقد روایت)", size=9.1, fill=P["MUTED"], weight="normal")
    c.text(300, 398, "پایان خطی بسته = بوروکراسی ماشینی | تعامل پویا با محیط = سیستم باز و بوم‌شناسی", size=8.5, fill=P["PURPLE"])
    save_svg("mgmt-13-schools-scott.svg", c.render())

    # 2. mgmt-13-systems-morgan.svg: Open System Loop + Parsons Levels & Morgan Metaphors
    c = Canvas(
        "الگوی سیستم باز، سطوح پارسونز و استعاره‌های مورگان",
        "جریان درون‌داد و فرایند و برون‌داد همراه با بازخورد سایبرنتیک، سه سطح نهادی و مدیریتی و فنی پارسونز، و استعاره‌های گرت مورگان.",
        h=446,
    )
    c.header("جریان سیستم باز، سطوح پارسونز و هشت استعارهٔ مورگان", "سیستم باز با آنتروپی منفی (تجدید انرژی) و هم‌پایانی از مسیرهای گوناگون به بقای پویا می‌رسد")
    c.rect(24, 74, 552, 118, fill=P["CARD"], stroke=P["PURPLE"], sw=1.4, rx=12)
    sys_boxes = [
        ("محیط بیرونی و ورودی", "سرمایه، داده، مواد خام", P["SOFT_P"], P["PURPLE"], 444),
        ("فرایند تبدیل", "تولید، هماهنگی، فناوری", P["SOFT_G"], P["GREEN"], 302),
        ("ستاده و برون‌داد", "کالا، خدمت، ارزش محیطی", P["SOFT_Y"], P["GOLD"], 160),
        ("بازخورد و تعدیل", "کاهش انحراف یا تقویت", "#fdf1f1", P["RED"], 34),
    ]
    for title, sub, bg, st, x in sys_boxes:
        c.box_label(x, 88, 114, 56, title, sub, fill=bg, stroke=st, tsize=9.8, ssize=8.2)
    for x1, x2 in [(442, 418), (300, 276), (158, 150)]:
        c.line(x1, 116, x2, 116, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.path("M 91 146 L 91 174 L 501 174 L 501 146", stroke=P["GREEN"], sw=2, dash="5 3", marker_end="arrG")
    c.text(296, 165, "حلقهٔ بازخورد (تغذیهٔ گرایشی) و آنتروپی منفی ← تعادل پویا", size=9.2, fill=P["GREEN"])

    c.rect(24, 206, 266, 206, fill=P["SOFT_G"], stroke=P["GREEN"], rx=12)
    c.text(157, 228, "سه سطح پارسونز و سلسله‌مراتب بولدینگ", size=11, fill=P["GREEN"])
    c.text(157, 252, "• نهادی: پیوند با جامعه و کسب مشروعیت", size=9.4, fill=P["INK"], weight="normal")
    c.text(157, 274, "• مدیریتی: هماهنگی و چانه‌زنی منابع", size=9.4, fill=P["INK"], weight="normal")
    c.text(157, 296, "• فنی: اجرای مستقیم عملیات تولیدی", size=9.4, fill=P["INK"], weight="normal")
    c.line(42, 314, 272, 314, stroke=P["GREEN"], sw=1, dash="3 3")
    c.text(157, 334, "سلسله‌مراتب ۹گانهٔ بولدینگ:", size=9.8, fill=P["GREEN"])
    c.text(157, 356, "۱.ایستا ۲.ساعت ۳.ترموستات (کنترل بازخورد)", size=9, fill=P["INK"], weight="normal")
    c.text(157, 376, "۴.سلول (باز) ۵.گیاه ۶.حیوان (عصبی) ۷.انسان", size=9, fill=P["INK"], weight="normal")
    c.text(157, 396, "۸.سازمان اجتماعی ۹.نظام‌های متعالی", size=9, fill=P["INK"], weight="normal")

    c.rect(310, 206, 266, 206, fill=P["SOFT_P"], stroke=P["PURPLE"], rx=12)
    c.text(443, 228, "هشت استعارهٔ کلیدی گرت مورگان", size=11, fill=P["PURPLE"])
    c.text(443, 254, "۱. ماشین: کارایی و پیش‌بینی‌پذیری عقلایی", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 276, "۲. ارگانیسم: بقای سیستم باز و تناسب محیطی", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 298, "۳. مغز: یادگیری سازمانی و پردازش اطلاعات", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 320, "۴. فرهنگ: ارزش‌ها و معانی مشترک اعضا", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 342, "۵. نظام سیاسی: ائتلاف، تعارض و چانه‌زنی قدرت", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 364, "۶. زندان روانی: اسارت ذهن در پیش‌فرض‌های کهنه", size=9.2, fill=P["INK"], weight="normal")
    c.text(443, 386, "۷. جریان و دگرگونی   ۸. ابزار سلطه و بهره‌کشی", size=9.2, fill=P["RED"])
    save_svg("mgmt-13-systems-morgan.svg", c.render())

    # 3. mgmt-14-mintzberg.svg: Mintzberg 5 Parts & 5 Configurations
    c = Canvas(
        "اجزای پنج‌گانه و پیکربندی‌های سازمانی مینتزبرگ",
        "نمودار ساختاری پنج بخش سازمان در نظریهٔ مینتزبرگ همراه با جدول پنج پیکربندی، سازوکار هماهنگی غالب و بخش کلیدی هر الگو.",
        h=446,
    )
    c.header("الگوی پنج‌بخشی مینتزبرگ و پنج پیکربندی ساختاری", "شناخت نوع پیکربندی با تعیین سازوکار هماهنگی اصلی و بخش صاحب قدرت انجام می‌شود")
    c.rect(318, 76, 258, 328, fill=P["CARD"], stroke=P["GRID"], rx=12)
    c.box_label(392, 92, 110, 44, "رأس راهبردی", "نظارت مستقیم (ساده)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.2, ssize=8)
    c.box_label(392, 152, 110, 48, "خط میانی", "ساختار بخشی", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.2, ssize=8)
    c.box_label(342, 220, 210, 56, "هستهٔ عملیاتی", "تولید و ارائه خدمت (حرفه‌ای)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.4, ssize=8.2)
    c.box_label(460, 294, 102, 54, "ستاد فنی", "استانداردسازی کار", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10, ssize=8)
    c.box_label(332, 294, 106, 54, "ستاد پشتیبانی", "خدمات و ادهوکراسی", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10, ssize=8)
    c.line(447, 136, 447, 152, stroke=P["INK"], sw=2, marker_end="arrI")
    c.line(447, 200, 447, 220, stroke=P["INK"], sw=2, marker_end="arrI")
    c.text(447, 370, "استانداردسازی فرایند = ستاد فنی (ماشینی)", size=8.6, fill=P["PURPLE"])
    c.text(447, 388, "استانداردسازی مهارت = هستهٔ عملیاتی (حرفه‌ای)", size=8.6, fill=P["GREEN"])

    cw_m = [72, 74, 72, 72]
    mrows = [
        ["ساده", "نظارت مستقیم", "رأس راهبردی", "جوان، کوچک"],
        ["ماشینی", "استاندارد فرایند", "ستاد فنی", "کار تکراری"],
        ["حرفه‌ای", "استاندارد مهارت", "هستهٔ عملیاتی", "بیمارستان/دانشگاه"],
        ["بخشی", "استاندارد ستاده", "خط میانی", "تنوع بازارها"],
        ["ادهوکراسی", "سازگاری متقابل", "ستاد پشتیبانی", "پیچیده و پویا"],
    ]
    c.table(20, 78, sum(cw_m), 40, mrows, cw_m, header=["الگو", "هماهنگی", "بخش کلیدی", "بافت مناسب"], font_size=8.2)
    c.rect(20, 368, 290, 34, fill="#fdf1f1", stroke=P["RED"], rx=8)
    c.text(165, 389, "دقت کنکوری: تمرکززدایی افقی در ماشینی فقط نزد ستاد فنی است", size=8.2, fill=P["RED"])
    save_svg("mgmt-14-mintzberg.svg", c.render())

    # 4. mgmt-14-tech-struct.svg: Mechanistic vs Organic + Perrow & Thompson
    c = Canvas(
        "ساختار مکانیکی و ارگانیک در برابر فناوری پرو و تامپسون",
        "مقایسهٔ دوگانه‌های ساختاری برنز و استاکر و رابینز همراه با ماتریس فناوری چارلز پرو و انواع وابستگی تامپسون.",
        h=446,
    )
    c.header("ساختار مکانیکی و ارگانیک در برابر فناوری پرو و تامپسون", "تناسب عدم اطمینان محیط و پیچیدگی فناوری با الگوی کنترل و هماهنگی سازمان")
    c.rect(306, 76, 270, 132, fill=P["SOFT_P"], stroke=P["PURPLE"], rx=12)
    c.text(441, 98, "ساختار مکانیکی (برنز و استاکر)", size=11, fill=P["PURPLE"])
    c.text(441, 122, "• تخصص افقی بالا و مرزهای وظیفه‌ای سخت", size=9.1, fill=P["INK"], weight="normal")
    c.text(441, 144, "• رسمیت زیاد و قواعد مکتوب فراوان", size=9.1, fill=P["INK"], weight="normal")
    c.text(441, 166, "• تمرکز تصمیم در رأس و ارتباطات عمودی", size=9.1, fill=P["INK"], weight="normal")
    c.text(441, 188, "• مناسب محیط باثبات و تولید انبوه (وودوارد)", size=9.1, fill=P["PURPLE"])

    c.rect(24, 76, 270, 132, fill=P["SOFT_G"], stroke=P["GREEN"], rx=12)
    c.text(159, 98, "ساختار ارگانیک (اندام‌وار)", size=11, fill=P["GREEN"])
    c.text(159, 122, "• وظایف انعطاف‌پذیر و بازتعریف پیوسته در تیم", size=9.1, fill=P["INK"], weight="normal")
    c.text(159, 144, "• رسمیت اندک و اتکا به تعامل غیررسمی", size=9.1, fill=P["INK"], weight="normal")
    c.text(159, 166, "• عدم تمرکز اختیار و ارتباطات افقی/شبکه‌ای", size=9.1, fill=P["INK"], weight="normal")
    c.text(159, 188, "• مناسب محیط پویا و فناوری پیوسته یا سفارشی", size=9.1, fill=P["GREEN"])

    cw_p = [76, 114, 116]
    perrow_rows = [
        ["استثنا کم", "فناوری عادی (رویه)", "فناوری هنری (صنعتگر)"],
        ["استثنا زیاد", "فناوری مهندسی (محاسبه)", "فناوری غیرعادی (پژوهش)"],
    ]
    c.table(22, 224, sum(cw_p), 44, perrow_rows, cw_p, header=["پرو", "راه‌حل تحلیل‌پذیر", "قضاوت تجربی"], font_size=8.2)

    c.rect(338, 224, 240, 172, fill=P["CARD"], stroke=P["GOLD"], sw=1.5, rx=12)
    c.text(458, 246, "فناوری و وابستگی تامپسون", size=10.8, fill=P["GOLD"])
    c.text(458, 270, "۱. واسطه‌ای (شعب بانک) ← تجمیعی", size=9, fill=P["INK"], weight="normal")
    c.text(458, 290, "هماهنگی با قواعد و استاندارد مشترک", size=8.3, fill=P["MUTED"], weight="normal")
    c.text(458, 314, "۲. زنجیره‌ای (خط مونتاژ) ← ترتیبی", size=9, fill=P["INK"], weight="normal")
    c.text(458, 334, "هماهنگی با برنامه‌ریزی و زمان‌بندی", size=8.3, fill=P["MUTED"], weight="normal")
    c.text(458, 358, "۳. فشرده (جراحی/فیلم) ← متقابل", size=9, fill=P["INK"], weight="normal")
    c.text(458, 378, "هماهنگی با تنظیم متقابل و نزدیکی مکانی", size=8.3, fill=P["RED"])

    c.text(300, 418, "اصل گالبریت: افزایش پیچیدگی یا با منابع ذخیره (کاهش نیاز تبادل) یا با روابط جانبی (افزایش ظرفیت) مهار می‌شود", size=8.5, fill=P["INK"])
    save_svg("mgmt-14-tech-struct.svg", c.render())

    # 5. mgmt-15-needs-map.svg: Motivation Content Theories Alignment
    c = Canvas(
        "هم‌ترازی نظریه‌های محتوایی انگیزش",
        "انطباق موازی سطوح نیازهای آبراهام مزلو با مدل ERG آلدرفر، عوامل بهداشتی و انگیزانندهٔ هرزبرگ، و نیازهای سه‌گانهٔ مک‌کللند.",
        h=446,
    )
    c.header("هم‌ترازی چهار نظریهٔ محتوایی انگیزش", "هر چهار الگو بر «چیستی» عامل محرک درونی تمرکز دارند؛ تفاوت آن‌ها در سطح‌بندی و هم‌زمانی نیازهاست")
    cw_c = [118, 134, 154, 154]
    crows = [
        ["۵. خودشکوفایی", "نیازهای رشد (Growth)", "انگیزاننده (پيشرفت/مسئولیت)", "نیاز به توفیق / موفقیت (nAch)"],
        ["۴. احترام (درونی/بیرونی)", "رشد (درونی) / ارتباط (بیرونی)", "انگیزاننده (قدردانی/منزلت)", "نیاز به قدرت (nPow)"],
        ["۳. تعلق و روابط اجتماعی", "نیازهای ارتباط (Relatedness)", "بهداشتی (همکار/سرپرست)", "نیاز به پیوندجویی (nAff)"],
        ["۲. ایمنی و امنیت شغلی", "نیازهای وجودی (Existence)", "بهداشتی (امنیت/خط‌مشی)", "— (پیش‌شرط ثبات)"],
        ["۱. فیزیولوژیک (معاش)", "نیازهای وجودی (Existence)", "بهداشتی (حقوق و شرایط محیط)", "— (تأمین پایه)"],
    ]
    c.table(20, 78, sum(cw_c), 38, crows, cw_c, header=["هرم مزلو (پنج‌سطحی)", "آلدرفر (هم‌زمان ERG)", "دوعاملی هرزبرگ", "سه‌نیازی مک‌کللند"], font_size=8.2)
    c.rect(20, 354, 560, 62, fill=P["SOFT_Y"], stroke=P["GOLD"], rx=10)
    c.text(300, 376, "تفاوت کلیدی کنکوری: آلدرفر خلاف مزلو معتقد به فعال‌شدن هم‌زمان نیازها و قانون «ناکامی و بازگشت» است.", size=9.2, fill=P["INK"])
    c.text(300, 398, "هرزبرگ: اصلاح عوامل بهداشتی فقط «نارضایتی» را رفع می‌کند اما برای «رضایت و انگیزش» به انگیزاننده‌ها نیاز است.", size=9, fill=P["RED"])
    save_svg("mgmt-15-needs-map.svg", c.render())

    # 6. mgmt-15-process-vroom.svg: Process Motivation (Vroom, Equity, Hackman-Oldham)
    c = Canvas(
        "الگوی انتظار وروم، برابری آدامز و طراحی شغل",
        "فرآیند سه‌حلقه‌ای انگیزش در نظریهٔ انتظار ویکتور وروم، سه حالت قضاوت نسبت آورده و ستاده در نظریهٔ آدامز، و فرمول MPS.",
        h=446,
    )
    c.header("نظریه‌های فرایندی انگیزش و امتیاز توان انگیزشی شغل", "فرآیندگارها بر «چگونگی» انتخاب رفتار و محاسبهٔ ذهنی تلاش، پاداش و عدالت تمرکز می‌کنند")
    c.rect(24, 74, 552, 114, fill=P["CARD"], stroke=P["PURPLE"], sw=1.4, rx=12)
    c.text(300, 94, "رابطهٔ ضربی انتظار ویکتور وروم:  نیروی انگیزش = انتظار (E) × ابزارمندی (I) × ارزش (V)", size=10.6, fill=P["PURPLE"])
    vboxes = [
        ("تلاش فردی", "کوشش و انرژی مصرفی", P["SOFT_P"], P["PURPLE"], 452),
        ("عملکرد شغلی", "تحقق استاندارد کار", P["SOFT_G"], P["GREEN"], 244),
        ("پاداش سازمانی", "مزد، ارتقا، قدردانی", P["SOFT_Y"], P["GOLD"], 36),
    ]
    for title, sub, bg, st, x in vboxes:
        c.box_label(x, 108, 112, 48, title, sub, fill=bg, stroke=st, tsize=10.2, ssize=8.2)
    c.line(450, 132, 358, 132, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.line(242, 132, 150, 132, stroke=P["GREEN"], sw=2, marker_end="arrG")
    c.text(404, 120, "انتظار E", size=9.2, fill=P["PURPLE"])
    c.text(196, 120, "ابزارمندی I", size=9.2, fill=P["GREEN"])
    c.text(92, 172, "ارزش پاداش نزد فرد (V)", size=9.2, fill=P["GOLD"])
    c.text(390, 172, "صفر بودن هر یک از سه عامل انگیزش را صفر می‌کند", size=9, fill=P["RED"])

    c.rect(24, 204, 268, 202, fill=P["SOFT_G"], stroke=P["GREEN"], rx=12)
    c.text(158, 226, "نظریهٔ برابری استیسی آدامز", size=11, fill=P["GREEN"])
    c.text(158, 250, "مقایسهٔ (ستاده/داده خود) با (ستاده/داده مرجع)", size=9.2, fill=P["INK"])
    c.text(158, 276, "۱. کم‌دریافتی ← خشم و کاهش تلاش یا دزدی", size=9, fill=P["INK"], weight="normal")
    c.text(158, 298, "۲. بیش‌دریافتی ← احساس گناه و افزایش کیفیت", size=9, fill=P["INK"], weight="normal")
    c.text(158, 320, "۳. عدالت سازمانی سه‌بعدی:", size=9.6, fill=P["GREEN"])
    c.text(158, 342, "• توزیعی (انصاف نتیجهٔ مزد و ترفیع)", size=8.8, fill=P["INK"], weight="normal")
    c.text(158, 362, "• رویه‌ای (انصاف فرایند و حق اعتراض)", size=8.8, fill=P["INK"], weight="normal")
    c.text(158, 382, "• مراوده‌ای (تکریم و توضیح صادقانه)", size=8.8, fill=P["INK"], weight="normal")

    c.rect(308, 204, 268, 202, fill=P["SOFT_P"], stroke=P["PURPLE"], rx=12)
    c.text(442, 226, "طراحی شغل هاکمن و اولدهام (MPS)", size=11, fill=P["PURPLE"])
    c.text(442, 252, "MPS = [(V + I + S) / 3] * A * F", size=9.4, fill=P["PURPLE"], ltr=True)
    c.text(442, 280, "• سه بُعد نخست «معناداری کار» را می‌سازند", size=9, fill=P["INK"], weight="normal")
    c.text(442, 302, "• استقلال (A) ← حس مسئولیت در قبال نتیجه", size=9, fill=P["INK"], weight="normal")
    c.text(442, 324, "• بازخورد (F) ← آگاهی از نتیجهٔ واقعی کار", size=9, fill=P["INK"], weight="normal")
    c.text(442, 348, "مدل پورتر و لولر: عملکرد ← پاداش منصفانه ← رضایت", size=8.9, fill=P["GOLD"])
    c.text(442, 372, "(برخلاف روابط انسانی، رضایت پیامد عملکرد است!)", size=8.6, fill=P["RED"])
    save_svg("mgmt-15-process-vroom.svg", c.render())

    # 7. mgmt-16-blake-situational.svg: Blake-Mouton Grid (Plot) + Hersey-Blanchard Readiness
    c = Canvas(
        "شبکهٔ مدیریت بلیک و موتون و مدل رهبری وضعی هرسی و بلانچارد",
        "نمودار دوبعدی شبکهٔ مدیریت بلیک و موتون (نمره ۱ تا ۹ توجه به تولید و افراد) همراه با انطباق چهار سطح آمادگی پیروان.",
        h=446,
    )
    c.header("شبکهٔ مدیریت بلیک و موتون و رهبری وضعی هرسی و بلانچارد", "موقعیت تیمی (۹،۹) بالاترین توجه هم‌زمان به تولید و افراد است؛ رهبر وضعی سبک را با آمادگی پیرو تنظیم می‌کند")
    c.rect(20, 76, 300, 314, fill=P["CARD"], stroke=P["GRID"], rx=12)
    pl = Plot(c, 0, 10, 0, 10, left=60, right=304, top=108, bottom=338)
    pl.draw_axes(xticks=[1, 5, 9], yticks=[1, 5, 9], xlabel="توجه به تولید", ylabel="توجه به افراد")
    c.line(pl.px(1), pl.py(5), pl.px(9), pl.py(5), stroke=P["GRID"], sw=1.2, dash="4 3")
    c.line(pl.px(5), pl.py(1), pl.px(5), pl.py(9), stroke=P["GRID"], sw=1.2, dash="4 3")
    pts = [
        (1, 1, P["RED"], "(۱،۱) بی‌تفاوت", 28, -14),
        (9, 1, P["GOLD"], "(۹،۱) اقتدارگرا", -30, -14),
        (1, 9, P["GREEN"], "(۱،۹) باشگاهی", 28, 14),
        (5, 5, P["MUTED"], "(۵،۵) میانه‌رو", 0, -14),
        (9, 9, P["PURPLE"], "(۹،۹) تیمی", -24, 14),
    ]
    for gx, gy, col, lbl, dx, dy in pts:
        pl.dot(gx, gy, label=lbl, dx=dx, dy=dy, color=col, r=5.5)

    c.rect(328, 76, 250, 314, fill=P["CARD"], stroke=P["GRID"], rx=12)
    c.text(453, 98, "مدل رهبری وضعی هرسی و بلانچارد", size=10.8, fill=P["PURPLE"])
    c.text(453, 118, "تنظیم رفتار وظیفه‌ای و رابطه‌ای با آمادگی پیرو", size=8.6, fill=P["MUTED"], weight="normal")
    hb_cards = [
        ("R1: ناتوان و بی‌میل ← S1 آمرانه", "وظیفهٔ زیاد + رابطهٔ کم (هدایت دقیق)", "#fdf1f1", P["RED"], 132),
        ("R2: ناتوان ولی مشتاق ← S2 اقناعی", "وظیفهٔ زیاد + رابطهٔ زیاد (آموزش و حمایت)", P["SOFT_Y"], P["GOLD"], 194),
        ("R3: توانا ولی مردد ← S3 مشارکتی", "وظیفهٔ کم + رابطهٔ زیاد (تصمیم مشترک)", P["SOFT_G"], P["GREEN"], 256),
        ("R4: توانا و مایل و مطمئن ← S4 تفویضی", "وظیفهٔ کم + رابطهٔ کم (واگذاری اختیار)", P["SOFT_P"], P["PURPLE"], 318),
    ]
    for t, s, bg, st, y in hb_cards:
        c.box_label(340, y, 226, 50, t, s, fill=bg, stroke=st, tsize=9.4, ssize=8.2)
    c.text(300, 412, "الگوی اقتضایی فیدلر: امتیاز پایین LPC (وظیفه‌مدار) در شرایط بسیار مساعد و بسیار نامساعد بهتر است", size=8.6, fill=P["INK"])
    save_svg("mgmt-16-blake-situational.svg", c.render())

    # 8. mgmt-16-group-conflict.svg: Tuckman 5 Stages + Thomas-Kilmann 2x2 Conflict
    c = Canvas(
        "مراحل رشد گروه تاکمن و سبک‌های مدیریت تعارض توماس-کیلمن",
        "چرخهٔ پنج‌مرحله‌ای رشد گروه از شکل‌گیری تا خاتمه در کنار جدول دو‌بُعدی پنج سبک برخورد با تعارض.",
        h=446,
    )
    c.header("پنج مرحلهٔ رشد گروه (تاکمن) و مدیریت تعارض (توماس-کیلمن)", "در تعادل نقطه‌ای گریشک، گروه‌های موقت درست در نیمهٔ زمان موجود با بحران حرکت به فاز دوم می‌روند")
    t_stages = [
        ("۱. شکل‌گیری", "آشنایی و ابهام", 468, P["SOFT_P"], P["PURPLE"]),
        ("۲. تلاطم/تعارض", "نزاع نقش و قدرت", 358, "#fdf1f1", P["RED"]),
        ("۳. هنجارسازی", "قواعد و انسجام", 248, P["SOFT_G"], P["GREEN"]),
        ("۴. عملکرد", "کارآیی و تحویل", 138, P["SOFT_Y"], P["GOLD"]),
        ("۵. خاتمه", "جدایی (جنسن)", 28, P["SOFT_P"], P["PURPLE"]),
    ]
    for t, s, x, bg, st in t_stages:
        c.box_label(x, 82, 102, 54, t, s, fill=bg, stroke=st, tsize=9.6, ssize=8.1)
    for x1, x2 in [(466, 462), (356, 352), (246, 242), (136, 132)]:
        c.line(x1, 109, x2, 109, stroke=P["PURPLE"], sw=1.8, marker_end="arrP")

    c.rect(28, 154, 544, 246, fill=P["CARD"], stroke=P["GRID"], rx=12)
    c.text(300, 174, "پنج سبک مدیریت تعارض توماس و کیلمن (قاطعیت در پیگیری خود × همکاری با طرف مقابل)", size=10.4, fill=P["PURPLE"])
    tk_boxes = [
        ("رقابت (برد - باخت)", "قاطعیت بالا + همکاری پایین", "تصمیم فوری در بحران و دفاع از حق", "#fdf1f1", P["RED"], 312, 192),
        ("همکاری / تلفیق (برد - برد)", "قاطعیت بالا + همکاری بالا", "ادغام بینش‌ها و کشف منافع مشترک", P["SOFT_G"], P["GREEN"], 44, 192),
        ("اجتناب / کناره‌گیری", "قاطعیت پایین + همکاری پایین", "موضوع کم‌اهمیت یا نیاز به آرامش", P["SOFT_Y"], P["GOLD"], 312, 314),
        ("سازگاری / گذشت", "قاطعیت پایین + همکاری بالا", "حفظ رابطه و اشتباه پذیرفته‌شده", P["SOFT_P"], P["PURPLE"], 44, 314),
    ]
    for title, s1, s2, bg, st, x, y in tk_boxes:
        c.rect(x, y, 224, 68, fill=bg, stroke=st, sw=1.4, rx=10)
        c.text(x + 112, y + 20, title, size=10.4, fill=st)
        c.text(x + 112, y + 39, s1, size=8.6, fill=P["INK"], weight="normal")
        c.text(x + 112, y + 56, s2, size=8.1, fill=P["MUTED"], weight="normal")
    c.rect(206, 265, 188, 42, fill=P["BG"], stroke=P["GOLD"], sw=1.8, rx=10)
    c.text(300, 282, "مصالحه / سازش (میانهٔ دو محور)", size=9.6, fill=P["GOLD"])
    c.text(300, 298, "گذشت متقابل برای رسیدن به سهم میانی", size=8.2, fill=P["INK"], weight="normal")
    c.text(300, 420, "در تفکر گروهی (جانیس): توهم اتفاق‌نظر و خودسانسوری، ارزیابی واقعی بدیل‌ها را از بین می‌برد", size=8.6, fill=P["INK"])
    save_svg("mgmt-16-group-conflict.svg", c.render())

    # 9. mgmt-17-strategy-portfolio.svg: BCG Portfolio + Miles & Snow / SWOT
    c = Canvas(
        "ماتریس پرتفوی BCG و استراتژی‌های مایلز و اسنو",
        "ساختار چهارخانهٔ ماتریس رشد و سهم بازار BCG (ستاره، علامت سؤال، گاو شیرده، سگ) در کنار استراتژی‌های چهارگانهٔ مایلز و اسنو.",
        h=446,
    )
    c.header("ماتریس پرتفوی BCG، تحلیل SWOT و راهبردهای مایلز و اسنو", "پیوند شرایط محیطی و توان درونی با تخصیص نقدینگی واحدهای کسب‌وکار و انتخاب آرایش ساختار")
    c.rect(24, 78, 316, 264, fill=P["CARD"], stroke=P["PURPLE"], rx=12)
    c.text(182, 98, "ماتریس گروه مشاورهٔ بوستون (BCG)", size=10.8, fill=P["PURPLE"])
    cells = [
        (184, 114, 146, 102, "ستاره‌ها (Stars)", "رشد بالا + سهم بالا", "حفظ و توسعهٔ پیشتازی", P["SOFT_G"], P["GREEN"]),
        (34, 114, 146, 102, "علامت سؤال (؟)", "رشد بالا + سهم پایین", "تبدیل به ستاره یا حذف", P["SOFT_Y"], P["GOLD"]),
        (184, 224, 146, 102, "گاوهای شیرده", "رشد پایین + سهم بالا", "تغذیهٔ نقدی بقیهٔ واحدها", P["SOFT_P"], P["PURPLE"]),
        (34, 224, 146, 102, "سگ‌ها (Dogs)", "رشد پایین + سهم پایین", "کاهش هزینه یا واگذاری", "#fdf1f1", P["RED"]),
    ]
    for x, y, w, h, title, l1, l2, bg, st in cells:
        c.rect(x, y, w, h, fill=bg, stroke=st, sw=1.4, rx=10)
        c.text(x + w / 2, y + 26, title, size=10.4, fill=st)
        c.text(x + w / 2, y + 52, l1, size=8.6, fill=P["INK"], weight="normal")
        c.text(x + w / 2, y + 74, l2, size=8.2, fill=P["MUTED"], weight="normal")

    c.rect(352, 78, 224, 264, fill=P["CARD"], stroke=P["GREEN"], rx=12)
    c.text(464, 98, "راهبردهای مایلز و اسنو", size=10.8, fill=P["GREEN"])
    ms = [
        ("تدافعی (Defender)", "حفظ قلمرو باثبات، کارایی و کنترل شدید", P["PURPLE"]),
        ("آینده‌نگر (Prospector)", "نوآوری، تحقیق و ساختار ارگانیک", P["GREEN"]),
        ("تحلیلگر (Analyzer)", "ترکیب هستهٔ باثبات با ورود گزینشی", P["GOLD"]),
        ("واکنشی (Reactor)", "بی‌برنامه‌گی و ناسازگاری با محیط", P["RED"]),
    ]
    for idx, (t, d, col) in enumerate(ms):
        yy = 128 + idx * 54
        c.text(464, yy, t, size=9.6, fill=col)
        c.text(464, yy + 18, d, size=8.2, fill=P["INK"], weight="normal")

    c.rect(24, 356, 552, 48, fill=P["SOFT_Y"], stroke=P["GOLD"], rx=10)
    c.text(300, 376, "ماتریس SWOT: عوامل داخلی (قوت S / ضعف W) × عوامل بیرونی (فرصت O / تهدید T)", size=9.4, fill=P["INK"])
    c.text(300, 394, "زمان مورد انتظار پرت: tₑ = (O + 4M + P) / 6   |   آنسوف: نفوذ بازار، توسعه بازار، توسعه محصول، تنوع", size=8.6, fill=P["GOLD"])
    save_svg("mgmt-17-strategy-portfolio.svg", c.render())

    # 10. mgmt-17-control-decision.svg: Control Timing Loop + Rowe Decision Styles
    c = Canvas(
        "چرخهٔ کنترل سه‌زمانی و سبک‌های تصمیم‌گیری",
        "انواع کنترل پیش‌نگر، هم‌زمان و بازخوردی در فرایند تبدیل همراه با ماتریس چهار سبک تصمیم‌گیری رو و بولگاریدس.",
        h=446,
    )
    c.header("سه زمان مداخلهٔ کنترل و سبک‌های تصمیم‌گیری مدیران", "کنترل پیش‌نگر پیش از شروع خطا، کنترل هم‌زمان حین اجرا و بازخورد پس از تولید انجام می‌شود")
    c.rect(24, 74, 552, 118, fill=P["CARD"], stroke=P["GREEN"], rx=12)
    cboxes = [
        ("کنترل پیش‌نگر (ورودی)", "غربال کیفیت پیش از آغاز کار", P["SOFT_P"], P["PURPLE"], 438),
        ("کنترل هم‌زمان (فرایند)", "پایش لحظه‌ای و توقف خطا", P["SOFT_G"], P["GREEN"], 240),
        ("کنترل بازخوردی (ستاده)", "سنجش محصول و اصلاح آینده", P["SOFT_Y"], P["GOLD"], 42),
    ]
    for title, sub, bg, st, x in cboxes:
        c.box_label(x, 88, 124, 54, title, sub, fill=bg, stroke=st, tsize=9.8, ssize=8.1)
    c.line(436, 115, 366, 115, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.line(238, 115, 168, 115, stroke=P["GREEN"], sw=2, marker_end="arrG")
    c.text(300, 162, "کاربرد گزارش نزد سایمونز: تشخیصی (سنجش انحراف از هدف) در برابر تعاملی (آزمون مفروضات راهبردی)", size=9, fill=P["INK"])
    c.text(300, 180, "کنترل‌های اوچی: بازاری (قیمت) ← دیوان‌سالارانه (قانون) ← قبیله‌ای (ارزش مشترک و فرهنگ)", size=8.6, fill=P["MUTED"], weight="normal")

    c.rect(24, 206, 552, 198, fill=P["CARD"], stroke=P["PURPLE"], rx=12)
    c.text(300, 226, "سبک‌های چهارگانهٔ تصمیم‌گیری (آلن رو) بر اساس تحمل ابهام و جهت‌گیری فکری", size=10.6, fill=P["PURPLE"])
    dcards = [
        (306, 242, 252, 70, "تحلیلی (تحمل بالا + وظیفه)", "اطلاعات کامل و راه‌حل دقیق فنی می‌طلبد", P["SOFT_P"], P["PURPLE"]),
        (42, 242, 252, 70, "مفهومی (تحمل بالا + روابط)", "کل‌نگر، آینده‌نگر و پیگیر راه‌حل‌های خلاقانه", P["SOFT_G"], P["GREEN"]),
        (306, 322, 252, 70, "آمرانه (تحمل پایین + وظیفه)", "منطقی و سریع؛ تصمیم فوری با چند شاخص محدود", P["SOFT_Y"], P["GOLD"]),
        (42, 322, 252, 70, "رفتاری (تحمل پایین + روابط)", "توجه به احساس کارکنان و جلب پذیرش جمعی", "#fdf1f1", P["RED"]),
    ]
    for x, y, w, h, t, s, bg, st in dcards:
        c.box_label(x, y, w, h, t, s, fill=bg, stroke=st, tsize=9.8, ssize=8.4)
    c.text(300, 420, "الگوهای تصمیم: عقلایی (بیشینه‌سازی) ← محدود سایمون (حد کفایت) ← تدریجی لیندبلوم ← سطل زباله", size=8.6, fill=P["INK"])
    save_svg("mgmt-17-control-decision.svg", c.render())

    # 11. mgmt-17-cvf-bsc.svg: Quinn CVF Quadrants + Kaplan-Norton BSC Causal Map
    c = Canvas(
        "چارچوب ارزش‌های رقابتی و نقشهٔ راهبرد کارت امتیازی متوازن",
        "چهار ربع چارچوب ارزش‌های رقابتی کوئین و رورباخ همراه با پیوند علّی چهار منظر کارت امتیازی متوازن کاپلان و نورتون.",
        h=446,
    )
    c.header("چارچوب ارزش‌های رقابتی (کوئین) و کارت امتیازی متوازن (BSC)", "دو محور درونی/بیرونی و انعطاف/کنترل چهار الگوی اثربخشی و چهار نوع فرهنگ سازمانی را می‌سازند")
    c.rect(310, 76, 266, 324, fill=P["CARD"], stroke=P["GRID"], rx=12)
    c.text(443, 98, "چهار خانهٔ ارزش‌های رقابتی", size=10.8, fill=P["PURPLE"])
    qcards = [
        (446, 114, 120, 124, "روابط انسانی", "فرهنگ قبیله‌ای", "درون + انعطاف", "انسجام و رشد افراد", P["SOFT_G"], P["GREEN"]),
        (320, 114, 120, 124, "سیستم باز", "فرهنگ ادهوکراسی", "بیرون + انعطاف", "نوآوری و جذب منبع", P["SOFT_Y"], P["GOLD"]),
        (446, 248, 120, 124, "فرایند داخلی", "فرهنگ سلسله‌مراتبی", "درون + کنترل", "ثبات و گردش داده", P["SOFT_P"], P["PURPLE"]),
        (320, 248, 120, 124, "هدف عقلایی", "فرهنگ بازار", "بیرون + کنترل", "بهره‌وری و تحقق هدف", "#fdf1f1", P["RED"]),
    ]
    for x, y, w, h, t, l1, l2, l3, bg, st in qcards:
        c.rect(x, y, w, h, fill=bg, stroke=st, sw=1.4, rx=10)
        c.text(x + w / 2, y + 22, t, size=10, fill=st)
        c.text(x + w / 2, y + 48, l1, size=8.6, fill=st)
        c.text(x + w / 2, y + 70, l2, size=8.5, fill=P["INK"], weight="normal")
        c.text(x + w / 2, y + 92, l3, size=8.3, fill=P["MUTED"], weight="normal")
    c.text(443, 388, "رویکرد ذی‌نفعان راهبردی: بقا به رضایت گروه‌های صاحب نفوذ وابسته است", size=8.2, fill=P["MUTED"], weight="normal")

    c.rect(22, 76, 274, 324, fill=P["CARD"], stroke=P["GREEN"], rx=12)
    c.text(159, 98, "نقشهٔ راهبرد کاپلان و نورتون (BSC)", size=10.8, fill=P["GREEN"])
    bsc = [
        ("۴. منظر مالی", "حاشیهٔ سود، بازده سرمایه، ارزش افزوده", P["SOFT_Y"], P["GOLD"], 116),
        ("۳. منظر مشتری", "وفاداری، سهم بازار، رضایت از تحویل", P["SOFT_G"], P["GREEN"], 186),
        ("۲. منظر فرایندهای داخلی", "زمان چرخه، کاهش ضایعات و نوآوری", P["SOFT_P"], P["PURPLE"], 256),
        ("۱. یادگیری و رشد (زیرساخت)", "مهارت کارکنان، سامانه‌ها و فرهنگ", P["SOFT_P"], P["PURPLE"], 326),
    ]
    for t, s, bg, st, y in bsc:
        c.box_label(38, y, 242, 50, t, s, fill=bg, stroke=st, tsize=9.8, ssize=8.1)
    for y_bot in (326, 256, 186):
        c.line(159, y_bot, 159, y_bot - 20, stroke=P["GREEN"], sw=2, marker_end="arrG")
    c.text(300, 420, "در نقشهٔ راهبرد هر هدف پایه با «رابطهٔ علّی» (نه صرفاً توالی زمانی) به نتیجهٔ مالی بالا متصل است", size=8.6, fill=P["INK"])
    save_svg("mgmt-17-cvf-bsc.svg", c.render())

    # 12. mgmt-18-comm-networks.svg: 5 Official Networks + Performance Comparison Table
    c = Canvas(
        "پنج شبکهٔ ارتباطی رسمی و مقایسهٔ شاخص‌های عملکرد",
        "نمودار توپولوژی پنج شبکهٔ ارتباطی چرخ، زنجیره، ایگرگ، دایره و همه‌جانبه همراه با جدول مقایسهٔ سرعت، دقت، بروز رهبر و رضایت.",
        h=446,
    )
    c.header("پنج شبکهٔ ارتباطی رسمی و مقایسهٔ کارایی آن‌ها", "شمار کانال‌های ممکن ارتباط میان n فرد برابر n(n − 1)/2 است؛ انتخاب شبکه میان سرعت و رضایت موازنه می‌سازد")
    c.rect(22, 74, 556, 146, fill=P["CARD"], stroke=P["GRID"], rx=12)
    net_x = [500, 396, 292, 188, 84]
    net_names = ["۱. چرخ / ستاره", "۲. زنجیره", "۳. شبکهٔ Y", "۴. دایره", "۵. همه‌جانبه"]
    for cx, nm in zip(net_x, net_names):
        c.text(cx, 94, nm, size=9.4, fill=P["PURPLE"])

    w_pts = [(500, 152), (500, 118), (528, 152), (500, 186), (472, 152)]
    for px, py in w_pts[1:]:
        c.line(w_pts[0][0], w_pts[0][1], px, py, stroke=P["PURPLE"], sw=1.8)
    for idx, (px, py) in enumerate(w_pts):
        c.circle(px, py, 6, fill=P["PURPLE"] if idx == 0 else P["SOFT_P"], stroke=P["PURPLE"], sw=1.5)

    ch_pts = [(364, 152), (380, 152), (396, 152), (412, 152), (428, 152)]
    for i in range(4):
        c.line(ch_pts[i][0], ch_pts[i][1], ch_pts[i + 1][0], ch_pts[i + 1][1], stroke=P["GREEN"], sw=1.8)
    for idx, (px, py) in enumerate(ch_pts):
        c.circle(px, py, 5.5, fill=P["GREEN"] if idx == 2 else P["SOFT_G"], stroke=P["GREEN"], sw=1.5)

    y_pts = [(292, 146), (272, 120), (312, 120), (292, 170), (292, 192)]
    for a, b in [(0, 1), (0, 2), (0, 3), (3, 4)]:
        c.line(y_pts[a][0], y_pts[a][1], y_pts[b][0], y_pts[b][1], stroke=P["GOLD"], sw=1.8)
    for idx, (px, py) in enumerate(y_pts):
        c.circle(px, py, 5.5, fill=P["GOLD"] if idx == 0 else P["SOFT_Y"], stroke=P["GOLD"], sw=1.5)

    ci_pts = [(188, 120), (216, 140), (206, 176), (170, 176), (160, 140)]
    for i in range(5):
        a, b = ci_pts[i], ci_pts[(i + 1) % 5]
        c.line(a[0], a[1], b[0], b[1], stroke=P["PURPLE"], sw=1.6)
    for px, py in ci_pts:
        c.circle(px, py, 5.5, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.5)

    ac_pts = [(84, 120), (112, 140), (102, 176), (66, 176), (56, 140)]
    for i in range(5):
        for j in range(i + 1, 5):
            c.line(ac_pts[i][0], ac_pts[i][1], ac_pts[j][0], ac_pts[j][1], stroke=P["GREEN"], sw=1.3)
    for px, py in ac_pts:
        c.circle(px, py, 5.5, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.5)
    c.text(300, 210, "نقاط رنگی = موقعیت رهبر؛ در چرخ همهٔ پیام‌ها از مرکز می‌گذرد، ولی در مسائل پیچیده مرکز دچار اضافه‌بار می‌شود", size=8.4, fill=P["MUTED"], weight="normal")

    cw_n = [110, 118, 108, 108, 112]
    nrows = [
        ["چرخ (ستاره)", "بسیار سریع", "بالا (در کار ساده)", "بسیار زیاد (مرکز)", "پایین"],
        ["زنجیره / Y", "متوسط", "متوسط", "زیاد / بسیار زیاد", "متوسط"],
        ["دایره", "آهسته", "متوسط", "هیچ", "متوسط رو به بالا"],
        ["همه‌جانبه (باز)", "سریع (پیچیده)", "بالا (پیچیده)", "هیچ", "بسیار بالا"],
    ]
    c.table(22, 234, sum(cw_n), 38, nrows, cw_n, header=["شبکه", "سرعت", "دقت", "ظهور رهبر", "رضایت اعضا"], font_size=8.4)
    save_svg("mgmt-18-comm-networks.svg", c.render())

    # 13. mgmt-18-seci-learning.svg: Nonaka-Takeuchi SECI Spiral & Ba + Argyris Learning Loops
    c = Canvas(
        "مارپیچ خلق دانش نوناکا و سطوح یادگیری سازمانی آرگریس",
        "چهار فرایند تبدیل دانش ضمنی و صریح همراه با فضاهای بَا در الگوی نوناکا و تاکه‌اوچی و تفاوت یادگیری تک‌حلقه‌ای و دوحلقه‌ای و سه‌حلقه‌ای.",
        h=446,
    )
    c.header("مارپیچ دانش نوناکا (SECI) و حلقه‌های یادگیری آرگریس", "تمایز هر تبدیل با تعیین نوع دانش مبدأ و مقصد (ضمنی یا صریح) و فضای سازگار خلق دانش روشن می‌شود")
    c.rect(308, 76, 268, 286, fill=P["CARD"], stroke=P["PURPLE"], rx=12)
    c.text(442, 96, "مدل تبدیل دانش نوناکا و تاکه‌اوچی (SECI)", size=10.4, fill=P["PURPLE"])
    seci = [
        (446, 114, 118, 104, "۱. اجتماعی‌شدن", "ضمنی به ضمنی", "فضای منشأ (اشتراک تجربه)", "مشاهده و کارآموزی", P["SOFT_P"], P["PURPLE"]),
        (320, 114, 118, 104, "۲. برونی‌سازی", "ضمنی به صریح", "فضای تعامل (گفت‌وگو)", "مستندسازی مهارت", P["SOFT_Y"], P["GOLD"]),
        (320, 238, 118, 104, "۳. ترکیب", "صریح به صریح", "فضای مجازی (اسناد)", "ادغام گزارش و قواعد", P["SOFT_G"], P["GREEN"]),
        (446, 238, 118, 104, "۴. درونی‌سازی", "صریح به ضمنی", "فضای تمرین و ممارست", "تبدیل متن به مهارت", P["SOFT_P"], P["PURPLE"]),
    ]
    for x, y, w, h, t, l1, l2, l3, bg, st in seci:
        c.rect(x, y, w, h, fill=bg, stroke=st, sw=1.4, rx=10)
        c.text(x + w / 2, y + 20, t, size=9.6, fill=st)
        c.text(x + w / 2, y + 40, l1, size=8.5, fill=P["INK"])
        c.text(x + w / 2, y + 58, l2, size=8.1, fill=st, weight="normal")
        c.text(x + w / 2, y + 76, l3, size=7.7, fill=P["MUTED"], weight="normal")
    c.line(446, 166, 438, 166, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.line(379, 218, 379, 238, stroke=P["GOLD"], sw=2, marker_end="arrY")
    c.line(438, 290, 446, 290, stroke=P["GREEN"], sw=2, marker_end="arrG")
    c.line(505, 238, 505, 218, stroke=P["PURPLE"], sw=2, marker_end="arrP")

    c.rect(22, 76, 274, 286, fill=P["CARD"], stroke=P["GREEN"], rx=12)
    c.text(159, 96, "حلقه‌های یادگیری آرگریس و ظرفیت جذب", size=10.4, fill=P["GREEN"])
    loops = [
        ("تک‌حلقه‌ای (انطباقی)", "اصلاح عمل در چارچوب معیار و هدف ثابت", P["SOFT_P"], P["PURPLE"], 114),
        ("دوحلقه‌ای (زایشی)", "بازنگری در خودِ مفروضات و معیار حاکم", P["SOFT_Y"], P["GOLD"], 172),
        ("سه‌حلقه‌ای (دوترو)", "یادگیری دربارهٔ خود فرایند یادگیری سازمان", P["SOFT_G"], P["GREEN"], 230),
    ]
    for t, s, bg, st, y in loops:
        c.box_label(36, y, 246, 48, t, s, fill=bg, stroke=st, tsize=9.6, ssize=8.1)
    c.rect(36, 290, 246, 60, fill=P["BG"], stroke=P["GRID"], rx=8)
    c.text(159, 310, "ظرفیت جذب (کوهن و لوینتال):", size=9.4, fill=P["PURPLE"])
    c.text(159, 332, "۱. تشخیص ارزش بیرون  ۲. هضم  ۳. کاربرد در عمل", size=8.3, fill=P["INK"], weight="normal")

    c.rect(22, 376, 554, 34, fill=P["SOFT_G"], stroke=P["GREEN"], rx=8)
    c.text(300, 397, "پنج انضباط سنگه: تسلط شخصی، الگوهای ذهنی، آرمان مشترک، یادگیری تیمی و محور پنجم «تفکر سیستمی»", size=8.8, fill=P["INK"])
    save_svg("mgmt-18-seci-learning.svg", c.render())
