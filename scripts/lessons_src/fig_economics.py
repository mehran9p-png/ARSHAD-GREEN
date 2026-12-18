"""Mathematically verified SVG figures for Subject 4: Microeconomics & Macroeconomics."""


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. econ-19-sd-welfare.svg: Supply, Demand, Unit Tax, CS/PS & Deadweight Loss
    # Pd = 24 - Q/3, Ps = 4 + Q/2 => eq (24, 16). Tax t=5 => Qt=18, Pc=18, Pp=13, CS=54, PS=81, Tax=90, DWL=15
    c = Canvas(
        "تعادل بازار، مالیات واحدی و مثلث اتلاف رفاه (DWL)",
        "تقاطع عرضه و تقاضا در تعادل (۲۴، ۱۶)، شکاف قیمتی ناشی از مالیات ۵ واحدی، سهم خریدار و فروشنده و مثلث کاهش رفاه خالص.",
        h=432,
    )
    c.header(
        "تعادل بازار، اثر مالیات واحدی و حساب مازادها",
        "تقاضا: P = 24 − Q/3  |  عرضه: P = 4 + Q/2  ←  تعادل: Q*=24, P*=16",
    )
    pl = Plot(c, 0, 48, 0, 28, left=74, right=562, top=80, bottom=316)
    pl.draw_axes([0, 12, 18, 24, 36, 48], [0, 4, 13, 16, 18, 24], "مقدار (Q)", "قیمت (P)")

    cs_pts = [(pl.px(0), pl.py(24)), (pl.px(18), pl.py(18)), (pl.px(0), pl.py(18))]
    c.polygon(cs_pts, fill=P["SOFT_P"])
    tax_pts = [(pl.px(0), pl.py(18)), (pl.px(18), pl.py(18)), (pl.px(18), pl.py(13)), (pl.px(0), pl.py(13))]
    c.polygon(tax_pts, fill=P["SOFT_Y"])
    ps_pts = [(pl.px(0), pl.py(4)), (pl.px(18), pl.py(13)), (pl.px(0), pl.py(13))]
    c.polygon(ps_pts, fill=P["SOFT_G"])
    dwl_pts = [(pl.px(18), pl.py(18)), (pl.px(24), pl.py(16)), (pl.px(18), pl.py(13))]
    c.polygon(dwl_pts, fill="#f9d8d4", stroke=P["RED"], sw=1.3)

    pl.vdash(18, 18, color=P["GOLD"])
    pl.vdash(24, 16, color=P["MUTED"])
    pl.hdash(18, 18, color=P["PURPLE"])
    pl.hdash(24, 16, color=P["MUTED"])
    pl.hdash(18, 13, color=P["GREEN"])

    pl.curve(lambda q: 24 - q / 3.0, 0, 46, stroke=P["PURPLE"], sw=3.0)
    pl.curve(lambda q: 4 + q / 2.0, 0, 42, stroke=P["GREEN"], sw=3.0)
    pl.curve(lambda q: 9 + q / 2.0, 0, 34, stroke=P["GOLD"], sw=2.4, dash="6 4")

    c.pill_text(pl.px(6.2), pl.py(20.4), "CS = ۵۴", size=10, fill=P["PURPLE"])
    c.pill_text(pl.px(7.2), pl.py(15.2), "مالیات = ۹۰", size=10, fill=P["GOLD"])
    c.pill_text(pl.px(6.2), pl.py(9.4), "PS = ۸۱", size=10, fill=P["GREEN"])
    c.pill_text(pl.px(29.8), pl.py(13.2), "زیان رفاهی DWL = ۱۵", size=9.5, fill=P["RED"])

    c.text(pl.px(44), pl.py(9.3) + 14, "D", size=12, fill=P["PURPLE"], ltr=True)
    c.text(pl.px(41), pl.py(24.5) - 10, "S", size=12, fill=P["GREEN"], ltr=True)
    c.text(pl.px(33), pl.py(25.5) - 10, "S + t", size=11, fill=P["GOLD"], ltr=True)

    pl.dot(24, 16, "تعادل (۲۴، ۱۶)", dx=44, dy=-12, color=P["INK"])
    pl.dot(18, 18, "Pc = ۱۸", dx=12, dy=-18, color=P["PURPLE"], ltr=True)
    pl.dot(18, 13, "Pp = ۱۳", dx=14, dy=18, color=P["GREEN"], ltr=True)

    c.rect(24, 368, 552, 52, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=10)
    c.text(300, 389, "سهم مالیات ۵ واحدی: خریدار ۲ و فروشنده ۳ واحد (عرضه کم‌کشش‌تر، |Ed|=2 در برابر Es=4/3)", size=9.6, fill=P["INK"])
    c.text(300, 408, "تغییر طرف واریزکننده به خزانه نقشی در Pc، Pp و DWL ندارد؛ نسبت کشش‌ها بار مالیاتی را تقسیم می‌کند.", size=9.2, fill=P["MUTED"], weight="normal")
    save_svg("econ-19-sd-welfare.svg", c.render())

    # 2. econ-19-elasticity.svg: Linear Demand Elasticity Regions & Total Revenue Curve
    c = Canvas(
        "مناطق کشش قیمتی تقاضای خطی و رابطهٔ آن با درآمد کل",
        "تغییر قدر مطلق کشش در طول خط تقاضا (P = 30 − Q/2) و اوج‌گیری درآمد کل (TR) دقیقاً در نقطهٔ کشش واحد (Q = ۳۰، P = ۱۵).",
        h=434,
    )
    c.header(
        "کشش قیمتی روی خط تقاضا و منحنی درآمد کل (TR)",
        "نیمهٔ بالایی: باکشش (کاهش قیمت درآمد را بالا می‌برد)  |  نقطهٔ میانی: کشش واحد (بیشترین درآمد)",
    )
    p1 = Plot(c, 0, 64, 0, 34, left=76, right=558, top=78, bottom=178)
    p1.draw_axes([0, 15, 30, 45, 60], [0, 15, 30], "", "قیمت (P)")
    p1.curve(lambda q: 30 - q / 2.0, 0, 60, stroke=P["PURPLE"], sw=3.0)
    p1.vdash(30, 15, color=P["GOLD"])
    p1.hdash(30, 15, color=P["GOLD"])
    p1.dot(30, 15, "|Ed| = 1", dx=24, dy=-12, color=P["GOLD"], ltr=True)
    p1.dot(20, 20, "(۲۰، ۲۰)", dx=22, dy=-13, color=P["GREEN"], ltr=False)
    p1.dot(40, 10, "(۴۰، ۱۰)", dx=-24, dy=15, color=P["RED"], ltr=False)
    c.pill_text(p1.px(11), p1.py(9.0), "بخش باکشش (|Ed| بیش از ۱)", size=9.0, fill=P["GREEN"])
    c.pill_text(p1.px(48), p1.py(23.0), "بخش کم‌کشش (|Ed| کمتر از ۱)", size=9.0, fill=P["RED"])

    p2 = Plot(c, 0, 64, 0, 560, left=76, right=558, top=220, bottom=322)
    p2.draw_axes([0, 15, 30, 45, 60], [0, 250, 400, 450], "مقدار (Q)", "درآمد کل (TR)")
    p2.curve(lambda q: 30 * q - 0.5 * q * q, 0, 60, stroke=P["GREEN"], sw=3.0)
    c.line(p1.px(30), 178, p2.px(30), p2.py(450), stroke=P["GOLD"], sw=1.4, dash="4 3")
    p2.hdash(20, 400, color=P["MUTED"])
    p2.hdash(40, 400, color=P["MUTED"])
    p2.dot(30, 450, "TRmax = ۴۵۰", dx=0, dy=-14, color=P["GOLD"], ltr=True)
    p2.dot(20, 400, "۴۰۰", dx=-22, dy=-12, color=P["PURPLE"])
    p2.dot(40, 400, "۴۰۰", dx=22, dy=-12, color=P["RED"])

    c.rect(24, 372, 552, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 392, "هشدار: دو نقطهٔ (۲۰، ۲۰) و (۴۰، ۱۰) درآمد کل مساوی ۴۰۰ دارند اما کشش‌های متفاوت (۲− و ۰٫۵−) دارند!", size=9.6, fill=P["INK"])
    c.text(300, 411, "رابطهٔ درآمد نهایی: MR = P(1 − 1/|Ed|) ← در نقطهٔ |Ed| = 1، درآمد نهایی صفر و درآمد کل بیشینه است.", size=9.3, fill=P["PURPLE"], ltr=False)
    save_svg("econ-19-elasticity.svg", c.render())

    # 3. econ-20-consumer-eq.svg: Budget Line & Indifference Curves Tangency (X=6, Y=4, U=24)
    c = Canvas(
        "تعادل مصرف‌کننده: نقطهٔ تماس خط بودجه و منحنی بی‌تفاوتی",
        "خط بودجه 2X+3Y=24 در نقطهٔ (۶، ۴) بر منحنی بی‌تفاوتی U=XY=24 مماس است (برابری نرخ نهایی جانشینی MRS=2/3 با نسبت قیمت‌ها).",
        h=430,
    )
    c.header(
        "تعادل مصرف‌کننده در ترجیحات هموار و محدب",
        "درآمد I = 24  |  قیمت‌ها Px = 2 و Py = 3  |  مطلوبیت U = X·Y",
    )
    pl = Plot(c, 0, 14, 0, 10, left=76, right=560, top=80, bottom=316)
    pl.draw_axes([0, 3, 6, 9, 12], [0, 2, 4, 6, 8, 10], "کالای X", "کالای Y")
    pl.curve(lambda x: 18.0 / x, 2.0, 13.0, stroke=P["MUTED"], sw=2.0, dash="4 3")
    pl.curve(lambda x: 24.0 / x, 2.6, 13.2, stroke=P["PURPLE"], sw=3.2)
    pl.curve(lambda x: 36.0 / x, 3.8, 13.2, stroke=P["GOLD"], sw=2.2, dash="6 4")
    pl.curve(lambda x: 8.0 - (2.0 / 3.0) * x, 0, 12, stroke=P["GREEN"], sw=3.0)

    pl.vdash(6, 4, color=P["PURPLE"])
    pl.hdash(6, 4, color=P["PURPLE"])
    pl.vdash(3, 6, color=P["MUTED"])
    pl.hdash(3, 6, color=P["MUTED"])

    pl.dot(6, 4, "تعادل (۶، ۴)  U=24", dx=42, dy=-16, color=P["PURPLE"])
    pl.dot(3, 6, "(۳، ۶)  U=18", dx=38, dy=-12, color=P["MUTED"])
    c.text(pl.px(11.6), pl.py(1.8) - 10, "U₁=18", size=9.5, fill=P["MUTED"], ltr=True)
    c.text(pl.px(11.8), pl.py(2.8) - 10, "U₂=24", size=10, fill=P["PURPLE"], ltr=True)
    c.text(pl.px(11.6), pl.py(3.8) - 10, "U₃=36 (غیرممکن)", size=9.5, fill=P["GOLD"])

    c.rect(24, 366, 552, 52, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.2, rx=10)
    c.text(300, 387, "شرط تماس: MRS = MUₓ/MUᵧ = Y/X = Pₓ/Pᵧ = ۲/۳   ⇒   مطلوبیت نهایی هر ریال یکسان است.", size=9.8, fill=P["INK"])
    c.text(300, 406, "در سبد (۳، ۶)، MRS = ۲ از نسبت قیمت ۲/۳ بزرگ‌تر است ← جایگزینی X به‌جای Y مطلوبیت را به ۲۴ می‌رساند.", size=9.3, fill=P["GREEN"], weight="normal")
    save_svg("econ-20-consumer-eq.svg", c.render())

    # 4. econ-20-income-subst.svg: Hicks Decomposition — Normal vs Giffen Goods
    c = Canvas(
        "تفکیک اثر جانشینی (SE) و اثر درآمدی (IE) هیکس در کاهش قیمت X",
        "مقایسهٔ کالای عادی (اثر جانشینی و درآمدی هم‌جهت و مثبت) با کالای گیفن (اثر درآمدی منفی قوی‌تر از اثر جانشینی).",
        h=434,
    )
    c.header(
        "تفکیک اثر جانشینی و اثر درآمدی پس از ارزان شدن کالای X",
        "کاهش Pₓ خط بودجه را به بیرون می‌چرخاند؛ خط جبرانی (خط‌چین) سطح مطلوبیت اولیه را حفظ می‌کند",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "کالای عادی (SE و IE هم‌جهت)", size=11, fill=P["GREEN"])
    p_n = Plot(c, 0, 12, 0, 10, left=344, right=562, top=120, bottom=316)
    p_n.draw_axes([], [], "X", "Y", xfmt=lambda v: "", yfmt=lambda v: "")
    p_n.curve(lambda x: 8 - x, 0, 8, stroke=P["MUTED"], sw=2.0)
    p_n.curve(lambda x: 8 - 0.5 * x, 0, 12, stroke=P["PURPLE"], sw=2.4)
    p_n.curve(lambda x: 5.657 - 0.5 * x, 0, 11.3, stroke=P["GOLD"], sw=1.9, dash="5 4")
    p_n.curve(lambda x: 16.0 / x, 2.0, 11.0, stroke=P["GREEN"], sw=2.2)
    p_n.curve(lambda x: 32.0 / x, 3.6, 11.5, stroke=P["GREEN"], sw=2.2)
    p_n.vdash(4, 4, color=P["MUTED"])
    p_n.vdash(5.66, 2.83, color=P["GOLD"])
    p_n.vdash(8, 4, color=P["PURPLE"])
    p_n.dot(4, 4, "A", dx=0, dy=-12, color=P["MUTED"], ltr=True, pill=False)
    p_n.dot(5.66, 2.83, "B", dx=0, dy=-12, color=P["GOLD"], ltr=True, pill=False)
    p_n.dot(8, 4, "C", dx=0, dy=-12, color=P["PURPLE"], ltr=True, pill=False)
    c.text(p_n.px(4), p_n.py(0) + 15, "XA", size=9, fill=P["MUTED"], ltr=True)
    c.text(p_n.px(5.7), p_n.py(0) + 15, "XB", size=9, fill=P["GOLD"], ltr=True)
    c.text(p_n.px(8.1), p_n.py(0) + 15, "XC", size=9, fill=P["PURPLE"], ltr=True)
    c.text(444, 344, "جانشینی مثبت و اثر درآمدی هم‌جهت (افزایش خرید)", size=8.8, fill=P["GREEN"])

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "کالای گیفن (غلبه‌ٔ اثر درآمدی منفی)", size=11, fill=P["RED"])
    p_g = Plot(c, 0, 12, 0, 10, left=56, right=274, top=120, bottom=316)
    p_g.draw_axes([], [], "X", "Y", xfmt=lambda v: "", yfmt=lambda v: "")
    p_g.curve(lambda x: 8 - x, 0, 8, stroke=P["MUTED"], sw=2.0)
    p_g.curve(lambda x: 8 - 0.5 * x, 0, 12, stroke=P["PURPLE"], sw=2.4)
    p_g.curve(lambda x: 5.657 - 0.5 * x, 0, 11.3, stroke=P["GOLD"], sw=1.9, dash="5 4")
    p_g.curve(lambda x: 16.0 / x, 2.0, 11.0, stroke=P["GREEN"], sw=2.0)
    p_g.curve(lambda x: 4.5 + 10.125 / (x + 2.0), 0.2, 8.5, stroke=P["RED"], sw=2.3)
    p_g.vdash(4, 4, color=P["MUTED"])
    p_g.vdash(5.66, 2.83, color=P["GOLD"])
    p_g.vdash(2.5, 6.75, color=P["RED"])
    p_g.dot(4, 4, "A", dx=0, dy=-12, color=P["MUTED"], ltr=True, pill=False)
    p_g.dot(5.66, 2.83, "B", dx=0, dy=-12, color=P["GOLD"], ltr=True, pill=False)
    p_g.dot(2.5, 6.75, "C", dx=0, dy=-12, color=P["RED"], ltr=True, pill=False)
    c.text(p_g.px(2.4), p_g.py(0) + 15, "XC", size=9, fill=P["RED"], ltr=True)
    c.text(p_g.px(4.1), p_g.py(0) + 15, "XA", size=9, fill=P["MUTED"], ltr=True)
    c.text(p_g.px(5.8), p_g.py(0) + 15, "XB", size=9, fill=P["GOLD"], ltr=True)
    c.text(156, 344, "جانشینی مثبت اما درآمدی منفی و قوی‌تر (کاهش خرید)", size=8.8, fill=P["RED"])

    c.rect(20, 372, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 392, "اثر جانشینی در کاهش قیمت همواره مثبت است. در کالای پست معمولی مصرف نهایی بیش از اولیه و در گیفن کمتر است.", size=9.2, fill=P["INK"], weight="normal")
    c.text(300, 411, "تفاوت مدل‌ها: هیکس مطلوبیت U₁ (منحنی بی‌تفاوتی اولیه) و اسلاتسکی قدرت خرید سبد اولیه A را ثابت نگه می‌دارد.", size=9.2, fill=P["PURPLE"], weight="normal")
    save_svg("econ-20-income-subst.svg", c.render())

    # 5. econ-20-prod-isoquant.svg: 3 Short-Run Production Stages & Isoquant/Isocost Expansion Path
    c = Canvas(
        "مراحل سه‌گانهٔ تولید کوتاه‌مدت و مسیر گسترش بلندمدت بنگاه",
        "نمودار راست: مراحل اول تا سوم تولید برای تابع Q=24L²−L³ و منطقهٔ اقتصادی [۱۲، ۱۶]؛ نمودار چپ: تماس هم‌مقدار با هم‌هزینه و مسیر گسترش K=3L.",
        h=434,
    )
    c.header(
        "تولید متوسط و نهایی در کوتاه‌مدت و تعادل تولیدکننده در بلندمدت",
        "مرحلهٔ اقتصادی تولید از بیشینهٔ AP (برابر با MP) آغاز و در صفر شدن MP (اوج Q) پایان می‌یابد",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "مراحل سه‌گانهٔ تولید (AP = 24L − L²)", size=10.5, fill=P["PURPLE"])
    p_sr = Plot(c, 0, 20, -40, 210, left=350, right=564, top=122, bottom=284)
    c.rect(p_sr.px(12), 122, p_sr.px(16) - p_sr.px(12), 284 - 122, fill=P["SOFT_G"], rx=0)
    p_sr.draw_axes([0, 8, 12, 16, 20], [0, 144, 192], "کار (L)", "AP, MP", zero_line=True)
    p_sr.curve(lambda L: 24 * L - L * L, 0, 20, stroke=P["PURPLE"], sw=2.6)
    p_sr.curve(lambda L: 48 * L - 3 * L * L, 0, 17.3, stroke=P["GREEN"], sw=2.6)
    p_sr.vdash(12, 144, color=P["GOLD"])
    p_sr.dot(8, 192, "اوج MP", dx=0, dy=-12, color=P["GREEN"])
    p_sr.dot(12, 144, "اوج AP", dx=-28, dy=-12, color=P["PURPLE"])
    p_sr.dot(16, 0, "MP=0", dx=18, dy=-12, color=P["RED"], ltr=True)
    c.text(p_sr.px(5), 136, "مرحلهٔ ۱", size=9.2, fill=P["MUTED"])
    c.text(p_sr.px(14), 136, "مرحلهٔ ۲", size=9.2, fill=P["GREEN"])
    c.text(p_sr.px(18.2), 136, "۳", size=9.2, fill=P["RED"])
    c.text(444, 348, "کشش تولید ε = MP/AP: بیش از ۱ در ۱، بین ۰ تا ۱ در ۲", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "هم‌مقدار، هم‌هزینه و مسیر گسترش (Q = LK)", size=10.5, fill=P["GREEN"])
    p_lr = Plot(c, 0, 10, 0, 28, left=62, right=276, top=122, bottom=284)
    p_lr.draw_axes([0, 2, 4, 8], [0, 6, 12, 24], "کار (L)", "سرمایه (K)")
    p_lr.curve(lambda L: 12.0 / L, 0.5, 9.5, stroke=P["MUTED"], sw=1.8, dash="4 3")
    p_lr.curve(lambda L: 48.0 / L, 1.8, 9.5, stroke=P["PURPLE"], sw=2.6)
    p_lr.curve(lambda L: 24.0 - 3.0 * L, 0, 8, stroke=P["GREEN"], sw=2.4)
    p_lr.curve(lambda L: 3.0 * L, 0, 8.8, stroke=P["GOLD"], sw=2.2)
    p_lr.dot(2, 6, "(۲، ۶)", dx=18, dy=-10, color=P["MUTED"])
    p_lr.dot(4, 12, "C=48 (۴، ۱۲)", dx=38, dy=-12, color=P["PURPLE"])
    c.text(p_lr.px(7.6), p_lr.py(23.5), "K=3L", size=9.2, fill=P["GOLD"], anchor="start", ltr=True)
    c.text(156, 348, "در تماس: MRTS = MPₗ/MPₖ = w/r = ۶/۲ = ۳", size=8.8, fill=P["INK"], ltr=False)

    c.rect(20, 372, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 392, "پیوند تولید و هزینه: AVC = w/AP و MC = w/MP ← کمینهٔ AVC درست در بیشینهٔ AP (ابتدای مرحلهٔ ۲) رخ می‌دهد.", size=9.2, fill=P["INK"])
    c.text(300, 411, "آزمون همگنی مقیاس: Q(tL, tK) = tᵃ⁺ᵇQ  (ثابت: 1 = a+b، فزاینده: بیش از ۱، کاهنده: کمتر از ۱).", size=9.2, fill=P["PURPLE"], weight="normal")
    save_svg("econ-20-prod-isoquant.svg", c.render())

    # 6. econ-21-costs-lr.svg: Short-Run Cost Thresholds & LRAC Envelope Curve
    c = Canvas(
        "منحنی‌های هزینهٔ کوتاه‌مدت (تعطیلی و سربه‌سر) و پوش هزینهٔ بلندمدت",
        "نمودار راست: تقاطع هزینهٔ نهایی با کمینهٔ AVC در (۳، ۶) و کمینهٔ ATC در (۴، ۱۵)؛ نمودار چپ: پوش LRAC و صرفه و زیان مقیاس.",
        h=434,
    )
    c.header(
        "روابط هزینه‌های کوتاه‌مدت و منحنی پوش بلندمدت (LRAC)",
        "MC ابتدا AVC (نقطهٔ تعطیلی) و سپس ATC (نقطهٔ سربه‌سر) را از پایین در کمینهٔ خود قطع می‌کند",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "آستانه‌های هزینهٔ کوتاه‌مدت", size=11, fill=P["PURPLE"])
    p_sc = Plot(c, 0, 6.2, 0, 32, left=350, right=564, top=122, bottom=284)
    p_sc.draw_axes([0, 2, 3, 4, 6], [0, 6, 15, 25], "تولید (Q)", "هزینه")
    p_sc.curve(lambda q: (q - 3) ** 2 + 6, 0.2, 6.0, stroke=P["GREEN"], sw=2.4)
    p_sc.curve(lambda q: (q - 3) ** 2 + 6 + 32.0 / q, 1.35, 6.0, stroke=P["PURPLE"], sw=2.6)
    p_sc.curve(lambda q: 3 * q * q - 12 * q + 15, 0.2, 5.2, stroke=P["GOLD"], sw=2.8)
    p_sc.vdash(3, 6, color=P["GREEN"])
    p_sc.vdash(4, 15, color=P["PURPLE"])
    p_sc.dot(3, 6, "تعطیلی (۳، ۶)", dx=-18, dy=15, color=P["GREEN"])
    p_sc.dot(4, 15, "سربه‌سر (۴، ۱۵)", dx=-32, dy=-15, color=P["PURPLE"])
    c.text(p_sc.px(5.1), p_sc.py(29.5), "MC", size=9.2, fill=P["GOLD"], ltr=True)
    c.text(p_sc.px(5.7), p_sc.py(20.5), "ATC", size=9.2, fill=P["PURPLE"], ltr=True)
    c.text(p_sc.px(5.7), p_sc.py(13.5), "AVC", size=9.2, fill=P["GREEN"], ltr=True)
    c.text(444, 348, "ادامهٔ تولید کوتاه‌مدت منوط به پوشش AVC (P از ۶ کمتر نباشد)", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "منحنی پوش بلندمدت (LRAC) و مقیاس", size=11, fill=P["GREEN"])
    p_lc = Plot(c, 0, 12, 0, 26, left=62, right=276, top=122, bottom=284)
    p_lc.draw_axes([0, 3, 6, 9], [0, 8, 16, 24], "ظرفیت / تولید", "متوسط")
    p_lc.curve(lambda q: 8 + 0.35 * (q - 6) ** 2, 0.8, 11.2, stroke=P["PURPLE"], sw=3.0)
    p_lc.curve(lambda q: 11.15 - 2.1 * (q - 3) + 1.2 * (q - 3) ** 2, 0.7, 5.8, stroke=P["MUTED"], sw=1.8, dash="4 3")
    p_lc.curve(lambda q: 8.0 + 1.1 * (q - 6) ** 2, 3.3, 8.7, stroke=P["GOLD"], sw=2.0, dash="4 3")
    p_lc.curve(lambda q: 11.15 + 2.1 * (q - 9) + 1.2 * (q - 9) ** 2, 6.2, 11.3, stroke=P["MUTED"], sw=1.8, dash="4 3")
    p_lc.dot(6, 8, "MES", dx=0, dy=16, color=P["GREEN"], ltr=True)
    c.text(p_lc.px(2.4), p_lc.py(22), "صرفهٔ مقیاس", size=9.0, fill=P["GREEN"])
    c.text(p_lc.px(9.4), p_lc.py(22), "زیان مقیاس", size=9.0, fill=P["RED"])
    c.text(156, 348, "تماس در بخش نزولی، کمینه و صعودی SAC هاست", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 372, 560, 50, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 392, "با هزینهٔ ثابت مثبت، فقط AFC همیشه نزولی است؛ تغییر هزینهٔ ثابت فقط ATC را جابه‌جا کرده، MC و AVC را ثابت نگه می‌دارد.", size=8.3, fill=P["INK"])
    c.text(300, 411, "LRAC در نقطهٔ کمینه (MES) با حداقل SAC کارخانهٔ بهینه مماس است و در سایر سطوح با بخش غیرحداقلی تماس دارد.", size=9.0, fill=P["MUTED"], weight="normal")
    save_svg("econ-21-costs-lr.svg", c.render())

    # 7. econ-21-monopoly-comp.svg: Monopoly vs Perfect Competition & DWL
    c = Canvas(
        "مقایسهٔ تعادل انحصار فروش با رقابت کامل و اتلاف رفاه انحصار",
        "برابری MR=MC در (۱۲، ۶۰) برای انحصار با شاخص لرنر ۰٫۴ در برابر تعادل کارای رقابت کامل P=MC در (۱۸، ۴۸) و مثلث اتلاف رفاه ۷۲.",
        h=430,
    )
    c.header(
        "انحصار تک‌قیمتی در برابر رقابت کامل و قدرت بازار (لرنر)",
        "تقاضا: P = 84 − 2Q  |  درآمد نهایی: MR = 84 − 4Q  |  هزینهٔ نهایی: MC = 12 + 2Q",
    )
    pl = Plot(c, 0, 26, 0, 90, left=76, right=560, top=80, bottom=316)
    pl.draw_axes([0, 12, 18, 21, 24], [0, 12, 36, 48, 60, 84], "مقدار (Q)", "قیمت / هزینه")

    dwl = [(pl.px(12), pl.py(60)), (pl.px(18), pl.py(48)), (pl.px(12), pl.py(36))]
    c.polygon(dwl, fill="#f9d8d4", stroke=P["RED"], sw=1.4)
    c.text(pl.px(14.3), pl.py(49), "DWL = ۷۲", size=10, fill=P["RED"])

    pl.vdash(12, 60, color=P["PURPLE"])
    pl.hdash(12, 60, color=P["PURPLE"])
    pl.hdash(12, 36, color=P["GOLD"])
    pl.vdash(18, 48, color=P["GREEN"])
    pl.hdash(18, 48, color=P["GREEN"])

    pl.curve(lambda q: 84 - 2 * q, 0, 25, stroke=P["PURPLE"], sw=3.0)
    pl.curve(lambda q: 84 - 4 * q, 0, 21, stroke=P["GOLD"], sw=2.6, dash="6 4")
    pl.curve(lambda q: 12 + 2 * q, 0, 25, stroke=P["GREEN"], sw=3.0)

    c.text(pl.px(24.5), pl.py(35) - 10, "D (AR)", size=10, fill=P["PURPLE"], ltr=True)
    c.text(pl.px(20.6), pl.py(5), "MR=0", size=9.5, fill=P["GOLD"], ltr=True)
    c.text(pl.px(24.2), pl.py(60.5) - 10, "MC", size=10, fill=P["GREEN"], ltr=True)

    pl.dot(12, 60, "انحصار (۱۲، ۶۰)", dx=34, dy=-15, color=P["PURPLE"])
    pl.dot(12, 36, "MC = ۳۶", dx=-28, dy=12, color=P["GOLD"], ltr=True)
    pl.dot(18, 48, "رقابت (۱۸، ۴۸)", dx=44, dy=-10, color=P["GREEN"])

    c.rect(24, 366, 552, 52, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 387, "شاخص لرنر: L = (P − MC)/P = (60 − 36)/60 = 0.4 = 1/|ε| ← قدر مطلق کشش برابر ۲٫۵ است.", size=9.8, fill=P["INK"], ltr=False)
    c.text(300, 406, "برای بیشینه‌سازی درآمد (MR = 0) مقدار به ۲۱ می‌رسید، اما با سود کمتر (و گاهی حتی زیان).", size=9.3, fill=P["PURPLE"], weight="normal")
    save_svg("econ-21-monopoly-comp.svg", c.render())

    # 8. econ-21-oligopoly-ext.svg: Sweezy Kinked Demand + Negative Externality & Pigouvian Tax
    c = Canvas(
        "الگوی تقاضای شکستهٔ سوئیزی و آثار خارجی منفی با مالیات پیگو",
        "نمودار راست: شکست تقاضا در (۱۰، ۲۰) و گسست عمودی درآمد نهایی در مدل سوئیزی؛ نمودار چپ: شکاف هزینهٔ نهایی اجتماعی از خصوصی و مالیات پیگو.",
        h=434,
    )
    c.header(
        "تقاضای شکسته در انحصار چندجانبه و اصلاح آثار خارجی منفی",
        "انحصار چندجانبه به واکنش رقیب وابسته است؛ در آثار خارجی منفی بازار بیش از حد بهینهٔ اجتماعی تولید می‌کند",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "تقاضای شکستهٔ سوئیزی (چندجانبه)", size=10.8, fill=P["PURPLE"])
    p_sw = Plot(c, 0, 20, -4, 30, left=350, right=564, top=122, bottom=284)
    p_sw.draw_axes([0, 10, 18], [0, 15, 20, 25], "Q", "P, MR", zero_line=True)
    p_sw.curve(lambda q: 25 - 0.5 * q, 0, 10, stroke=P["PURPLE"], sw=2.8)
    p_sw.curve(lambda q: 40 - 2.0 * q, 10, 19, stroke=P["PURPLE"], sw=2.8)
    p_sw.curve(lambda q: 25 - q, 0, 10, stroke=P["GOLD"], sw=2.2, dash="5 3")
    p_sw.curve(lambda q: 40 - 4 * q, 10, 11, stroke=P["GOLD"], sw=2.2, dash="5 3")
    c.line(p_sw.px(10), p_sw.py(15), p_sw.px(10), p_sw.py(0), stroke=P["GOLD"], sw=1.8, dash="3 3")
    p_sw.curve(lambda q: 3 + 0.3 * q, 2, 16, stroke=P["GREEN"], sw=2.0)
    p_sw.curve(lambda q: 8 + 0.4 * q, 2, 16, stroke=P["RED"], sw=2.0)
    p_sw.dot(10, 20, "شکست (۱۰، ۲۰)", dx=22, dy=-12, color=P["PURPLE"])
    c.text(444, 348, "گسست MR از ۱۵ تا ۰ ← چسبندگی قیمت در تغییر هزینه", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "اثر خارجی منفی و مالیات اصلاحی پیگو", size=10.8, fill=P["RED"])
    p_ex = Plot(c, 0, 16, 0, 24, left=62, right=276, top=122, bottom=284)
    p_ex.draw_axes([0, 6, 10, 12], [0, 12, 16], "Q", "قیمت / هزینه")
    dwl_ex = [(p_ex.px(10), p_ex.py(16)), (p_ex.px(12), p_ex.py(14)), (p_ex.px(12), p_ex.py(18))]
    c.polygon(dwl_ex, fill="#f9d8d4", stroke=P["RED"], sw=1.2)
    p_ex.curve(lambda q: 26 - q, 2, 15.5, stroke=P["PURPLE"], sw=2.5)
    p_ex.curve(lambda q: 2 + q, 0, 15.5, stroke=P["GREEN"], sw=2.5)
    p_ex.curve(lambda q: 6 + q, 0, 15, stroke=P["RED"], sw=2.6)
    p_ex.dot(10, 16, "بهینه (Q*)", dx=-18, dy=-12, color=P["GREEN"])
    p_ex.dot(12, 14, "بازار (Qm)", dx=10, dy=15, color=P["PURPLE"])
    c.text(p_ex.px(4.2), p_ex.py(12.8), "MEC", size=9.0, fill=P["RED"], ltr=True)
    c.text(156, 348, "بازار بیش از Q* تولید می‌کند ← مالیات پیگو = MEC", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 372, 560, 50, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.2, rx=10)
    c.text(300, 392, "ترتیب مقدار در دوقطبی: کارتل/انحصار (کمترین) ← استکلبرگ ← کورنو ← برتراند/رقابت کامل (بیشترین و قیمت = MC)", size=9.0, fill=P["INK"], weight="normal")
    c.text(300, 411, "قضیهٔ کوز: با حقوق مالکیت روشن و هزینهٔ مبادلهٔ صفر، مذاکرهٔ خصوصی بدون مداخلهٔ دولت به کارایی می‌رسد.", size=9.0, fill=P["GREEN"], weight="normal")
    save_svg("econ-21-oligopoly-ext.svg", c.render())

    # 9. econ-22-keynes-is.svg: Keynesian Cross (AE = A + cY) & Derived IS Curve
    c = Canvas(
        "صلیب کینزی و استخراج منحنی تعادل بازار کالا (IS)",
        "چگونگی دو برابر شدن تغییر تولید با افزایش ۲۰ واحدی مخارج مستقل در صلیب کینزی (ضریب ۲) و انتقال افزایش مخارج روی منحنی IS.",
        h=434,
    )
    c.header(
        "از صلیب کینزی (بازار کالا) تا منحنی IS و حالات حدی آن",
        "کاهش نرخ بهره سرمایه‌گذاری را بالا برده، خط مخارج AE را صعود می‌دهد و درآمد تعادلی را افزایش می‌دهد",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "صلیب کینزی (ضریب تکاثر k = ۲)", size=11, fill=P["PURPLE"])
    p_kc = Plot(c, 0, 300, 0, 300, left=350, right=564, top=122, bottom=284)
    p_kc.draw_axes([0, 100, 200, 240], [0, 100, 200, 240], "درآمد (Y)", "AE")
    p_kc.curve(lambda y: y, 0, 295, stroke=P["MUTED"], sw=1.8, dash="4 3")
    p_kc.curve(lambda y: 100 + 0.5 * y, 0, 295, stroke=P["PURPLE"], sw=2.6)
    p_kc.curve(lambda y: 120 + 0.5 * y, 0, 295, stroke=P["GREEN"], sw=2.6)
    p_kc.vdash(200, 200, color=P["PURPLE"])
    p_kc.vdash(240, 240, color=P["GREEN"])
    p_kc.dot(200, 200, "۲۰۰", dx=20, dy=12, color=P["PURPLE"])
    p_kc.dot(240, 240, "۲۴۰", dx=-18, dy=-12, color=P["GREEN"])
    c.text(p_kc.px(44), p_kc.py(262), "۴۵° (Y=AE)", size=8.8, fill=P["MUTED"])
    c.text(444, 348, "افزایش مستقل ۲۰ واحد ← افزایش تعادلی ۴۰ واحد", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "منحنی IS (تعادل بازار کالا)", size=11, fill=P["GREEN"])
    p_is = Plot(c, 0, 300, 0, 15, left=62, right=276, top=122, bottom=284)
    p_is.draw_axes([0, 120, 200, 240], [0, 4, 8, 12], "درآمد (Y)", "بهره (i)")
    p_is.curve(lambda y: 12 - y / 20.0, 0, 240, stroke=P["PURPLE"], sw=2.6)
    p_is.curve(lambda y: 14 - y / 20.0, 0, 280, stroke=P["GREEN"], sw=2.4, dash="5 3")
    c.line(p_is.px(120), p_is.py(0), p_is.px(120), p_is.py(13.5), stroke=P["GOLD"], sw=2.0, dash="3 3")
    p_is.dot(200, 2, "IS₀", dx=-14, dy=-15, color=P["PURPLE"], ltr=True)
    p_is.dot(240, 2, "IS₁", dx=12, dy=-15, color=P["GREEN"], ltr=True)
    c.text(p_is.px(138), p_is.py(12.2), "IS عمودی (b=0)", size=8.8, fill=P["GOLD"])
    c.text(156, 348, "افزایش خرید دولت یا صادرات IS را به راست می‌برد", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 372, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 392, "شیب مخارج داخلی z = c(1 − t) + v − m  ←  ضریب تکاثر k = 1/(1 − z)  و  بودجهٔ متوازن = (1 − c)/(1 − z)", size=9.2, fill=P["INK"], ltr=False)
    c.text(300, 411, "افزایش نرخ مالیات t یا میل به واردات m، شیب z و ضریب k را کوچک‌تر و منحنی IS را پرشیب‌تر می‌کند.", size=9.1, fill=P["PURPLE"], weight="normal")
    save_svg("econ-22-keynes-is.svg", c.render())

    # 10. econ-22-consumption-open.svg: Short-Run Keynes vs Kuznets Consumption & Open Economy Trade Balance
    c = Canvas(
        "نظریه‌های مصرف (کینز در برابر کوزنتس) و تعادل تراز تجاری در اقتصاد باز",
        "نمودار راست: مقایسهٔ تابع مصرف کوتاه‌مدت کینزی با روند بلندمدت از مبدأ کوزنتس؛ نمودار چپ: توازن تجاری و اثر افزایش صادرات ۲۰ واحدی.",
        h=434,
    )
    c.header(
        "تابع مصرف کوتاه‌مدت و بلندمدت + تولید و تراز تجاری اقتصاد باز",
        "در کوتاه‌مدت APC با رشد درآمد کم می‌شود؛ در اقتصاد باز توازن تجاری و تعادل تولید دو نقطهٔ متفاوت‌اند",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "مصرف کوتاه‌مدت و بلندمدت (کوزنتس)", size=10.8, fill=P["PURPLE"])
    p_co = Plot(c, 0, 120, 0, 120, left=350, right=564, top=122, bottom=284)
    p_co.draw_axes([0, 40, 80, 120], [0, 30, 80, 110], "Yd", "C")
    p_co.curve(lambda y: 0.85 * y, 0, 118, stroke=P["GREEN"], sw=2.6)
    p_co.curve(lambda y: 20 + 0.6 * y, 0, 118, stroke=P["PURPLE"], sw=2.4)
    p_co.curve(lambda y: 35 + 0.6 * y, 10, 118, stroke=P["GOLD"], sw=2.0, dash="4 3")
    p_co.dot(80, 68, "APC=0.85", dx=18, dy=15, color=P["GREEN"], ltr=True)
    c.text(p_co.px(32), p_co.py(85), "بلندمدت (از مبدأ)", size=8.8, fill=P["GREEN"])
    c.text(444, 348, "در بلندمدت عرض از مبدأ (ثروت/عادت) جابه‌جا می‌شود", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "تراز تجاری و تولید تعادلی (اقتصاد باز)", size=10.8, fill=P["GREEN"])
    p_op = Plot(c, 0, 360, 0, 110, left=62, right=276, top=122, bottom=284)
    p_op.draw_axes([0, 200, 280, 360], [0, 10, 60, 80, 100], "درآمد (Y)", "X, M")
    p_op.curve(lambda y: 10 + 0.25 * y, 0, 360, stroke=P["PURPLE"], sw=2.6)
    p_op.curve(lambda y: 60, 0, 355, stroke=P["GREEN"], sw=2.4)
    p_op.curve(lambda y: 80, 0, 355, stroke=P["GOLD"], sw=2.4, dash="5 3")
    p_op.dot(200, 60, "توازن ۲۰۰", dx=12, dy=17, color=P["GREEN"])
    p_op.dot(240, 70, "تعادل ۲۴۰", dx=-28, dy=-12, color=P["PURPLE"])
    p_op.dot(280, 80, "توازن ۲۸۰", dx=12, dy=-14, color=P["GOLD"])
    c.text(156, 348, "صادرات +۲۰؛ در Y*=240 مازاد تجاری ۱۰ است", size=8.8, fill=P["INK"], weight="normal")

    c.rect(20, 372, 560, 50, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 392, "هویت شکاف دوقلو: (S − I) + (T − G) = X − M ← پیوند پس‌انداز خصوصی و کسری بودجه با خالص صادرات.", size=9.2, fill=P["INK"], ltr=False)
    c.text(300, 411, "شرط مارشال-لرنر: کاهش ارزش پول تراز تجاری را بهبود می‌دهد وقتی مجموع کشش صادرات و واردات بیش از یک باشد (منحنی J).", size=8.9, fill=P["MUTED"], weight="normal")
    save_svg("econ-22-consumption-open.svg", c.render())

    # 11. econ-23-islm-policy.svg: IS-LM Equilibrium, Fiscal Expansion & Crowding Out
    c = Canvas(
        "تعادل هم‌زمان بازار کالا و پول (IS-LM) و اثر برون‌رانی (Crowding Out)",
        "گسترش مخارج دولت IS را به IS₁ می‌برد؛ بدون افزایش نرخ بهره درآمد به ۱۸۰ می‌رسید، اما بالا رفتن نرخ بهره از ۶٪ به ۷٫۵٪ سرمایه‌گذاری را ۱۵ واحد کم کرده و درآمد را در ۱۵۰ نگه می‌دارد.",
        h=430,
    )
    c.header(
        "تحلیل یکپارچهٔ IS − LM و اثر برون‌رانی سیاست مالی",
        "IS₀: i = 12 − Y/20  |  LM₀: i = Y/20  |  انبساط مالی (+۳۰): IS₁: i = 15 − Y/20",
    )
    pl = Plot(c, 0, 260, 0, 16, left=76, right=560, top=80, bottom=316)
    pl.draw_axes([0, 60, 120, 150, 180, 240], [0, 4, 6, 7.5, 12, 15], "درآمد ملی (Y)", "نرخ بهره (i %)")
    pl.curve(lambda y: 12 - y / 20.0, 0, 240, stroke=P["PURPLE"], sw=3.0)
    pl.curve(lambda y: 15 - y / 20.0, 0, 255, stroke=P["GOLD"], sw=2.8, dash="6 4")
    pl.curve(lambda y: y / 20.0, 0, 255, stroke=P["GREEN"], sw=3.0)

    pl.vdash(120, 6, color=P["PURPLE"])
    pl.hdash(120, 6, color=P["PURPLE"])
    pl.vdash(150, 7.5, color=P["RED"])
    pl.hdash(150, 7.5, color=P["RED"])
    pl.vdash(180, 6, color=P["MUTED"])

    c.line(pl.px(120), pl.py(1.8), pl.px(150), pl.py(1.8), stroke=P["GREEN"], sw=2.5, marker_end="arrG")
    c.text(pl.px(135), pl.py(1.8) - 8, "خالص +۳۰", size=9.2, fill=P["GREEN"])
    c.line(pl.px(180), pl.py(3.8), pl.px(150), pl.py(3.8), stroke=P["RED"], sw=2.4, marker_end="arrP")
    c.pill_text(pl.px(168), pl.py(4.7), "برون‌رانی ۳۰", size=9.2, fill=P["RED"])

    pl.dot(120, 6, "E₀ (۱۲۰، ۶٪)", dx=-32, dy=-13, color=P["PURPLE"])
    pl.dot(150, 7.5, "E₁ (۱۵۰، ۷٫۵٪)", dx=14, dy=-16, color=P["RED"])
    pl.dot(180, 6, "(۱۸۰، ۶٪)", dx=30, dy=15, color=P["MUTED"])
    c.text(pl.px(230), pl.py(11.8) - 10, "LM₀", size=11, fill=P["GREEN"], ltr=True)
    c.text(pl.px(222), pl.py(1.8) - 10, "IS₀", size=11, fill=P["PURPLE"], ltr=True)
    c.text(pl.px(242), pl.py(3.4) - 10, "IS₁", size=11, fill=P["GOLD"], ltr=True)

    c.rect(24, 366, 552, 52, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.2, rx=10)
    c.text(300, 387, "برای تثبیت بهره در ۶٪ پس از انبساط مالی، بانک مرکزی باید ماندهٔ واقعی پول را ۳۰ واحد بالا ببرد (Y = ۱۸۰).", size=9.2, fill=P["INK"], weight="normal")
    c.text(300, 406, "در تله نقدینگی (LM افقی): برون‌رانی صفر و سیاست مالی قوی است؛ در LM عمودی: برون‌رانی ۱۰۰٪ و مالی بی‌اثر است.", size=9.1, fill=P["GREEN"], weight="normal")
    save_svg("econ-23-islm-policy.svg", c.render())

    # 12. econ-23-money-adas.svg: 3 LM Regions (Liquidity Trap vs Classical) & AD-SRAS-LRAS Shocks
    c = Canvas(
        "سه ناحیهٔ منحنی LM و الگوی تقاضای کل و عرضهٔ کل (AD − AS)",
        "نمودار راست: مقایسهٔ دام نقدینگی کینزی و ناحیهٔ کلاسیک روی LM؛ نمودار چپ: تفاوت تورم فشار تقاضا با رکود تورمی فشار هزینه در AD − AS.",
        h=434,
    )
    c.header(
        "کارایی سیاست پولی و مالی در نواحی LM و شوک‌های تقاضا و عرضهٔ کل",
        "عرضهٔ پول اضافه در دام نقدینگی جذب نقدینگی می‌شود؛ شوک منفی عرضه قیمت را بالا و تولید را پایین می‌آورد",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "سه ناحیهٔ منحنی LM و اثر سیاست‌ها", size=10.8, fill=P["PURPLE"])
    p_lm = Plot(c, 0, 12, 0, 14, left=350, right=564, top=122, bottom=284)
    p_lm.draw_axes([0, 3, 8], [0, 2, 8], "درآمد (Y)", "بهره (i)")
    p_lm.curve(lambda y: 2.0, 0.2, 3.0, stroke=P["PURPLE"], sw=2.8)
    p_lm.curve(lambda y: 2.0 + 0.12 * (y - 3.0) ** 2 + 0.4 * (y - 3.0), 3.0, 8.0, stroke=P["PURPLE"], sw=2.8)
    c.line(p_lm.px(8), p_lm.py(7.0), p_lm.px(8), p_lm.py(13), stroke=P["PURPLE"], sw=2.8)
    p_lm.curve(lambda y: 2.0, 0.2, 5.0, stroke=P["GREEN"], sw=2.0, dash="4 3")
    p_lm.curve(lambda y: 2.0 + 0.12 * (y - 5.0) ** 2 + 0.4 * (y - 5.0), 5.0, 10.0, stroke=P["GREEN"], sw=2.0, dash="4 3")
    c.line(p_lm.px(10), p_lm.py(7.0), p_lm.px(10), p_lm.py(13), stroke=P["GREEN"], sw=2.0, dash="4 3")
    c.text(p_lm.px(1.6), p_lm.py(3.5), "دام نقدینگی", size=8.6, fill=P["RED"])
    c.text(p_lm.px(5.2), p_lm.py(6.0), "میانی", size=8.6, fill=P["PURPLE"])
    c.text(p_lm.px(9.6), p_lm.py(12.2), "کلاسیک", size=8.6, fill=P["GREEN"])
    c.text(444, 348, "توسعهٔ پولی فقط بخش میانی و کلاسیک را به راست می‌برد", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "الگوی AD − SRAS − LRAS (رکود تورمی)", size=10.5, fill=P["RED"])
    p_ad = Plot(c, 0, 14, 0, 20, left=62, right=276, top=122, bottom=284)
    p_ad.draw_axes([0, 5.4, 7], [0, 8, 10], "تولید (Y)", "قیمت (P)")
    c.line(p_ad.px(7), p_ad.py(0), p_ad.px(7), p_ad.py(18), stroke=P["GREEN"], sw=2.2, dash="5 3")
    c.text(p_ad.px(7.4), p_ad.py(17.5), "LRAS=Y*", size=8.6, fill=P["GREEN"], anchor="start", ltr=True)
    p_ad.curve(lambda y: 16 - 1.14 * y, 1.5, 13, stroke=P["PURPLE"], sw=2.6)
    p_ad.curve(lambda y: 1 + y, 0.5, 12.5, stroke=P["GOLD"], sw=2.5)
    p_ad.curve(lambda y: 4.5 + y, 0.5, 11.5, stroke=P["RED"], sw=2.5, dash="5 3")
    p_ad.dot(7, 8, "E₀", dx=12, dy=12, color=P["PURPLE"], ltr=True)
    p_ad.dot(5.37, 9.87, "رکود تورمی", dx=-10, dy=-14, color=P["RED"])
    c.text(156, 348, "انتقال SRAS به چپ: تورم هم‌زمان با افت تولید", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 372, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 392, "تغییر قیمت‌ها: افزایش P ماندهٔ واقعی M/P را کم و LM را به چپ می‌برد؛ با اثر پیگو (ثروت واقعی) IS نیز به چپ می‌رود.", size=9.0, fill=P["INK"], weight="normal")
    c.text(300, 411, "شوک مثبت تقاضا: در کوتاه‌مدت Y و P صعود می‌کنند؛ در بلندمدت تعدیل مزد SRAS را به چپ برده و Y به Y* برمی‌گردد.", size=8.9, fill=P["PURPLE"], weight="normal")
    save_svg("econ-23-money-adas.svg", c.render())

    # 13. econ-23-phillips-unemp.svg: Short-Run vs Long-Run Phillips Curve & Expectations Shift
    c = Canvas(
        "منحنی فیلیپس کوتاه‌مدت، تعدیل انتظارات و نرخ طبیعی بیکاری",
        "رابطهٔ معکوس تورم و بیکاری روی منحنی فیلیپس کوتاه‌مدت با انتظارات ثابت و جابه‌جایی به سمت بالا با تعدیل انتظارات که منحنی بلندمدت عمودی در نرخ طبیعی ۶٪ را می‌سازد.",
        h=430,
    )
    c.header(
        "مبادلهٔ کوتاه‌مدت تورم و بیکاری در برابر منحنی بلندمدت (LRPC)",
        "در نرخ طبیعی بیکاری (uₙ = ۶٪)، تورم واقعی برابر تورم مورد انتظار (π = πᵉ) است",
    )
    pl = Plot(c, 1, 11, 0, 14, left=76, right=560, top=80, bottom=316)
    pl.draw_axes([2, 4, 6, 8, 10], [0, 4, 6, 8, 12], "نرخ بیکاری (u %)", "نرخ تورم (π %)")

    c.line(pl.px(6), pl.py(0), pl.px(6), pl.py(13.0), stroke=P["GREEN"], sw=2.8, dash="6 4")
    c.pill_text(pl.px(6.0), pl.py(12.2), "LRPC (uₙ = ۶٪)", size=9.8, fill=P["GREEN"])

    pl.curve(lambda u: 24.0 / u, 2.2, 10.5, stroke=P["PURPLE"], sw=3.0)
    pl.curve(lambda u: 24.0 / u + 4.0, 2.8, 10.5, stroke=P["GOLD"], sw=2.8)

    c.line(pl.px(5.85), pl.py(4.15), pl.px(4.15), pl.py(5.85), stroke=P["PURPLE"], sw=2.2, marker_end="arrP")
    c.line(pl.px(4.15), pl.py(6.15), pl.px(5.85), pl.py(7.85), stroke=P["GOLD"], sw=2.2, marker_end="arrY")

    pl.dot(6, 4, "A (π=πᵉ=۴٪)", dx=44, dy=12, color=P["PURPLE"])
    pl.dot(4, 6, "B (شگفتی تورمی)", dx=-42, dy=-12, color=P["RED"])
    pl.dot(6, 8, "C (π=πᵉ=۸٪)", dx=44, dy=-12, color=P["GOLD"])

    c.text(pl.px(9.4), pl.py(1.8), "SRPC₁ (πᵉ=۴٪)", size=9.8, fill=P["PURPLE"])
    c.text(pl.px(9.2), pl.py(5.6), "SRPC₂ (πᵉ=۸٪)", size=9.8, fill=P["GOLD"])

    c.rect(24, 366, 552, 52, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 387, "انتظارات تطبیقی: سیاست انبساطی موقتاً بیکاری را کم می‌کند (از A به B) و پس از تعدیل انتظارات به C و نرخ uₙ برمی‌گردد.", size=8.9, fill=P["INK"], weight="normal")
    c.text(300, 406, "انتظارات عقلایی (لوکاس): سیاست قابل‌پیش‌بینی مستقیم به C می‌پرد؛ ماندگاری بیکاری می‌تواند نرخ طبیعی uₙ را جابه‌جا کند.", size=8.9, fill=P["MUTED"], weight="normal")
    save_svg("econ-23-phillips-unemp.svg", c.render())
