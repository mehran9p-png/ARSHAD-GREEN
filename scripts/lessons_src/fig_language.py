"""Educational RTL/LTR SVGs for Subject 0: زبان عمومی و تخصصی (English, LIDs 0, 1, 44-48)."""

SOFT_RED = "#fdf1f1"


def _footer(c, P, txt, y=432):
    assert len(txt) <= 72, f"Footer too long ({len(txt)}): {txt}"
    c.text(c.w / 2, y, txt, size=8.6, fill=P["MUTED"], weight="normal", rtl=True)


def fig_00_morphology(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "ریشه‌شناسی واژگان آکادمیک و الگوی هم‌آیی افعال با حروف اضافه",
        "ساختار پیشوند و ریشه و پسوند در واژگان ارشد همراه با جدول حروف اضافه و ساختارهای پرخطا",
        w=600,
        h=446,
    )
    c.header("ساخت‌واژهٔ علمی و حروف اضافهٔ هم‌آیی در تست واژگان", "تفکیک وندها و جهت رابطهٔ علت/منشأ در جملهٔ آزمون")

    # Top: Word Structure (Prefix + Root + Suffix)
    c.rect(18, 68, 564, 114, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=12)
    c.text(300, 86, "آناتومی واژه‌سازی علمی (ونوس و پرچ و آرمان اشراقی)", size=11.8, fill=P["PURPLE"], rtl=True)
    c.box_label(34, 96, 168, 78, "پیشوند (معنا / نفی)", "in-, ir-, dis-, non-\ncounter-, pre-, re-\nنمونه: ir-relevant", fill=SOFT_RED, stroke=P["RED"], tsize=11.0, ssize=8.6)
    c.box_label(216, 96, 168, 78, "ریشهٔ لاتین/یونانی", "cred (باور) • duc (هدایت)\nvert (گشتن) • spect (دید)\nin-contro-vert-ible", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.0, ssize=8.6)
    c.box_label(398, 96, 168, 78, "پسوند (تعیین نقش)", "-ive (صفت) • -tion (اسم)\n-ize (فعل) • -ly (قید)\nexhaustive ≠ exhausted", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.0, ssize=8.6)

    # Bottom table: Pure English column + Persian columns
    c.text(300, 198, "جدول حروف اضافه و جهت رابطهٔ علت و مفعول (منشأ، تقصیر و اولویت)", size=11.4, fill=P["INK"], rtl=True)
    c.table(
        18, 208, 564, 28,
        header=["ساختار انگلیسی", "نقش مفعول و حرف اضافه", "تفاوت با ترکیب مشابه در تست"],
        rows=[
            ["attribute A to B", "نسبت‌دادن معلول A به علت B", "derive from فقط منشأ مستقیم است"],
            ["blame A on B", "نکوهش مقصرِ پس از حرف اضافه", "focus on مفعول مستقیم وسط ندارد"],
            ["adhere to / in breach of", "پایبندی به قانون / نقض تعهد", "قید بین فعل و حرف اضافه (strictly)"],
            ["give A priority over B", "برتری مورد اول بر مورد پس از آن", "assign A to B تخصیص به گروه است"],
            ["compensate for a loss", "جبران زیان یا کاستی مالی", "alleviate بی‌حرف‌اضافه کاهش می‌دهد"],
        ],
        col_widths=[164, 194, 206],
        fills=[P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"]],
        font_size=8.6,
    )
    _footer(c, P, "کلید آزمون ۱۴۰۵ و ۱۴۰۳: وجود مفعول میان فعل و حرف اضافه را کنترل کنید")
    save_svg("lang-00-morphology-roots.svg", c.render())


def fig_00_collocations(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "نقشه خوشه‌های تخصصی واژگان مدیریت، مالی، سرمایه‌گذاری و حسابداری",
        "طبقه‌بندی چهارگانه واژگان تخصصی کنکور ارشد مدیریت مالی به تفکیک حوزه‌های بانکی و حسابداری",
        w=600,
        h=446,
    )
    c.header("خوشه‌های واژگان تخصصی زبان کنکور ارشد مدیریت مالی", "چارچوب مرجع اصطلاحات مالی، سرمایه‌گذاری، حسابداری و مدیریت")

    c.box_label(306, 72, 276, 162, "۱. مالی و بانکداری شرکتی", "leverage • working capital • liquidity\naccounts receivable • cash flow gap\nmaturity • service the debt • default\ndiscretionary cash • bond yield vs coupon", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=12.0, ssize=9.6)
    c.box_label(18, 72, 274, 162, "۲. سرمایه‌گذاری، بازار و ریسک", "portfolio diversification • volatility\nhedging • arbitrage • bull / bear rally\nunsecured loan • collateral • euphoria\nunderwrite • derivative • risk exposure", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=12.0, ssize=9.6)
    c.box_label(306, 248, 276, 162, "۳. حسابداری، حسابرسی و بودجه", "accrual vs cash basis • inventory turnover\naudit trail • discrepancies • reconcile\noverhead allocation • retained earnings\nflexible budget • variance • solvency", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=12.0, ssize=9.6)
    c.box_label(18, 248, 274, 162, "۴. مدیریت، راهبرد و رفتار سازمانی", "stakeholder vs shareholder • delegation\nperformance appraisal • staff turnover\naccountability • incentive • procurement\ncognitive skills • obsolete • disparity", fill=P["CARD"], stroke=P["GRID"], tsize=12.0, ssize=9.6)

    _footer(c, P, "هشدار: accounts = روایت؛ mature = سررسید؛ service = بازپرداخت بدهی")
    save_svg("lang-00-finance-collocations.svg", c.render())


def fig_01_reduction(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "الگوریتم کاهش بندهای موصولی و زمانی و عبارت‌های وصفی پس از ویرگول",
        "ساختارهای کوتاه‌شده بند موصولی معلوم و مجهول و عبارت‌های همراه پس از ویرگول در کلوز و گرامر",
        w=600,
        h=446,
    )
    c.header("کاهش بندهای موصولی و زمانی و سازه‌های پس از ویرگول", "تصمیم‌گیری بر پایهٔ فعل اصلی جمله، جهت معلوم/مجهول و پیوند بندها")

    # Top flow boxes (3 clean rules)
    c.box_label(398, 68, 184, 88, "۱. موصول کوتاه معلوم", "which / who + V\nحذف ضمیر موصولی و تبدیل\nفعل به صورت ing\nloans carrying lower rates", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.0, ssize=8.6)
    c.box_label(208, 68, 180, 88, "۲. موصول کوتاه مجهول", "which / that + be + p.p.\nحذف ضمیر و فعل کمکی\nباقیماندن قسمت سوم (p.p.)\ncontracts signed last May", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.0, ssize=8.6)
    c.box_label(18, 68, 180, 88, "۳. بند زمانی کوتاه‌شده", "while / when + S + be + V\nبا فاعل مشترک هر دو بند\nwhile reviewing the budget\nهشدار: فاعل معلق نشود!", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.0, ssize=8.6)

    # Bottom table: post-comma structures from recent Konkoor (1400-1405)
    c.text(300, 174, "ساخت‌های کلیدی پس از ویرگول و بندهای جداگانه در سؤالات کلوز ۱۳۹۵ تا ۱۴۰۵", size=11.4, fill=P["INK"], rtl=True)
    c.table(
        18, 184, 564, 30,
        header=["ساختار و نمونهٔ آزمونی", "کارکرد نحوی در جمله", "چرا رقیبان حذف می‌شوند؟"],
        rows=[
            [", drawing upon models", "توصیف شیوه با فاعل مشترک", "that بعد ویرگول خطاست؛ فعل رابط لازم دارد"],
            [", thus attracting clients", "بیان نتیجهٔ عمل بند اصلی", "بدون پیوند، فعل گذشته جمله را دوپاره می‌کند"],
            [", each serving a region", "ضمیر توزیعی برای اجزای جمع", "which و they در اینجا فعل صرف‌شده می‌خواهند"],
            [", with its office handling", "توضیح همراه با فاعل خاص خود", "به جای تکرار بند کامل با حرف ربط می‌آید"],
            ["referred to as / devoted to", "صفت مفعولی کوتاه‌شده با حرف اضافه", "حرف اضافهٔ اصلی فعل پس از وصف می‌ماند"],
        ],
        col_widths=[176, 170, 218],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"]],
        font_size=8.6,
    )
    _footer(c, P, "گام اول در کلوز: ابتدا فعل اصلی صرف‌شدهٔ جمله را از وصف کوتاه جدا کنید")
    save_svg("lang-01-clause-reduction.svg", c.render())


def fig_01_grammar_matrix(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "ماتریس تصمیم زمان، مجهول وجهی، شرطی، التزامی و توازی دستوری",
        "مرزبندی ساختارهای پرتکرار گرامر کنکور شامل وجهی گذشته مجهول، حروف ربط در برابر حروف اضافه و کمیت نماها",
        w=600,
        h=446,
    )
    c.header("الگوهای زمان، مجهول وجهی، شرطی، توازی و وارونگی کلوز", "جدول تشخیص قطعی میان بند کامل و گروه اسمی و تطابق شمار")

    c.table(
        18, 70, 564, 30,
        header=["الگوی گرامری", "ساختار دقیق استاندارد", "خطای پرتکرار و تلهٔ کنکوری"],
        rows=[
            ["modal + have been + p.p.", "احتمال/الزام مجهول در گذشته", "حذف been یا کاربرد معلوم برای مفعول جمله"],
            ["although vs despite / due to", "رابط بند با فاعل+فعل مقابل اسم", "گذاشتن بند کامل بعد از despite یا due to"],
            ["If + plural were + p.p.", "شرطی نوع دوم فرضی و مجهول", "اشتباه‌گرفتن زمان گذشته شرطی با زمان روایت واقعی"],
            ["not in X but in Y", "توازی کامل در هر دو سوی ربط", "حذف حرف اضافه در طرف دوم یا تغییر قالب مصدر"],
            ["fewer + plural vs less + mass", "مقایسهٔ شمارش‌پذیر با مقدار", "آوردن fewer پیش از پول، وقت یا نقدینگی"],
            ["Each of plural + singular V", "تطابق فعل با هستهٔ پیش از of", "فریب‌خوردن از جمع بودن اسم مجاورِ فعل"],
            ["Then came a wave of...", "وارونگی روایی فاعل پس از فعل", "تصور نبود فاعل و افزودن it در ابتدای جمله"],
        ],
        col_widths=[180, 178, 206],
        fills=[P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"], P["CARD"], P["SOFT_P"]],
        font_size=8.8,
    )

    c.box_label(20, 368, 560, 46, "وجه التزامی (Subjunctive) و مصدر بی‌نشان در متون رسمی مدیریت", "insist / recommend / stipulate / essential + that + Subject + (should) base Verb / be + p.p.", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.0, ssize=9.6)
    _footer(c, P, "منبع: گرامر اشراقی، ونوس و پرچ و بانک کلوز ۱۳۹۵ تا ۱۴۰۵")
    save_svg("lang-01-inversion-subjunctive.svg", c.render())


def fig_44_inference(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "نردبان استنباط منطقی از متن و تفکیک دیدگاه گوینده از نویسنده",
        "جداسازی استنتاج معتبر کم‌فرض از پرش‌های افراطی، اشتباه گرفتن شرط لازم با کافی و آمار جزئی",
        w=600,
        h=446,
    )
    c.header("مرز استنباط معتبر، دام ادعای افراطی و تفکیک گوینده", "آزمون «آیا می‌شود متن درست و گزینه غلط باشد؟» در استنباط کنکور")

    # Right panel: 3 Inference steps/checks
    c.rect(306, 68, 276, 152, fill=P["CARD"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(444, 86, "قانون سه‌گانهٔ اعتبار استنباط", size=12.0, fill=P["PURPLE"], rtl=True)
    c.box_label(318, 96, 252, 37, "۱. استنتاج کم‌فرض (شاهد مستقیم)", "حداقل گام منطقی فراتر از جملهٔ صریح متن", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.3, ssize=8.4)
    c.box_label(318, 137, 252, 37, "۲. رد پرش کلی (always / guaranteed)", "تبدیل «می‌تواند کمک کند» به «تضمین قطعی» خطاست", fill=SOFT_RED, stroke=P["RED"], tsize=10.2, ssize=8.4)
    c.box_label(318, 178, 252, 37, "۳. جداکردن شرط لازم از شرط کافی", "بدون وام بقا نیست ≠ وام به‌تنهایی بقا را می‌سازد", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.3, ssize=8.4)

    # Left panel: Speaker vs Author attribution
    c.rect(18, 68, 274, 152, fill=P["CARD"], stroke=P["GREEN"], sw=1.5, rx=12)
    c.text(155, 86, "تفکیک نقل قول از موضع نویسنده", size=12.0, fill=P["GREEN"], rtl=True)
    c.box_label(30, 96, 250, 56, "نقل قول دیگران (بدون تایید نویسنده)", "Critics argue / The board reports / Founders hail\nفقط نشان می‌دهد آن گروه چه نظری داشته‌اند", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.3, ssize=8.4)
    c.box_label(30, 157, 250, 58, "ورود داوری شخصی نویسنده", "seems premature / In fact / rather than\nتأیید اهمیت یک نظریه ≠ تایید همهٔ کاربردها", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.3, ssize=8.4)

    # Bottom numerical/comparison rules table
    c.table(
        18, 230, 564, 30,
        header=["سرنخ متنی", "برداشت دقیق و مجاز", "تلهٔ پرتکرار در گزینه‌ها"],
        rows=[
            ["rather than relying solely on X", "نقد اتکای انحصاری به عامل ایکس", "ادعای حذف کامل و همیشگی عامل ایکس"],
            ["More than 3/4 of 80 repaid", "حداقل ۶۱ تسویه؛ حداکثر ۱۹ غیرکامل", "ادعای پرداخت‌نکردن هیچ قسطی توسط ۱۹ نفر"],
            ["described in 1938; manual 1964", "ورود به کتاب در نیمه دوم قرن بیستم", "اشتباه‌گرفتن مروج بعدی کتاب با مبدع نظریه"],
            ["several analysts declined", "دست‌کم عده‌ای استقلال را گزیدند", "تعمیم به همهٔ تحلیلگران یا ثروتمندبودن همه"],
        ],
        col_widths=[188, 186, 190],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"], P["SOFT_Y"]],
        font_size=8.6,
    )
    _footer(c, P, "اصل طلایی استنباط: یک گزارهٔ درست در دنیای واقعی بدون شاهد متنی غلط است")
    save_svg("lang-44-inference-ladder.svg", c.render())


def fig_44_tone(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "طیف لحن و نگرش نویسنده از ستایش تا بی‌طرفی و نقد تند",
        "تشخیص دقیق نشانگرهای ارزیابی در متون مالی و مدیریتی و تفکیک تردید خردگرا از دشمنی",
        w=600,
        h=446,
    )
    c.header("طیف پنج‌گانهٔ لحن و نگرش نویسنده (Tone & Attitude)", "کلیدواژه‌های مرزی در تفکیک بی‌طرفی، تایید مشروط، تردید و رد قاطع")

    # 5-stage horizontal spectrum (right = positive to left = negative in RTL layout)
    c.box_label(468, 70, 114, 68, "ستایش و تایید کامل", "enthusiastic\nlaudatory / supportive\nضروری و کلیدی", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.4, ssize=8.4)
    c.box_label(356, 70, 108, 68, "تایید مشروط", "qualified approval\nsensible, yet / but\nمی‌پسندد با دو نگرانی", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.4, ssize=8.4)
    c.box_label(244, 70, 108, 68, "عینی و بی‌طرف", "impartial / objective\nنقل دو طرف بی داوری\n(≠ بی‌علاقگی!)", fill=P["CARD"], stroke=P["GRID"], tsize=10.4, ssize=8.4)
    c.box_label(132, 70, 108, 68, "تردید و احتیاط", "skeptical / cautious\nhardly convincing\nزودهنگام و کم‌شاهد", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.4, ssize=8.4)
    c.box_label(18, 70, 110, 68, "نقد تند / محکوم", "critical / hostile\ndisastrous choice\nرد صریح و تخطئه", fill=SOFT_RED, stroke=P["RED"], tsize=10.4, ssize=8.4)

    # Bottom table of Tone markers
    c.text(300, 154, "جدول رمزگشایی لحن از نشانه‌های زبانی متن و پیش‌بینی بند بعدی", size=11.6, fill=P["INK"], rtl=True)
    c.table(
        18, 164, 564, 28,
        header=["عبارت در متن", "برچسب دقیق لحن در گزینه", "نکتهٔ تفکیکی و دام کنکور"],
        rows=[
            ["ambivalent", "احساسات متضاد هم‌زمان", "هر دو حس متعارض باید متعلق به یک شخص باشد"],
            ["cautiously optimistic", "امیدوار همراه با قید احتیاط", "هم چشم‌انداز مثبت دیده شود هم شرط محدودکننده"],
            ["indifferent vs impartial", "بی‌تفاوت در برابر گزارشگر بی‌طرف", "ذکر آرای دو طرف بی‌طرفی است نه بی‌علاقگی"],
            ["premature / questionable", "تردید خردمندانه (skeptical)", "با خشم و عصبانیت شدید جایگزین نشود"],
            ["turning point in ¶2", "چرخش نظر عموم به موضع نویسنده", "در ۱۴۰۴-۲۴ دید منفی عموم با پاسخ نویسنده مثبت شد"],
            ["promised two concerns", "پیش‌بینی موضوع بند آتی", "پس از شرح مورد اول، انتظار طرح مورد دوم است"],
        ],
        col_widths=[164, 182, 218],
        fills=[P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"], P["CARD"]],
        font_size=8.5,
    )
    _footer(c, P, "توصیه ۱۴۰۴: بند آغازین (دید عموم) را با موضع بند پایانی بسنجید")
    save_svg("lang-44-tone-spectrum.svg", c.render())


def fig_45_paragraph(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "ساختار پاراگراف و قوانین چهارگانه جای‌گذاری جمله در آزمون درک مطلب",
        "انطباق سرنخ‌های ضمیری و رابط‌های منطقی در مکان‌های چهارگانه جای‌گذاری جمله [A] تا [D]",
        w=600,
        h=446,
    )
    c.header("الگوریتم جای‌گذاری جمله ([A]-[D]) و پیوندهای انسجام", "تطبیق هم‌زمان سرنخ جملهٔ قبل و جملهٔ بعد برای جلوگیری از برش فهرست")

    # Visual paragraph blueprint with [A], [B], [C], [D]
    c.rect(18, 68, 564, 128, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=12)
    c.text(300, 86, "نقشهٔ چهار موقعیت جای‌گذاری در یک پاراگراف علمی/مدیریتی", size=11.6, fill=P["PURPLE"], rtl=True)
    c.box_label(446, 96, 124, 92, "[A] پیش از معرفی", "موضوع جدید هنوز\nطرح نشده؛ پس مرجع\nthis plan بی‌معنی است", fill=SOFT_RED, stroke=P["RED"], tsize=10.2, ssize=8.4)
    c.box_label(308, 96, 128, 92, "[B] میان اصل و پیامد", "افزودن شرط یا مثال\nپاسخ دقیق قبل از\nthese two safeguards", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.2, ssize=8.4)
    c.box_label(166, 96, 132, 92, "[C] پیش از چرخش", "افزودن دلیل دوم پیش\nاز تقابل (However)\nفهرست را نبرّید!", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.2, ssize=8.4)
    c.box_label(28, 96, 128, 92, "[D] پایان جمع‌بندی", "جملهٔ جمع‌بندی‌کننده\nهمچون All this\nبعد از همهٔ موارد", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.2, ssize=8.4)

    # Bottom table: Exact Konkoor insertion rules
    c.text(300, 210, "نشانگرهای دوزبانه برای پیداکردن جای دقیق در یک نگاه", size=11.4, fill=P["INK"], rtl=True)
    c.table(
        18, 220, 564, 26,
        header=["سرنخ در جملهٔ پیشنهادی", "پیش‌نیاز جملهٔ قبل", "اثر بر جملهٔ بعد"],
        rows=[
            ["These two safeguards", "جملهٔ تازه با دو شرط یا محدودیت", "ضمایر جمع بدون دو مورد قبلی بی‌مرجع‌اند"],
            ["In this way / By doing so", "شرح روشنِ یک روش یا اقدام عملی", "عنوان شغل به‌تنهایی روش به شمار نمی‌رود"],
            ["All this / Taken together", "پایان فهرستِ کامل عوامل پیشین", "قراردادن میان فهرست، بقیه را حذف می‌کند"],
            ["Another / A further drawback", "آخرین ایراد پیش از واژهٔ چرخش", "فریب واژهٔ مشترک در بخش مزایا را نخورید"],
            ["For instance / Consider a case", "معرفی اصل کلی بلافاصله قبلش", "اگر قبلش دید عموم باشد مثال رشته را می‌بُرد"],
        ],
        col_widths=[178, 184, 202],
        fills=[P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"]],
        font_size=8.4,
    )
    _footer(c, P, "الگوی ۱۴۰۱-۱۴۰۵: جای درست هم پیش‌نیاز و هم مرجع بعد را می‌سازد")
    save_svg("lang-45-paragraph-architecture.svg", c.render())


def fig_45_rhetoric(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "الگوهای رابطهٔ بین بندها و آزمون پنج‌ثانیه‌ای انتخاب عنوان و ایده اصلی",
        "تشخیص ساختار علت و معلول، مسئله و راه‌حل، گسترش مفهوم و دام‌های عنوان زیادی محدود یا زیادی کلی",
        w=600,
        h=446,
    )
    c.header("الگوهای بسط بندها (Rhetorical Patterns) و انتخاب عنوان", "تفکیک «تکرار واژه» از «گزارهٔ محوری کل متن» و نقش مثال")

    # 2x2 grid cards
    c.box_label(306, 72, 276, 108, "۱. گسترش و محدودسازی دامنه", "بند اول: قاعدهٔ عام (مثلاً ذخیرهٔ نقدی)\nبند دوم: کاربرد خاص (خرده‌فروش فصلی)\nکلید: Does it reject or apply/narrow?", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.6, ssize=9.0)
    c.box_label(18, 72, 274, 108, "۲. تبیین علمی یا مثال عینی (illustrate)", "آوردن یک کارخانه یا شرکت خاص بعد از اصل\nحذف ذهنی مثال نشان می‌دهد کدام ادعا بی‌پشتوانه می‌شود\nنام شرکت ≠ ارزیابی عملکرد آن شرکت", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.6, ssize=9.0)
    c.box_label(306, 192, 276, 108, "۳. علت و معلول یا مسئله و راه‌حل", "پیامد تنگنای نقدی ← قرض برای حقوق (علت)\nپیشنهاد سیاست اصلاحی ← راه‌حل مشکل\nبپرسید بند دوم پاسخ کدام سؤال است؟", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.6, ssize=9.0)
    c.box_label(18, 192, 274, 108, "۴. پرسش‌های بلاغی و هدف نویسنده", "پرسش آغازین (Can higher stock cut costs?)\nوظیفه: معرفی مسئله یا پارادوکسی که متن در\nادامه به کالبدشکافی و پاسخ آن می‌پردازد", fill=P["CARD"], stroke=P["GRID"], tsize=11.6, ssize=9.0)

    # Bottom Title/Main Idea guide box
    c.box_label(20, 316, 560, 96, "فرمول قطعی تشخیص عنوان (Best Title) و ایدهٔ اصلی (Main Idea)", "۱) تکرار یک اسم (بانک یا نام تیلور) معیار نیست؛ فعل عنوان و جهت رابطه مهم است (فروش نسیه ← کمبود نقد)\n۲) دام «زیادی محدود»: عنوان فقط بند دوم یا یک پژوهشگر را بگوید | «زیادی کلی»: کل تاریخ علم مدیریت!\n۳) دام «توازن کاذب»: متن که ۹۰٪ به موانع و ایرادها می‌پردازد، عنوان مقایسهٔ برابر مزایا و معایب ندارد", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.6, ssize=9.1)
    _footer(c, P, "سؤال ۱۴۰۳-۱۹ و ۱۴۰۲-۱۶: عنوان درست موضوع و جهت پیوند را نگه می‌دارد")
    save_svg("lang-45-rhetorical-patterns.svg", c.render())


def fig_46_scanning(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "نقشه بازگویی معنا (Paraphrase) و محاسبات عددی-پژوهشی جزئیات متن",
        "تطبیق بازگویی مترادف، تفکیک تغییر واحد درصدی از نسبی و تمایز طرح طولی از مقطعی",
        w=600,
        h=446,
    )
    c.header("بازگویی معنا (Paraphrasing) و دقت‌های عددی-پژوهشی", "چگونه گزینه‌های درست، جملهٔ متن را با ساختار تازه بازسازی می‌کنند")

    # 4 horizontal cards
    c.box_label(306, 68, 276, 84, "۱. جابه‌جایی واژه و ساختار معلوم/مجهول", "متن: separate systems made matching expensive\nبازگویی: reduce cost of reconciling records\nتله: تغییر مفعول یا هدف کار (آزادشدن وقت ≠ اجرا)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.8, ssize=8.5)
    c.box_label(18, 68, 274, 84, "۲. تلهٔ واحد درصد در برابر درصد نسبی", "افزایش از ۳۰٪ به ۴۵٪: رشد ۱۵ واحد درصد (+۱۵ pp)\nولی رشد نسبی: (۱۵/۳۰) = ۵۰٪ نسبت به مقدار پایه!\nبدون اندازهٔ نمونه: افزایش سهم ≠ افزایش تعداد افراد", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.8, ssize=8.5)
    c.box_label(306, 160, 276, 84, "۳. پژوهش طولی مقابل یک‌نوبتی", "tracked the same workers every 6 months = طولی\nمقایسهٔ دو نمونهٔ مستقل یا یک نوبت ≠ طرح طولی\nشرکت‌های الگو (برزیل) ≠ کشورهای نمونه (پرو و شیلی)", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.8, ssize=8.5)
    c.box_label(18, 160, 274, 84, "۴. ممیز زمانی و نسخهٔ متون", "نوشتن مقاله ≠ سخنرانی علمی ≠ نسخهٔ بازنگری‌شده\nانتشار در ژورنال ≠ کتاب باعث شهرت نویسنده\nدو سال مقایسه در جدول، سال نخستین گزارش نیست!", fill=SOFT_RED, stroke=P["RED"], tsize=10.8, ssize=8.5)

    # Bottom checklist table
    c.table(
        18, 252, 564, 26,
        header=["عبارت در متن / سؤال", "معنی واقعی و دقیق", "خطای متداول در گزینه‌سازی"],
        rows=[
            ["real wages stagnated", "قدرت خرید تقریباً راکد ماند", "سقوط شدید دستمزد یا ثبات رقم اسمی فیش حقوق"],
            ["not free from bias", "عاری از سوگیری نیست (صفت منفی)", "همهٔ ارزیابی‌ها یکسره ناعادلانه است"],
            ["even profitable firms", "شامل شرکت‌های سودآور هم می‌شود", "فقط شرکت‌های زیان‌ده یا همهٔ سودآوران دچار کمبودند"],
            ["two targets simultaneously", "هر دو هدف با هم دنبال می‌شوند", "منوط‌کردن سودآوری به پایان برنامهٔ ایمنی"],
        ],
        col_widths=[174, 180, 210],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"], P["SOFT_G"]],
        font_size=8.6,
    )
    _footer(c, P, "در جزئیات عددی ۱۴۰۵-۲۰ همیشه مخرج کسر و سال نخست گزارش را چک کنید")
    save_svg("lang-46-scanning-paraphrase.svg", c.render())


def fig_46_except(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "الگوریتم حل تست‌های منفی، EXCEPT، تناقض صریح و نبود اطلاعات",
        "جدول مرزبندی شاهد معتبر و افزوده بی‌مدرک در سؤالات جزئیات منفی و تناقض متون کنکور",
        w=600,
        h=446,
    )
    c.header("منطق تست‌های EXCEPT / NOT / Contradicted / Unanswered", "مرزبندی دقیق میان «نبود خبر در متن» و «نفی صریح متن»")

    # 3 top cards distinguishing negative question types
    c.box_label(398, 68, 184, 96, "۱. فهرست استثنا (EXCEPT)", "اول عنوان فهرست را بخوانید!\nشاید گزینهٔ غلط در متن هست\nولی جزو فهرست موضوع سؤال\nنیست (اقدام ≠ منبع ریسک)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.8, ssize=8.7)
    c.box_label(208, 68, 180, 96, "۲. سؤال تناقض (Contradicted)", "گزینه‌ای که صریحاً خلاف\nگزارهٔ متن است (متن بگوید\nهمه تسویه شد ولی گزینه بگوید\nبرخی مانده‌اند)", fill=SOFT_RED, stroke=P["RED"], tsize=10.6, ssize=8.7)
    c.box_label(18, 68, 180, 96, "۳. پاسخ‌نداده (Unanswered)", "فقدان خبر ≠ مخالفت با آن!\n«no announcement» یعنی\nاطلاع‌رسانی نشده، نه اینکه\nهیئت‌مدیره طرح را رد کرده!", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.8, ssize=8.7)

    # Bottom table mapping text clues to exact invalid extrapolations
    c.text(300, 180, "مرز شاهد معتبر در برابر افزودهٔ بی‌مدرک (از بانک جزئیات متن ۱۴۰۱ تا ۱۴۰۵)", size=11.6, fill=P["INK"], rtl=True)
    c.table(
        18, 189, 564, 27,
        header=["سرنخ دقیق متن", "شاهد مجاز و قابل استخراج", "افزودهٔ بی‌مدرک (تلهٔ آزمون)"],
        rows=[
            ["proposed 60 days", "پیشنهاد یک مدیر برای ۶۰ روز", "تصویب نهایی طرح شصت‌روزه در هیئت‌مدیره"],
            ["a quarter before shipment", "پیش‌پرداخت ۲۵٪ و مانده در ۳۰ روز", "تبدیل‌کردن سی روز به مهلت سه‌ماهه"],
            ["paid after the deadline", "تسویهٔ دیرهنگام برخی سفارش‌ها", "سوخت‌شدن همیشگی و عدم پرداخت طلب‌ها"],
            ["extended another quarter", "تمدید آزمایشی برای یک فصل دیگر", "دوبرابر شدن مبلغ پیش‌پرداخت یا همهٔ کشور"],
            ["postponed until cost known", "تعویق موقت تصمیم تا برآورد هزینه", "لغو قطعی و همیشگی برنامهٔ مشتریان قدیم"],
            ["no announcement made", "نبود خبر رسمی دربارهٔ سایر مناطق", "رد قطعی و مخالفت کامل با توسعهٔ شعب"],
        ],
        col_widths=[174, 188, 202],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"]],
        font_size=8.6,
    )
    _footer(c, P, "دام کنکور ۱۴۰۵-۱۷ و ۱۴۰۵-۱۹: متن را با عنوان فهرست و فاعل چک کنید")
    save_svg("lang-46-except-not-logic.svg", c.render())


def fig_47_chains(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "زنجیره‌های ارجاع در پاراگراف: ضمیر شخصی، ملکی، رویداد و جانشینی فعل",
        "انطباق ضمایر به اسم، گروه اسمی، کل رویداد بند قبل و عبارت جانشینی فعل بدون تکرار قید",
        w=600,
        h=446,
    )
    c.header("زنجیرهٔ ارجاع ضمایر و گونه‌های مرجع در متون مدیریت", "ارجاع به شخص، شئ، کل اتفاق جمله (This / which) و فعل (did so)")

    # Visual chain on top card
    c.rect(18, 68, 564, 174, fill=P["CARD"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(300, 86, "Managers sent invoices to clients. They paid them online.", size=10.2, fill=P["INK"], weight="bold", ltr=True)
    c.text(300, 101, "This reduced delays. Others did so at a kiosk.", size=10.2, fill=P["INK"], weight="bold", ltr=True)

    c.box_label(450, 114, 120, 116, "1. They (فاعل)", "مشتریان (clients)\nنه مدیران! چون مشتریان\nفاکتور را تسویه می‌کنند\nو «سایر مشتریان» می‌آید", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=8.6)
    c.box_label(314, 114, 124, 116, "2. them (مفعول)", "صورت‌حساب‌ها (invoices)\nچون بعد از فعل paid آمده\nو فاکتور تسویه می‌شود\n(نه خود مشتری!)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=8.6)
    c.box_label(170, 114, 132, 116, "3. This (کل رویداد)", "کل اتفاق پرداخت اینترنتی\nنه صرفاً خود مشتریان!\nمی‌پرسیم چه اتفاقی باعث\nکاهش تأخیر شد؟", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.5, ssize=8.6)
    c.box_label(28, 114, 130, 116, "4. did so (جایگزین)", "فقط «پرداخت فاکتورها»!\nقید online در بخش جدید\nبه at a kiosk عوض شده؛\nقید قدیم تکرار نمی‌شود", fill=SOFT_RED, stroke=P["RED"], tsize=10.3, ssize=8.5)

    # Bottom 3 cards: It dummy subject, Event which, their + singular noun
    c.box_label(402, 254, 180, 152, "صفت ملکی its / their", "تعداد شیء مملوک ربطی به\nتعداد صاحب آن ندارد!\ntheir report = گزارش جمع\neach applicant → their\nصاحب گزارش را بسنجید نه گزارش", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.0, ssize=8.8)
    c.box_label(210, 254, 180, 152, "ضمیر which پس از ویرگول", "اگر بند بعدی عاطفی/پیامد باشد\n(alarmed lenders) کل اتفاق است\nاگر تاریخ/تعداد داشته باشد\n(expired / were strict) به\nهمان اسم مناسب برمی‌گردد", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.0, ssize=8.8)
    c.box_label(18, 254, 180, 152, "فاعل دستوری It is ... to V", "It is costly to replace staff\nاینجا it مرجع قبلی ندارد؛\nبلکه جانشین عبارت مصدری\nبعد از صفت است! در مقابل:\nit replaced the manager ← نهاد", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.0, ssize=8.8)

    _footer(c, P, "در سؤال مرجع، هر گزینه را جای ضمیر بگذارید و فعل بعدش را بخوانید")
    save_svg("lang-47-pronoun-chains.svg", c.render())


def fig_47_syntax(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "الگوریتم چهارمرحله‌ای تشخیص مرجع دقیق و خطایابی هسته گروه اسمی",
        "تشخیص مرجع با تطابق شمار هسته گروه اسمی در برابر اسم مجاور، معنای فعل و نقش نویسنده و صاحب نظریه",
        w=600,
        h=446,
    )
    c.header("الگوریتم ۴مرحله‌ای یافتن مرجع و رفع ابهام چندمرجعی", "تطابق هستهٔ گروه اسمی، هم‌آیی فعل بعد و تفکیک نویسنده کتاب از صاحب نظریه")

    # 4 RTL flow steps across top
    c.box_label(450, 68, 132, 86, "۱. جای خالی و پرسش", "چه کسی یا چه چیزی؟\nفاعل، مفعول یا ملکی؟\nIt approved → فاعل\nتصمیم‌گیرنده می‌خواهد", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.8, ssize=8.4)
    c.line(450, 111, 436, 111, stroke=P["PURPLE"], sw=2, marker_end="arrP")
    c.box_label(306, 68, 128, 86, "۲. کنترل شمار و هسته", "cost of loans → has (مفرد)\nmost of them mature →\nوام‌ها سررسید می‌شوند\nنه «هزینه»!", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.8, ssize=8.4)
    c.line(306, 111, 292, 111, stroke=P["GREEN"], sw=2, marker_end="arrG")
    c.box_label(162, 68, 128, 86, "۳. هم‌آیی فعل بعدی", "دو اسم هم‌شمار را فعل\nبعدی جدا می‌کند:\nmeet expectations →\nانتظارات مشتریان است", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.8, ssize=8.4)
    c.line(162, 111, 148, 111, stroke=P["GOLD"], sw=2, marker_end="arrY")
    c.box_label(18, 68, 128, 86, "۴. دامنهٔ فهرست هم‌پایه", "policy and procedure\nthat were approved\nفعل جمع هر دو را با هم\nمی‌پوشاند", fill=SOFT_RED, stroke=P["RED"], tsize=10.6, ssize=8.4)

    # Bottom 2 cards highlighting recent Konkoor traps (1405-12, 1404-12, 1402-13)
    c.box_label(306, 166, 276, 100, "تلهٔ چند نویسنده و کتاب (سؤال ۱۴۰۵-۱۲)", "در متن‌هایی که چند نام علمی دارند (مثل دیویس، مزلو، مک‌گرگور):\n۱) نویسندهٔ کتاب مروری را از مبدع نظریه جدا کنید\n۲) کتاب خود نویسنده نمی‌تواند فاعل «در کتابش آورد» باشد!\n۳) فعل تشریح‌کردن را به کسی بدهید که کتاب مال اوست", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.8, ssize=8.6)
    c.box_label(18, 166, 274, 100, "تلهٔ عبارت چندکلمه‌ای (۱۴۰۳-۱۴ و ۱۴۰۴-۱۲)", "در this view یا this charge به آخرین اسم تکیه نکنید:\nاگر ادعا «تعارض بهره‌وری را کم می‌کند» است،\nthis view کل همان ادعاست نه فقط واژهٔ بهره‌وری!\nهمچنین در bonus proposal، تخفیف‌ها پیامدند نه پیشنهاد", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.8, ssize=8.6)

    # Summary table bottom
    c.table(
        18, 278, 564, 27,
        header=["حالت ارجاعی", "آزمون جایگزینی سریع", "دام حذف‌کننده"],
        rows=[
            ["his book / its impact", "کتابِ چه کسی؟ / اثرِ چه چیزی؟", "نویسندهٔ کتاب دیگری یا خود واژهٔ «کتاب»"],
            ["this claim / view", "آیا کل گزاره جایگزین شد؟", "برداشتن تنها آخرین اسم انتهای جملهٔ قبل"],
            ["one ... the other did so", "فعل + مفعول مشترک کدام است؟", "تکرار قید مکان یا شیوهٔ جملهٔ نخست"],
        ],
        col_widths=[164, 198, 202],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"]],
        font_size=8.8,
    )
    _footer(c, P, "تذکر ۱۴۰۵: در زنجیرهٔ اسم و مالکیت، نقش دستوری و معنای فعل را چک کنید")
    save_svg("lang-47-syntax-antecedent.svg", c.render())


def fig_48_clues(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "پنج سرنخ کشف معنای واژه در متن و قواعد سؤال یافتن عین واژه",
        "سرنخ‌های تعریف، مترادف، تضاد، علت-معلول و مثال برای جایگزینی معنی همراه با شرط حضور لفظی واژه",
        w=600,
        h=446,
    )
    c.header("پنج سرنخ معنایی واژه در متن و قوانین سؤال حضور لفظی", "تطبیق گزینه‌ها از روی جهت تغییر و مفعول، و جداسازی هم‌ریشه از عین واژه")

    # 5 Context Clue Boxes across top two rows
    c.box_label(396, 70, 186, 86, "۱. تعریف و بدل (Definition)", "نشانه‌ها: is termed, means, — , ()\nبافت صریحاً واژهٔ مجهول را تعریف\nمی‌کند (آسان‌ترین سرنخ)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.0, ssize=8.7)
    c.box_label(206, 70, 180, 86, "۲. مترادف و توضیح (Synonym)", "نشانه‌ها: or, similarly, in other words\neliminate vs remove؛\ninitiated vs commenced (آغازکردن)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.0, ssize=8.7)
    c.box_label(18, 70, 178, 86, "۳. تقابل و تضاد (Contrast)", "نشانه‌ها: whereas, despite, but, unlike\nنیاز به جهت برعکس:\nafter turmoil → stabilized (آشفتگی)", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.0, ssize=8.7)

    c.box_label(306, 168, 276, 88, "۴. علت، شدت و پیامد (Cause & Effect)", "از روی نتیجه حدس بزنید:\nexacerbated → مشکل قبلی را بدتر کرد (worsened)\nsap energy → خستگی انرژی را کاست (weaken)\nمعیار: شدت را حفظ کنید (reduced ≠ eliminated)", fill=SOFT_RED, stroke=P["RED"], tsize=11.0, ssize=8.7)
    c.box_label(18, 168, 274, 88, "۵. مثال و رفتار مستند (Example)", "از کار انجام‌شده به صفت پی ببرید:\nsavvy investors خطای ۲ rate را دیدند ← perceptive\nseminal study مبنای پژوهشگران بعدی شد ← بنیادگذار\nآثار قبلی بودن شرطش نیست!", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.0, ssize=8.7)

    # Bottom panel: EXCEPT does NOT appear in passage rules (1405-13, 1404-13)
    c.rect(18, 270, 564, 142, fill=P["CARD"], stroke=P["GREEN"], sw=1.5, rx=12)
    c.text(300, 292, "چهار قانون طلایی سؤالات «کدام واژه در متن عیناً نیامده است؟» (NOT appear)", size=12.0, fill=P["GREEN"], rtl=True)
    c.box_label(306, 304, 262, 46, "۱. جست‌وجوی دقیق بند مشخص یا کل متن", "متن پرسش و صورت گزینه‌ها بخشی از متن نیستند!", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.6, ssize=8.7)
    c.box_label(32, 304, 260, 46, "۲. مترادف در متن ملاک حضور لفظی نیست", "article و paper در متن هستند ≠ essay نیامده! (۱۴۰۵-۱۳)", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.6, ssize=8.7)
    c.box_label(306, 358, 262, 44, "۳. تغییر نقش یا وند یعنی غیبت واژه", "وجود اسم budget حضور فعل budgeted را ثابت نمی‌کند!", fill=SOFT_RED, stroke=P["RED"], tsize=10.6, ssize=8.6)
    c.box_label(32, 358, 260, 44, "۴. شباهت نوشتاری واژگان رقیب را جدا کنید", "moral ≠ mental (۱۴۰۴-۱۳)؛ adverse ≠ diverse", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.6, ssize=8.6)

    _footer(c, P, "در سؤال معنا، کلمه را بپوشانید و نقش دستوری و جهتش را حدس بزنید")
    save_svg("lang-48-context-clues.svg", c.render())


def fig_48_polysemy(save_svg, Canvas, Plot, fa, P):
    c = Canvas(
        "واژگان چندمعنایی: تفاوت کاربرد روزمره با اصطلاح دقیق مالی و مدیریتی",
        "جدول مقایسه هشت واژه پرکاربرد دو معنایی در بانک زبان ارشد بر حسب مفعول و حرف اضافه جمله",
        w=600,
        h=446,
    )
    c.header("دو چهرهٔ واژگان چندمعنایی: معنای عمومی در برابر بافت مالی-مدیریتی", "چگونه مفعول جمله و کلمهٔ کناری معنای دقیق واژه را قفل می‌کنند")

    c.table(
        18, 72, 564, 32,
        header=["واژه", "معنای عمومی / روزمره", "معنای تخصصی مالی و مدیریتی در تست"],
        rows=[
            ["issue", "موضوع، شمارهٔ مجله یا مسئله (legal issue)", "انتشار اوراق یا سهام (issue bonds / shares)"],
            ["yield", "تسلیم‌شدن در برابر فشار / محصول مزرعه", "نرخ بازده اوراق یا سهم (current yield)"],
            ["interest", "علاقه، رغبت و توجه نشان‌دادن به کار", "سود پول و بهرهٔ تسهیلات (accrued interest)"],
            ["turnover", "تغییر وضعیت عادی یا فروش نانوایی", "نرخ جابه‌جایی نیرو (staff) یا گردش موجودی کالا"],
            ["charge", "اتهام‌زدن یا شارژکردن باتری دستگاه", "مطالبهٔ هزینه یا کارمزد (charge a fee) / مسئولیت"],
            ["sap", "شیرهٔ گیاهی در متن زیست‌شناسی", "تحلیل‌بردن تدریجی توان و روحیه (sap morale)"],
            ["mature", "بالغ‌شدن شخصیت یا میوه", "سررسیدشدن بدهی یا اوراق قرضه (bond matures)"],
            ["settle", "ساکن‌شدن در شهری یا آرام‌گرفتن", "تسویه حساب مالی (account) یا حل اختلاف (dispute)"],
        ],
        col_widths=[92, 224, 248],
        fills=[P["SOFT_P"], P["CARD"], P["SOFT_G"], P["CARD"], P["SOFT_Y"], P["CARD"], SOFT_RED, P["CARD"]],
        font_size=8.8,
    )
    _footer(c, P, "سؤال ۱۴۰۴-۱۱ و ۱۳۹۵-۱۷: معنی عام را بدون نگاه به مفعول انتخاب نکنید")
    save_svg("lang-48-polysemy-finance.svg", c.render())


def generate_all(save_svg, Canvas, Plot, fa, P):
    fig_00_morphology(save_svg, Canvas, Plot, fa, P)
    fig_00_collocations(save_svg, Canvas, Plot, fa, P)
    fig_01_reduction(save_svg, Canvas, Plot, fa, P)
    fig_01_grammar_matrix(save_svg, Canvas, Plot, fa, P)
    fig_44_inference(save_svg, Canvas, Plot, fa, P)
    fig_44_tone(save_svg, Canvas, Plot, fa, P)
    fig_45_paragraph(save_svg, Canvas, Plot, fa, P)
    fig_45_rhetoric(save_svg, Canvas, Plot, fa, P)
    fig_46_scanning(save_svg, Canvas, Plot, fa, P)
    fig_46_except(save_svg, Canvas, Plot, fa, P)
    fig_47_chains(save_svg, Canvas, Plot, fa, P)
    fig_47_syntax(save_svg, Canvas, Plot, fa, P)
    fig_48_clues(save_svg, Canvas, Plot, fa, P)
    fig_48_polysemy(save_svg, Canvas, Plot, fa, P)
