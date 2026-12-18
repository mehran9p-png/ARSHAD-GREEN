"""Mathematically verified SVG figures for Subject 7: Financial & Cost Accounting."""


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. acct-38-cycle.svg: 8-Step Accounting Cycle & Temporary vs Permanent Closing Flow
    c = Canvas(
        "چرخهٔ هشت‌مرحله‌ای حسابداری و بستن حساب‌های موقت",
        "فرآیند حسابداری از شناسایی رویداد و ثبت روزنامه تا تعدیلات پایان دوره، بستن حساب‌های موقت به خلاصهٔ سود و زیان و انتقال حساب‌های دائمی با تراز اختتامیه.",
    )
    c.header("چرخهٔ کامل حسابداری از رویداد تا بستن حساب‌ها", "حساب‌های موقت صفر می‌شوند؛ حساب‌های دائمی (از جمله پیش‌پرداخت و انباشته‌ها) به سال بعد می‌روند")
    # Row 1 (right to left visually in RTL reading order: step 1 at right -> step 4 at left)
    steps_r1 = [
        ("۱. شناسایی رویداد", "مدارک مثبت و تفکیک شخصیت", P["SOFT_P"], P["PURPLE"]),
        ("۲. دفتر روزنامه", "ثبت دوطرفه به ترتیب تاریخ", P["SOFT_P"], P["PURPLE"]),
        ("۳. انتقال به دفتر کل", "استخراج مانده در حساب T", P["SOFT_G"], P["GREEN"]),
        ("۴. تراز آزمایشی اول", "کنترل برابری بدهکار و بستانکار", P["SOFT_G"], P["GREEN"]),
    ]
    xs_rtl = [446, 306, 166, 26]
    for (t, s, bg, st), x in zip(steps_r1, xs_rtl):
        c.box_label(x, 82, 128, 68, t, s, fill=bg, stroke=st, tsize=11.5, ssize=9.5)
    for x1, x2 in [(446, 434), (306, 294), (166, 154)]:
        c.line(x1, 116, x2, 116, stroke=P["PURPLE"], sw=2.2, marker_end="arrP")
    # Step 4 down to Step 5 (left column down)
    c.line(90, 150, 90, 184, stroke=P["GOLD"], sw=2.2, marker_end="arrY")

    # Row 2 (left to right step 5..8: x=26 -> 166 -> 306 -> 446)
    steps_r2 = [
        ("۵. ثبت‌های تعدیلی", "انتقالی‌ها، تعهدی‌ها و استهلاک", P["SOFT_Y"], P["GOLD"]),
        ("۶. تراز تعدیل‌شده", "مبنای مستقیم صورت‌های مالی", P["SOFT_Y"], P["GOLD"]),
        ("۷. صورت‌های مالی", "سود و زیان و وضعیت مالی", P["SOFT_G"], P["GREEN"]),
        ("۸. بستن و افتتاحیه", "بستن موقت‌ها و انتقال دائمی‌ها", P["SOFT_P"], P["PURPLE"]),
    ]
    xs_ltr = [26, 166, 306, 446]
    for (t, s, bg, st), x in zip(steps_r2, xs_ltr):
        c.box_label(x, 184, 128, 68, t, s, fill=bg, stroke=st, tsize=11.5, ssize=9.5)
    for x1, x2 in [(154, 166), (294, 306), (434, 446)]:
        c.line(x1, 218, x2, 218, stroke=P["GOLD"], sw=2.2, marker_end="arrY")

    # Bottom Closing Diagram: Temporary vs Permanent Accounts
    c.rect(26, 272, 266, 126, fill=P["CARD"], stroke=P["PURPLE"], sw=1.6, rx=12)
    c.text(159, 294, "حساب‌های دائمی (ترازنامه‌ای)", size=12, fill=P["PURPLE"])
    c.text(159, 318, "• دارایی‌ها و کاهنده‌ها (بانک، استهلاک انباشته)", size=10, fill=P["INK"], weight="normal")
    c.text(159, 340, "• بدهی‌ها (پرداختنی، پیش‌دریافت، وام)", size=10, fill=P["INK"], weight="normal")
    c.text(159, 362, "• حقوق مالکانه (سرمایه، اندوخته، سود انباشته)", size=10, fill=P["INK"], weight="normal")
    c.text(159, 384, "با تراز اختتامیه به سال بعد منتقل می‌شوند", size=10, fill=P["PURPLE"])

    c.rect(308, 272, 266, 126, fill=P["CARD"], stroke=P["GREEN"], sw=1.6, rx=12)
    c.text(441, 294, "حساب‌های موقت (عملکرد و برداشت)", size=12, fill=P["GREEN"])
    c.text(441, 318, "• درآمدها و فروش ← بسته به خلاصهٔ سود و زیان", size=10, fill=P["INK"], weight="normal")
    c.text(441, 340, "• هزینه‌ها، زیان و بهای فروش ← بسته به خلاصه", size=10, fill=P["INK"], weight="normal")
    c.text(441, 362, "• برداشت / سود تقسیمی ← مستقیم به سرمایه/انباشته", size=10, fill=P["RED"], weight="normal")
    c.text(441, 384, "مانده پس از بستن دقیقاً صفر است", size=10, fill=P["GREEN"])
    save_svg("acct-38-cycle.svg", c.render())

    # 2. acct-38-equation-taccount.svg: Accounting Equation + Normal Balances Matrix
    c = Canvas(
        "معادلهٔ بسط‌یافتهٔ حسابداری و جهت افزایش ماندهٔ حساب‌ها",
        "معادلهٔ حسابداری (دارایی مساوی بدهی به‌علاوهٔ حقوق مالکانه)، رابطهٔ تغییر سرمایه با سود و برداشت، و جدول ماندهٔ عادی و خلاف حساب‌ها.",
    )
    c.header("معادلهٔ بسط‌یافتهٔ حسابداری و قانون بدهکار و بستانکار", "برای هر گروه حساب، افزایش در سمت ماندهٔ عادی و کاهش در سمت مقابل ثبت می‌شود")
    c.rect(24, 74, 552, 92, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.6, rx=12)
    c.text(300, 96, "A  =  L  +  E₀  +  I  +  (Rev − Exp)  −  W", size=14, fill=P["PURPLE"], ltr=True)
    c.text(300, 122, "دارایی = بدهی + سرمایهٔ اول + آورده + (درآمد − هزینه) − برداشت", size=11.5, fill=P["INK"])
    c.text(300, 148, "در نتیجه: سود خالص (N) = (دارایی پایان − بدهی پایان) − (دارایی اول − بدهی اول) − آورده + برداشت", size=10.5, fill=P["MUTED"], weight="normal")

    rows = [
        ("دارایی (بانک، پیش‌پرداخت، دریافتنی)", "بدهکار (+)", "بستانکار (−)", "بدهکار"),
        ("کاهندهٔ دارایی (استهلاک انباشته، ذخیره)", "بستانکار (+)", "بدهکار (−)", "بستانکار"),
        ("بدهی (حساب پرداختنی، وام، پیش‌دریافت)", "بستانکار (+)", "بدهکار (−)", "بستانکار"),
        ("حقوق مالکانه (سرمایه، صرف، سود انباشته)", "بستانکار (+)", "بدهکار (−)", "بستانکار"),
        ("کاهندهٔ حقوق (برداشت، سهام خزانه)", "بدهکار (+)", "بستانکار (−)", "بدهکار"),
        ("درآمدها و سودهای عملیاتی و غیرعملیاتی", "بستانکار (+)", "بدهکار (−)", "بستانکار"),
        ("هزینه‌ها، زیان‌ها و برگشت از فروش", "بدهکار (+)", "بستانکار (−)", "بدهکار"),
    ]
    c.table(
        24,
        178,
        552,
        24,
        rows,
        col_widths=[256, 98, 98, 100],
        header=("گروه حساب و نمونه‌ها", "ثبت افزایش", "ثبت کاهش", "ماندهٔ عادی"),
        fills=[P["CARD"], P["SOFT_Y"], P["SOFT_G"], P["SOFT_P"], P["SOFT_Y"], P["SOFT_G"], P["CARD"]],
        font_size=9.5,
    )
    save_svg("acct-38-equation-taccount.svg", c.render())

    # 3. acct-39-bank-rec.svg: Two-Column Bank Reconciliation Structure
    c = Canvas(
        "ساختار دوسطونی صورت مغایرت بانکی و اصلاحات دفتر",
        "در صورت مغایرت دوطرفه، اختلاف‌های زمانی (واریز در راه و چک معوق) و اشتباه بانک سمت صورت‌حساب بانک و برداشت مستقیم/کارمزد/چک برگشتی سمت دفتر شرکت اصلاح می‌شوند.",
    )
    c.header("صورت مغایرت بانکی دوطرفه: چه چیز سمت بانک و چه چیز سمت دفتر می‌آید؟", "تنها اقلامی که در سمت دفتر شرکت وارد می‌شوند به ثبت اصلاحی در دفتر روزنامه نیاز دارند")
    c.rect(24, 76, 268, 250, fill=P["CARD"], stroke=P["GREEN"], sw=1.8, rx=14)
    c.text(158, 100, "سمت دفتر شرکت (نیازمند ثبت روزنامه)", size=11.5, fill=P["GREEN"])
    c.box_label(38, 114, 240, 56, "+ افزایش در دفتر (بدهکار بانک)", "وصول مستقیم طلب توسط بانک\nبهرهٔ بستانکاری و خطای کسر اضافه در دفتر", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11, ssize=9.5)
    c.box_label(38, 180, 240, 62, "− کاهش در دفتر (بستانکار بانک)", "چک برگشتی مشتری (بدهکار دریافتنی)\nکارمزد بانک و خطای ثبت بیشتر پرداخت", fill=P["SOFT_Y"], stroke=P["RED"], tsize=11, ssize=9.5)
    c.box_label(38, 252, 240, 58, "ماندهٔ واقعی نقد پس از اصلاح", "گزارش‌شده در صورت وضعیت مالی", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.5, ssize=10)

    c.rect(308, 76, 268, 250, fill=P["CARD"], stroke=P["PURPLE"], sw=1.8, rx=14)
    c.text(442, 100, "سمت صورت‌حساب بانک (بدون ثبت دفتر)", size=11.5, fill=P["PURPLE"])
    c.box_label(322, 114, 240, 56, "+ اضافه به صورت‌حساب بانک", "وجوه واریزی در راه (در دفتر ثبت شده)\nخطای بانک در کسر مبلغ اضافه", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11, ssize=9.5)
    c.box_label(322, 180, 240, 62, "− کسر از صورت‌حساب بانک", "چک‌های معوق پرداختی (در دست دارنده)\nخطای بانک در واریز اشتباهی", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11, ssize=9.5)
    c.box_label(322, 252, 240, 58, "ماندهٔ تعدیل‌شدهٔ صورت‌حساب", "باید دقیقاً برابر ماندهٔ واقعی دفتر شود", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.5, ssize=10)

    c.rect(24, 340, 552, 58, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(300, 364, "رابطهٔ کلیدی کشف اختلاف:   بانک + تعدیل خالص بانک = دفتر + تعدیل خالص دفتر", size=11.5, fill=P["INK"])
    c.text(300, 384, "چک معوق یا واریز در راه هرگز دوباره به حساب‌های دفتر شرکت ثبت نمی‌شود", size=10.5, fill=P["PURPLE"])
    save_svg("acct-39-bank-rec.svg", c.render())

    # 4. acct-39-depreciation.svg: Exact Book Value Decay Curves (Cost=500, Salvage=50, Life=5)
    cost, salv, life = 500.0, 50.0, 5
    bv_sl = [cost - t * (cost - salv) / life for t in range(life + 1)]
    syd_den = life * (life + 1) / 2  # 15
    bv_syd = [cost]
    for t in range(1, life + 1):
        dep = (cost - salv) * (life - t + 1) / syd_den
        bv_syd.append(bv_syd[-1] - dep)
    bv_ddb = [cost]
    rate_ddb = 2.0 / life  # 0.40
    for _ in range(1, life + 1):
        cur = bv_ddb[-1]
        dep = min(cur * rate_ddb, cur - salv)
        bv_ddb.append(cur - dep)
    assert abs(bv_sl[-1] - 50) < 1e-6 and abs(bv_syd[-1] - 50) < 1e-6 and abs(bv_ddb[-1] - 50) < 1e-6
    assert abs(bv_ddb[1] - 300) < 1e-6 and abs(bv_ddb[2] - 180) < 1e-6 and abs(bv_ddb[3] - 108) < 1e-6

    c = Canvas(
        "مقایسهٔ ارزش دفتری دارایی ثابت در سه روش استهلاک",
        "کاهش ارزش دفتری دارایی با بهای تمام‌شدهٔ ۵۰۰، ارزش اسقاط ۵۰ و عمر مفید ۵ سال در روش‌های خط مستقیم، مجموع سنوات و نزولی مضاعف که در سال آخر همگی به ۵۰ می‌رسند.",
    )
    c.header("کاهش ارزش دفتری در خط مستقیم، مجموع سنوات و نزولی مضاعف", "در نزولی مضاعف افت آغازین سریع‌تر است، اما کل استهلاک انباشته در همهٔ روش‌ها ۴۵۰ است")
    pl = Plot(c, 0, 5, 0, 550, left=76, right=558, top=86, bottom=342)
    pl.draw_axes([0, 1, 2, 3, 4, 5], [0, 50, 150, 300, 450, 500], "سال سپری‌شده از بهره‌برداری", "ارزش دفتری پایان سال")
    c.line(pl.px(0), pl.py(50), pl.px(5), pl.py(50), stroke=P["MUTED"], sw=1.8, dash="5 4")
    c.polyline([(pl.px(t), pl.py(v)) for t, v in enumerate(bv_sl)], stroke=P["GREEN"], sw=3.2)
    c.polyline([(pl.px(t), pl.py(v)) for t, v in enumerate(bv_syd)], stroke=P["GOLD"], sw=3.0, dash="6 4")
    c.polyline([(pl.px(t), pl.py(v)) for t, v in enumerate(bv_ddb)], stroke=P["PURPLE"], sw=3.4)
    for t in range(6):
        c.circle(pl.px(t), pl.py(bv_sl[t]), r=4.2, fill=P["GREEN"])
        c.circle(pl.px(t), pl.py(bv_ddb[t]), r=4.2, fill=P["PURPLE"])
    c.pill_text(320, 152, "خط مستقیم (۹۰ در هر سال)", size=11, fill=P["GREEN"])
    c.pill_text(218, 224, "مجموع سنوات (۱۵۰، ۱۲۰، ...)", size=10.5, fill=P["GOLD"])
    c.pill_text(182, 294, "نزولی مضاعف (۴۰٪ روی مانده)", size=11, fill=P["PURPLE"])
    c.pill_text(442, 314, "کف ارزش اسقاط = ۵۰", size=10.5, fill=P["MUTED"])
    save_svg("acct-39-depreciation.svg", c.render())

    # 5. acct-40-inventory-flow.svg: FIFO vs Weighted Average vs LIFO in Inflation
    # Base example: Beg 30@8=240, Buy 70@12=840 -> GAS=1080 (100u), Sell 60u@15=900 -> End 40u
    # FIFO: COGS=600, EI=480, GP=300; WA: COGS=648, EI=432, GP=252; LIFO: COGS=720, EI=360, GP=180
    c = Canvas(
        "مقایسهٔ سه فرض گردش بهای موجودی در شرایط تورم",
        "توزیع بهای آماده برای فروش ۱۰۸۰ (شامل ۳۰ عدد به نرخ ۸ و ۷۰ عدد به نرخ ۱۲) بین ۶۰ عدد فروش‌رفته و ۴۰ عدد موجودی پایان در روش‌های FIFO، میانگین و LIFO.",
    )
    c.header("توزیع بهای آماده برای فروش (۱۰۸۰) بین بهای فروش‌رفته و موجودی پایان در تورم", "در قیمت‌های صعودی: سود و موجودی پایان FIFO بیشترین و سود LIFO کمترین است")
    # Bar chart comparison out of total 1080
    bars = [
        ("اولین صادره از اولین وارده (FIFO)", 600, 480, 300, P["GREEN"], 108),
        ("میانگین موزون ادواری (WA)", 648, 432, 252, P["PURPLE"], 188),
        ("اولین صادره از آخرین وارده (LIFO)", 720, 360, 180, P["GOLD"], 268),
    ]
    # Scale: x=26..370 spans 1080 total value (w=344)
    scale = 330.0 / 1080.0
    x0 = 32.0
    for name, cogs, ei, gp, col, y in bars:
        c.text(572, y + 18, name, size=11, fill=col, anchor="start")
        c.text(572, y + 36, f"سود ناخالص = {fa(gp)}", size=10.5, fill=P["INK"], anchor="start")
        w_cogs = cogs * scale
        w_ei = ei * scale
        c.rect(x0, y, w_cogs, 40, fill=col, stroke="none", rx=6, opacity=0.88)
        c.rect(x0 + w_cogs + 4, y, w_ei, 40, fill=P["SOFT_P"], stroke=col, sw=1.5, rx=6)
        c.text(x0 + w_cogs / 2, y + 24, f"بهای فروش {fa(cogs)}", size=10, fill="white")
        c.text(x0 + w_cogs + 4 + w_ei / 2, y + 24, f"پایان {fa(ei)}", size=10, fill=col)

    c.rect(28, 344, 544, 54, fill=P["CARD"], stroke=P["GRID"], sw=1.4, rx=10)
    c.text(300, 366, "در تورم: بهای فروش در LIFO بیشترین و در FIFO کمترین است؛ سود و پایان دقیقاً برعکس", size=10.5, fill=P["INK"])
    c.text(300, 386, "توجه: استاندارد حسابداری شمارهٔ ۸ ایران روش LIFO را برای گزارشگری مجاز نمی‌داند و برای مقایسهٔ نظری می‌آید", size=10, fill=P["MUTED"], weight="normal")
    save_svg("acct-40-inventory-flow.svg", c.render())

    # 6. acct-40-cogs-error.svg: 2-Year Self-Correcting Inventory Error & Periodic vs Perpetual Flow
    c = Canvas(
        "خوداصلاحی دوسالهٔ خطای موجودی پایان دوره و حساب عملکرد",
        "کم‌شماری ۲۰ در موجودی پایان سال اول باعث کم‌نمایی سود سال اول به مبلغ ۲۰ و بیش‌نمایی سود سال دوم به مبلغ ۲۰ می‌شود، به‌طوری که سود انباشتهٔ پایان سال دوم صحیح می‌گردد.",
    )
    c.header("اثر خوداصلاحی خطای شمارش موجودی پایان دوره در دو سال متوالی", "خطای موجودی پایان سال اول، موجودی اول سال دوم را جابه‌جا می‌کند و جمع سود دو سال را ثابت نگه می‌دارد")
    # Year 1 block
    c.rect(310, 80, 264, 184, fill=P["CARD"], stroke=P["RED"], sw=1.8, rx=14)
    c.text(442, 104, "سال اول: موجودی پایان ۲۰ کمتر شمرده شد", size=11.5, fill=P["RED"])
    c.box_label(324, 118, 236, 40, "بهای کالای فروش‌رفته (سال ۱)", "۲۰ واحد بیش از واقع", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.5, ssize=9.5)
    c.box_label(324, 166, 236, 40, "سود خالص و سود انباشته (پایان سال ۱)", "۲۰ واحد کمتر از واقع", fill=P["SOFT_Y"], stroke=P["RED"], tsize=10.5, ssize=9.5)
    c.box_label(324, 214, 236, 38, "دارایی جاری (ترازنامهٔ پایان سال ۱)", "۲۰ واحد کمتر از واقع", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.5)

    # Year 2 block
    c.rect(26, 80, 264, 184, fill=P["CARD"], stroke=P["GREEN"], sw=1.8, rx=14)
    c.text(158, 104, "سال دوم: همان عدد اول دورهٔ سال ۲ شد", size=11.5, fill=P["GREEN"])
    c.box_label(40, 118, 236, 40, "بهای کالای فروش‌رفته (سال ۲)", "۲۰ واحد کمتر از واقع", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.5)
    c.box_label(40, 166, 236, 40, "سود خالص (سال ۲)", "۲۰ واحد بیش از واقع", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.5)
    c.box_label(40, 214, 236, 38, "سود انباشته و دارایی پایان سال ۲", "جمع خطا = صفر (تصحیح خودکار)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.5)

    c.line(310, 138, 290, 138, stroke=P["PURPLE"], sw=2.4, marker_end="arrP")
    # Bottom Periodic Equation Bar
    c.rect(26, 282, 548, 116, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(300, 306, "ساختار گردش بهای کالا (بازرگانی در برابر تولیدی)", size=12, fill=P["PURPLE"])
    c.text(300, 334, "کالای آماده برای فروش = موجودی اول دوره + خرید خالص (پس از کسر برگشت و تخفیف + حمل ورودی)", size=10.5, fill=P["INK"])
    c.text(300, 358, "در کارخانه: بهای تکمیل‌شدهٔ ساخته‌شده (COGM) جای خرید خالص را در حساب کالای ساخته‌شده می‌گیرد", size=10.5, fill=P["GREEN"])
    c.text(300, 382, "کرایهٔ حمل فروش (تحویل به مشتری) هزینهٔ فروش و اداری است، نه جزئی از خرید یا بهای تمام‌شده", size=10, fill=P["MUTED"], weight="normal")
    save_svg("acct-40-cogs-error.svg", c.render())

    # 7. acct-41-cost-flow.svg: 3-Inventory Manufacturing Flow + Prime & Conversion
    c = Canvas(
        "گردش حساب‌های بهایابی تولید، بهای اولیه و بهای تبدیل",
        "جریان سه‌انبار حسابداری صنعتی از خرید مواد اولیه، مصرف مستقیم در کار در جریان ساخت و اضافه شدن دستمزد مستقیم و سربار جذب‌شده تا تکمیل محصول و بهای کالای فروش‌رفته.",
    )
    c.header("جریان بهای تولید در سه انبار کارخانه و تفکیک بهای اولیه و تبدیل", "بهای محصول تا لحظهٔ فروش در ترازنامه می‌ماند؛ مخارج اداری و فروش مستقیماً هزینهٔ دوره می‌شوند")
    # Top flow: Right to Left: Materials -> WIP -> FG -> COGS
    boxes = [
        (438, "۱. کنترل مواد", "اول + خرید − پایان\nمواد غیرمستقیم ← سربار", P["SOFT_P"], P["PURPLE"]),
        (298, "۲. کار در جریان (WIP)", "اول + M + D + H جذب\nمنهای پایان = COGM", P["SOFT_G"], P["GREEN"]),
        (158, "۳. محصول ساخته‌شده", "اول + COGM − پایان\nآمادهٔ تحویل به مشتری", P["SOFT_Y"], P["GOLD"]),
        (18, "۴. بهای فروش‌رفته", "درآمد فروش − COGS\n= سود ناخالص دوره", P["CARD"], P["RED"]),
    ]
    for x, t, s, bg, st in boxes:
        c.box_label(x, 82, 138, 86, t, s, fill=bg, stroke=st, tsize=11, ssize=9.5)
    for x1, x2 in [(438, 436), (298, 296), (158, 156)]:
        c.line(x1 + 2, 125, x2 - 2, 125, stroke=P["INK"], sw=2.4, marker_end="arrI")

    # Prime vs Conversion Diagram
    c.rect(20, 186, 560, 132, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 208, "تقسیم‌بندی مخارج ساخت:  جمع کل تولید  T = M + D + H  |  دستمزد مستقیم حلقهٔ مشترک", size=11.5, fill=P["INK"])
    c.box_label(402, 224, 160, 74, "مواد مستقیم (DM)", "قابل ردیابی اقتصادی\nجزء بهای اولیه", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.5, ssize=9.5)
    c.box_label(220, 224, 160, 74, "دستمزد مستقیم (DL)", "در هر دو بهای اولیه و تبدیل\nD = اولیه + تبدیل − کل تولید", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.5, ssize=9.5)
    c.box_label(38, 224, 160, 74, "سربار ساخت (FOH)", "مواد و کار غیرمستقیم، استهلاک\nجزء بهای تبدیل", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.5, ssize=9.5)

    c.rect(20, 332, 560, 68, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.4, rx=12)
    c.text(300, 358, "مخارج غیرتولیدی (فروش، تبلیغ و اداری) هزینهٔ دوره‌اند و وارد موجودی نمی‌شوند", size=10.2, fill=P["INK"])
    c.text(300, 382, "دستمزد مستقیم = (بهای اولیه + بهای تبدیل) − کل مخارج ساخت دوره", size=11, fill=P["PURPLE"])
    save_svg("acct-41-cost-flow.svg", c.render())

    # 8. acct-41-overhead-variance.svg: Secondary Allocation & Standard Variance Decomposition
    c = Canvas(
        "تسهیم ثانویهٔ سربار و تجزیهٔ انحرافات استاندارد تولید",
        "مقایسهٔ سه روش تسهیم هزینهٔ دوایر خدماتی به تولیدی و ساختار سه‌سطحی تجزیهٔ انحرافات دستمزد، مواد و سربار ساخت در تحلیل دو و سه‌انحرافی.",
    )
    c.header("تسهیم ثانویهٔ دوایر خدماتی و درخت تجزیهٔ انحرافات استاندارد", "انحراف قیمت و نرخ روی مقدار واقعی، و انحراف کارایی و مصرف روی نرخ استاندارد سنجیده می‌شوند")
    c.rect(24, 74, 552, 134, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=12)
    c.text(300, 96, "سه روش تسهیم ثانویهٔ سربار دوایر خدماتی به دوایر تولیدی", size=11.5, fill=P["PURPLE"])
    c.table(
        34,
        106,
        532,
        24,
        [
            ("مستقیم (Direct)", "نادیده گرفته می‌شود", "فقط دوایر تولیدی سهم می‌گیرند", "ساده‌ترین و کم‌دقت‌ترین"),
            ("یک‌طرفه / پله‌ای", "فقط به دوایر باز بعدی", "ابتدا دایره با بیشترین خدمت به سایرین", "بازگشت به دایرهٔ بسته‌شده ممنوع"),
            ("متقابل (Reciprocal)", "کامل در دو معادله", "دستگاه معادلات هم‌زمان بین خدماتی‌ها", "دقیق‌ترین از نظر تئوریک"),
        ],
        col_widths=[124, 134, 148, 126],
        header=("روش تسهیم", "خدمات متقابل", "ترتیب و مبنا", "نکتهٔ آزمونی"),
        fills=[P["SOFT_P"], P["SOFT_G"], P["SOFT_Y"]],
        font_size=9.2,
    )

    c.rect(24, 222, 552, 178, fill=P["CARD"], stroke=P["GREEN"], sw=1.6, rx=14)
    c.text(300, 246, "چارچوب سه ستون انحرافات استاندارد: واقعی در برابر بودجه و استاندارد مجاز تولید واقعی", size=11.5, fill=P["GREEN"])
    c.box_label(402, 266, 158, 74, "ستون ۱: هزینهٔ واقعی", "AQ × AP\nساعت واقعی × نرخ واقعی\n(در مواد: قیمت در زمان خرید)", fill=P["SOFT_Y"], stroke=P["RED"], tsize=11, ssize=9.5)
    c.box_label(221, 266, 158, 74, "ستون ۲: واقعی به نرخ معیار", "AQ × SP\nجداکنندهٔ دو انحراف\n(در سربار: بودجهٔ انعطاف‌پذیر)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.5)
    c.box_label(40, 266, 158, 74, "ستون ۳: استاندارد مجاز", "SQ × SP\nساعت استاندارد برای تولید واقعی\n(ضرب در نرخ استاندارد)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11, ssize=9.5)
    c.text(422, 366, "انحراف نرخ / قیمت (۱ و ۲)", size=10, fill=P["RED"])
    c.text(178, 366, "انحراف کارایی / مصرف (۲ و ۳)", size=10, fill=P["GREEN"])
    c.text(300, 388, "تفاوت انحراف سربار: تفاوت جذب کل و بودجه در سطح استاندارد، انحراف حجم (ظرفیت) نام دارد", size=10, fill=P["MUTED"], weight="normal")
    save_svg("acct-41-overhead-variance.svg", c.render())

    # 9. acct-41-process-eq.svg: Process Costing Equivalent Units & Material Injection Stations
    c = Canvas(
        "محاسبهٔ معادل آحاد تولید و ایستگاه‌های افزودن مواد",
        "مقایسهٔ معادل تولید در روش میانگین موزون و FIFO روی خط پیشرفت صفر تا صد درصد و نمایش نقاط ایستگاه افزودن مواد و بازرسی کیفیت.",
    )
    c.header("خط پیشرفت تولید مرحله‌ای: معادل میانگین در برابر FIFO و ایستگاه مواد", "در میانگین کار دورهٔ قبل در محاسبه می‌آید؛ در FIFO فقط کار انجام‌شده در همین دوره شمرده می‌شود")
    # Station Timeline bar
    c.rect(24, 76, 552, 134, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 100, "تکمیل مرحله‌به‌مرحله در خط تولید (درصد پیشرفت تبدیل از ۰٪ تا ۱۰۰٪)", size=11.5, fill=P["PURPLE"])
    c.line(64, 152, 536, 152, stroke=P["INK"], sw=3.2)
    pts_st = [
        (536, "آغاز (۰٪)", "مادهٔ پایه (الف)\nیکجا در شروع", P["PURPLE"]),
        (356, "نقطهٔ ۴۰٪", "پایان دوره اینجا: از ۶۰٪\nهنوز نگذشته (ب = ۰٪)", P["RED"]),
        (256, "نقطهٔ ۶۰٪", "ایستگاه افزودن رنگ\nمادهٔ ب به ۱۰۰٪ می‌رسد", P["GREEN"]),
        (64, "پایان (۱۰۰٪)", "ایستگاه بازرسی و تکمیل\nانتقال به محصول یا مرحلهٔ بعد", P["GOLD"]),
    ]
    for x, tit, sub, col in pts_st:
        c.circle(x, 152, r=7, fill=col, stroke="white", sw=2)
        c.text(x, 132, tit, size=10.5, fill=col)
        c.text(x, 176, sub.split("\n")[0], size=9.2, fill=P["INK"], weight="normal")
        c.text(x, 192, sub.split("\n")[1], size=9.2, fill=P["MUTED"], weight="normal")

    # WA vs FIFO Formula Boxes
    c.rect(24, 224, 266, 176, fill=P["CARD"], stroke=P["PURPLE"], sw=1.7, rx=14)
    c.text(157, 250, "روش میانگین موزون (WA)", size=12, fill=P["PURPLE"])
    c.box_label(38, 266, 238, 52, "معادل آحاد تولید", "EU = تکمیل‌شده + (پایان × پیشرفت)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11, ssize=10)
    c.box_label(38, 328, 238, 58, "نرخ بهای هر معادل", "بهای دورهٔ قبل + بهای این دوره ÷ EU\nکار گذشته و جاری با هم مخلوط می‌شوند", fill=P["BG"], stroke=P["GRID"], tsize=10.5, ssize=9.5)

    c.rect(310, 224, 266, 176, fill=P["CARD"], stroke=P["GREEN"], sw=1.7, rx=14)
    c.text(443, 250, "روش اولین صادره از اولین وارده (FIFO)", size=11.5, fill=P["GREEN"])
    c.box_label(324, 266, 238, 52, "تفاوت با میانگین", "معادل میانگین − (اول × پیشرفت قبلی)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11, ssize=9.5)
    c.box_label(324, 328, 238, 58, "نرخ بهای هر معادل", "فقط بهای این دوره ÷ معادل کار این دوره\nبهای اول دوره دست‌نخورده به تکمیل‌شده می‌رود", fill=P["BG"], stroke=P["GRID"], tsize=10.5, ssize=9.5)
    save_svg("acct-41-process-eq.svg", c.render())

    # 10. acct-42-cost-behavior.svg: Total Cost vs Per-Unit Cost (Fixed, Variable, Mixed, Step) - consistent F=100
    c = Canvas(
        "رفتار کل هزینه در برابر متوسط واحد در دامنهٔ مربوط",
        "مقایسهٔ نمودار هزینهٔ کل و هزینهٔ متوسط هر واحد برای هزینه‌های متغیر، ثابت، مختلط و پله‌ای؛ کل ثابت ۱۰۰ در دامنهٔ مربوط ثابت است ولی سهم ثابت هر واحد با افزایش حجم کاهش می‌یابد.",
    )
    c.header("رفتار هزینهٔ کل در برابر هزینهٔ هر واحد در دامنهٔ مربوط", "هزینهٔ ثابت کل افقی است اما سهم آن از هر واحد نزولی است؛ هزینهٔ متغیر دقیقاً برعکس عمل می‌کند")
    # Left panel: Total Cost vs Volume Q in [0, 100]
    pl_t = Plot(c, 0, 100, 0, 500, left=60, right=276, top=106, bottom=342)
    pl_t.draw_axes([0, 25, 50, 75, 100], [0, 100, 250, 400, 500], "حجم فعالیت (Q)", "هزینهٔ کل (میلیون)")
    pl_t.curve(lambda q: 100.0, 0, 100, stroke=P["GOLD"], sw=3.0, dash="6 4")
    pl_t.curve(lambda q: 3.0 * q, 0, 100, stroke=P["GREEN"], sw=3.0)
    pl_t.curve(lambda q: 100.0 + 3.0 * q, 0, 100, stroke=P["PURPLE"], sw=3.2)
    step_pts = [(pl_t.px(0), pl_t.py(60)), (pl_t.px(40), pl_t.py(60)), (pl_t.px(40), pl_t.py(180)), (pl_t.px(80), pl_t.py(180)), (pl_t.px(80), pl_t.py(280)), (pl_t.px(100), pl_t.py(280))]
    c.polyline(step_pts, stroke=P["RED"], sw=2.2, dash="4 3")
    c.pill_text(168, 78, "نمای کل دوره (C = F + vQ)", size=11, fill=P["PURPLE"])
    c.pill_text(168, 122, "مختلط (F + vQ)", size=9.5, fill=P["PURPLE"])
    c.pill_text(216, 200, "متغیر متناسب (۳Q)", size=9.5, fill=P["GREEN"])
    c.pill_text(108, 276, "ثابت (F=۱۰۰)", size=9.5, fill=P["GOLD"])

    # Right panel: Unit Cost vs Q in [15, 100] (consistent F=100)
    pl_u = Plot(c, 10, 100, 0, 14, left=348, right=568, top=106, bottom=342)
    pl_u.draw_axes([20, 40, 60, 80, 100], [0, 3, 6, 9, 12, 14], "حجم فعالیت (Q)", "هزینهٔ هر واحد")
    pl_u.curve(lambda q: 3.0, 15, 100, stroke=P["GREEN"], sw=3.0)
    pl_u.curve(lambda q: 100.0 / q, 15, 100, stroke=P["GOLD"], sw=3.0, dash="6 4")
    pl_u.curve(lambda q: 100.0 / q + 3.0, 15, 100, stroke=P["PURPLE"], sw=3.2)
    c.pill_text(458, 78, "نمای متوسط واحد (v + F÷Q)", size=11, fill=P["GREEN"])
    c.pill_text(476, 198, "مختلط واحد (v + F÷Q)", size=9.5, fill=P["PURPLE"])
    c.pill_text(496, 266, "متغیر واحد ثابت (۳)", size=9.5, fill=P["GREEN"])
    c.pill_text(492, 334, "ثابت واحد (F÷Q) نزولی", size=9.5, fill=P["GOLD"])
    save_svg("acct-42-cost-behavior.svg", c.render())

    # 11. acct-42-cvp.svg: Exact Quantitative CVP Break-Even, MOS & Profit Graph
    p_u, v_u, f_tot = 50.0, 30.0, 800.0
    q0 = f_tot / (p_u - v_u)
    assert q0 == 40.0 and (p_u * 60 - (f_tot + v_u * 60)) == 400.0
    assert (20.0 * 60) / 400.0 == 3.0

    c = Canvas(
        "نمودار نقطهٔ سربه‌سر (BEP)، حاشیهٔ ایمنی و اهرم عملیاتی",
        "تقاطع خط درآمد کل (۵۰ در تعداد) و هزینهٔ کل (۸۰۰ ثابت به‌علاوهٔ ۳۰ متغیر) در ۴۰ واحد، ناحیهٔ سود بالای آن و حاشیهٔ ایمنی در فروش ۶۰ واحد.",
    )
    c.header("تحلیل هزینه–حجم–سود (CVP): نقطهٔ سربه‌سر، حاشیهٔ ایمنی و سود", "در فروش ۵۰ در واحد، متغیر ۳۰ و ثابت ۸۰۰: سربه‌سر در ۴۰ واحد (فروش ۲۰۰۰) رخ می‌دهد")
    pl = Plot(c, 0, 70, 0, 3600, left=76, right=560, top=86, bottom=346)
    pl.draw_axes([0, 20, 40, 60, 70], [0, 800, 1600, 2000, 2800, 3600], "حجم فروش (تعداد Q)", "درآمد و هزینه (میلیون ریال)")
    pl.curve(lambda q: f_tot, 0, 70, stroke=P["MUTED"], sw=2.0, dash="5 4")
    pl.curve(lambda q: f_tot + v_u * q, 0, 70, stroke=P["GOLD"], sw=3.2)
    pl.curve(lambda q: p_u * q, 0, 70, stroke=P["PURPLE"], sw=3.4)
    pts_prof = [(pl.px(40), pl.py(2000)), (pl.px(70), pl.py(3500)), (pl.px(70), pl.py(2900))]
    c.polygon(pts_prof, fill=P["SOFT_G"], opacity=0.7)
    pl.vdash(40, 2000, color=P["GREEN"])
    pl.hdash(40, 2000, color=P["GREEN"])
    pl.dot(40, 2000, "سربه‌سر Q₀ = ۴۰ (فروش ۲۰۰۰)", dx=-68, dy=-18, color=P["GREEN"])
    c.line(pl.px(60), pl.py(2600), pl.px(60), pl.py(3000), stroke=P["GREEN"], sw=2.8)
    c.pill_text(496, 178, "سود عملیاتی = ۴۰۰ (DOL=۳)", size=10.5, fill=P["GREEN"])
    c.pill_text(215, 294, "هزینهٔ ثابت F = ۸۰۰", size=10.5, fill=P["MUTED"])
    c.pill_text(468, 250, "هزینهٔ کل (۸۰۰ + ۳۰Q)", size=10.5, fill=P["GOLD"])
    c.pill_text(170, 224, "ناحیهٔ زیان", size=10.5, fill=P["RED"])
    save_svg("acct-42-cvp.svg", c.render())

    # 12. acct-43-partnership.svg: Partnership Profit Waterfall, Entry/Exit & Liquidation Priority
    c = Canvas(
        "تخصیص سود شرکت تضامنی، ورود شریک جدید و تصفیه",
        "آبشار تخصیص سود بین شرکای تضامنی (سود تضمینی، پاداش و تقسیم مانده)، مقایسهٔ انتقال خصوصی و ورود با پاداش/سرقفلی، و اولویت تسویه در انحلال.",
    )
    c.header("چارچوب شرکت تضامنی: تقسیم سود، ورود و خروج شریک و اولویت تصفیه", "در نبود قرارداد، طبق مادهٔ ۱۱۹ قانون تجارت ملاک تقسیم، نسبت سرمایهٔ ثبت‌شده (سهم‌الشرکه) است")
    c.rect(24, 74, 266, 206, fill=P["CARD"], stroke=P["PURPLE"], sw=1.7, rx=14)
    c.text(157, 98, "آبشار تقسیم سود خالص تضامنی", size=11.5, fill=P["PURPLE"])
    c.box_label(38, 112, 238, 46, "گام ۱: سود تضمینی سرمایه و حقوق", "از سود کسر و به جاری هر شریک بستانکار می‌شود", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.2)
    c.box_label(38, 166, 238, 50, "گام ۲: پاداش مدیریت", "پیش از کسر: rate×N  |  پس از کسر: N×rate/(1+rate)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.0)
    c.box_label(38, 224, 238, 46, "گام ۳: تقسیم ماندهٔ باقی‌مانده", "ماندهٔ مثبت یا منفی به نسبت قرارداد یا سرمایه", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.5, ssize=9.2)

    c.rect(310, 74, 266, 206, fill=P["CARD"], stroke=P["GREEN"], sw=1.7, rx=14)
    c.text(443, 98, "ورود و خروج شریک: دو مسیر ثبتی", size=11.5, fill=P["GREEN"])
    c.box_label(324, 112, 238, 46, "انتقال خصوصی سهم‌الشرکه", "جابه‌جایی بین سرمایه‌ها به بهای دفتری؛ نقد وارد نمی‌شود", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.0)
    c.box_label(324, 166, 238, 50, "سرمایه‌گذاری تازه با روش پاداش", "جمع سرمایه = ماندهٔ قدیم + آورده (سرقفلی ثبت نمی‌شود)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.0)
    c.box_label(324, 224, 238, 46, "خروج و تسویه از محل تصفیه", "انتقال دارایی غیرنقد و سود یا زیان به حساب تصفیه", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=10.5, ssize=9.0)

    c.rect(24, 294, 552, 106, fill=P["CARD"], stroke=P["GOLD"], sw=1.6, rx=14)
    c.text(300, 318, "ترتیب قانونی تسویهٔ وجوه نقد در تصفیهٔ شرکت تضامنی", size=11.5, fill=P["GOLD"])
    c.box_label(402, 332, 158, 54, "اول: بستانکاران بیرونی", "طلبکاران و مخارج تصفیه\nپیش از هر سهمی به شرکا", fill=P["SOFT_Y"], stroke=P["RED"], tsize=10.5, ssize=9.0)
    c.box_label(221, 332, 158, 54, "دوم: وام شرکا", "بدهی شرکت بابت وام\nو ماندهٔ بستانکار جاری", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.0)
    c.box_label(40, 332, 158, 54, "سوم: سرمایهٔ شرکا", "بر پایهٔ ماندهٔ سرمایه\nنه فقط نسبت سود و زیان", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.0)
    c.line(402, 359, 381, 359, stroke=P["RED"], sw=2.2, marker_end="arrR")
    c.line(221, 359, 200, 359, stroke=P["GREEN"], sw=2.2, marker_end="arrG")
    save_svg("acct-43-partnership.svg", c.render())

    # 13. acct-43-equity-shares.svg: Joint-Stock Equity Structure, Legal Reserve & Stock Events Matrix
    c = Canvas(
        "حقوق صاحبان سهام، اندوختهٔ قانونی و اثر تقسیم و تجزیهٔ سهام",
        "اجزای حقوق مالکانهٔ شرکت سهامی (سرمایه، تعهد سهامداران، صرف، اندوختهٔ قانونی و سهام خزانه) و جدول مقایسهٔ اثر سود نقدی، سود سهمی و تجزیهٔ سهام.",
    )
    c.header("اجزای حقوق صاحبان سهام سهامی و مقایسهٔ سود نقدی، جایزه و تجزیه", "اندوختهٔ قانونی ۵٪ سود تا سقف ۱۰٪ سرمایه و حداقل سود تقسیمی مادهٔ ۹۰ معادل ۱۰٪ سود ویژه است")
    c.rect(24, 74, 552, 114, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(300, 96, "ساختار حقوق مالکانه و ارزش دفتری هر سهم عادی", size=11.5, fill=P["PURPLE"])
    c.box_label(402, 108, 160, 68, "سرمایه + صرف سهام", "تعهدشده پس از کسر تعهد وصول‌نشده\nسهام ممتاز و حقوق عادی", fill=P["CARD"], stroke=P["PURPLE"], tsize=10.5, ssize=9.0)
    c.box_label(220, 108, 160, 68, "اندوخته + سود انباشته", "اندوختهٔ قانونی: ۵٪ سود تا ۱۰٪ سرمایه\nسهام خزانه کاهندهٔ کل حقوق است", fill=P["CARD"], stroke=P["GREEN"], tsize=10.5, ssize=9.0)
    c.box_label(38, 108, 160, 68, "ارزش دفتری سهم عادی", "(کل حقوق − حق ممتاز) ÷\n(سهام عادی صادره − خزانه)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.0)

    eq_rows = [
        ("تصویب و پرداخت سود نقدی", "کاهش (−)", "بدون تغییر", "بدون تغییر", "کاهش (−)"),
        ("اعلام و صدور سود سهمی (جایزه)", "بدون تغییر", "افزایش (+)", "بدون تغییر", "کاهش (−)"),
        ("تجزیهٔ سهام (مثلاً ۲ به ۱)", "بدون تغییر", "افزایش (+)", "کاهش (نصف)", "بدون تغییر"),
        ("بازخرید سهام (سهام خزانه)", "کاهش (−)", "کاهش جاری", "بدون تغییر", "بدون تغییر"),
    ]
    c.table(
        24,
        202,
        552,
        32,
        eq_rows,
        col_widths=[192, 92, 92, 88, 88],
        header=("رویداد در شرکت سهامی", "کل حقوق مالکانه", "تعداد سهام جاری", "ارزش اسمی سهم", "سود انباشته"),
        fills=[P["SOFT_Y"], P["SOFT_P"], P["SOFT_G"], P["CARD"]],
        font_size=9.5,
    )
    save_svg("acct-43-equity-shares.svg", c.render())
