"""Mathematically verified SVG figures for Subject 5: Corporate Finance."""
import math


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. fin-24-tvom.svg: Compound vs Simple growth curves (r=20%, PV=100, t=0..5) + doubling point
    c = Canvas(
        "رشد مرکب در برابر رشد ساده با نرخ بیست درصد",
        "رشد ۱۰۰ واحد با نرخ ۲۰ درصد طی ۵ سال؛ منحنی مرکب به ۲۴۸٫۸ و خط ساده به ۲۰۰ می‌رسد و سرمایه در سال ۳٫۸ دو برابر می‌شود.",
    )
    c.header("رشد مرکب در برابر رشد ساده (نرخ ۲۰٪)", "سود روی سود در مرکب فاصلهٔ نمایی می‌سازد")
    pl = Plot(c, 0, 5, 90, 260, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 1, 2, 3, 4, 5], [100, 140, 180, 200, 220, 250], "دوره (سال)", "ارزش آتی")
    pl.curve(lambda t: 100 * (1.20 ** t), 0, 5, stroke=P["PURPLE"], sw=3.5)
    pl.curve(lambda t: 100 * (1 + 0.20 * t), 0, 5, stroke=P["GREEN"], sw=3.0, dash="7 5")
    t_dbl = math.log(2) / math.log(1.20)  # 3.80178
    pl.vdash(t_dbl, 200, color=P["GOLD"])
    pl.hdash(t_dbl, 200, color=P["GOLD"])
    pl.dot(t_dbl, 200, f"دوبرابر شدن: {fa('3.80')} سال", dx=-86, dy=-16, color=P["GOLD"])
    pl.dot(5, 100 * 1.2**5, f"مرکب: {fa('248.8')}", dx=-48, dy=-12, color=P["PURPLE"])
    pl.dot(5, 200, f"ساده: {fa('200')}", dx=-44, dy=24, color=P["GREEN"])
    c.pill_text(196, 144, "رشد مرکب: PV(1+r)^t", size=11.5, fill=P["PURPLE"], rtl=True)
    c.pill_text(275, 286, "رشد ساده: PV(1+rt)", size=11.5, fill=P["GREEN"], rtl=True)
    save_svg("fin-24-tvom.svg", c.render())

    # 2. fin-24-timeline.svg: Two-stage annuity/Gordon valuation & Loan amortization schedule breakdown
    c = Canvas(
        "خط زمان ارزش‌گذاری دومرحله‌ای و تجزیهٔ قسط وام",
        "نمودار بالایی خط زمان تنزیل جریان رشدی و ارزش پایانی را نشان می‌دهد و نمودار پایینی سهم روبه‌کاهش بهره و روبه‌افزایش اصل را در ۵ قسط مساوی نمایش می‌دهد.",
    )
    c.header("خط زمان ارزش‌گذاری دومرحله‌ای و جدول استهلاک وام", "هر پیکان به یک دوره عقب برمی‌گردد؛ بهرهٔ وام روی ماندهٔ اصل کم می‌شود")
    # Top panel: Timeline t=0..3 + P3
    c.rect(28, 72, 544, 134, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 94, "خط زمان تنزیل جریان‌ها با نرخ تنزیل k و رشد پایدار g", size=12.5, fill=P["PURPLE"], weight="bold")
    xs = [90, 210, 330, 450]
    c.line(xs[0], 136, 530, 136, stroke=P["INK"], sw=2.4, marker_end="arrI")
    labels_t = ["t=0 (امروز)", "t=1", "t=2", "t=3"]
    cfs = ["P₀ = ؟", "CF₁", "CF₂", "CF₃ + P₃"]
    for idx, x in enumerate(xs):
        c.circle(x, 136, r=5, fill=P["PURPLE"] if idx == 0 else P["GREEN"])
        c.text(x, 122, labels_t[idx], size=11.5, fill=P["MUTED"], ltr=True)
        c.text(x, 160, cfs[idx], size=12, fill=P["INK"], ltr=True)
    c.path(f"M {xs[3]} 168 Q 270 198 {xs[0]} 168", stroke=P["GOLD"], sw=2, dash="5 3", marker_end="arrY")
    c.text(285, 195, "P₃ = CF₄ / (k - g)  ←  تقسیم بر (1+k)³", size=11.5, fill=P["GOLD"], ltr=True)

    # Bottom panel: 5-year amortized loan of 1000 at 12%: PMT = 1000 * 0.12 / (1 - 1.12^-5) = 277.41
    r = 0.12
    pmt = 1000 * r / (1 - (1 + r) ** -5)
    bal = 1000.0
    rows = []
    for yr in range(1, 6):
        interest = bal * r
        principal = pmt - interest
        bal -= principal
        rows.append((yr, interest, principal))
    assert abs(bal) < 1e-6 and abs(pmt - 277.4097) < 1e-3

    c.rect(28, 220, 544, 182, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 242, f"استهلاک وام ۱۰۰۰ واحدی به نرخ ۱۲٪ (قسط مساوی = {fa('277.4')} واحد)", size=12.5, fill=P["GREEN"], weight="bold")
    bar_base = 366
    scale = 105 / pmt
    for idx, (yr, intr, prin) in enumerate(rows):
        bx = 95 + idx * 92
        hp = prin * scale
        hi = intr * scale
        c.rect(bx, bar_base - hp, 42, hp, fill=P["GREEN"], rx=4)
        c.rect(bx, bar_base - hp - hi, 42, hi, fill=P["GOLD"], rx=4)
        c.text(bx + 21, bar_base + 16, f"سال {fa(yr)}", size=11.5, fill=P["INK"])
        c.text(bx + 21, bar_base - hp / 2 + 4, fa(round(prin)), size=10.5, fill="white", ltr=True)
        c.text(bx + 21, bar_base - hp - hi / 2 + 4, fa(round(intr)), size=10.5, fill="white", ltr=True)
    c.rect(70, 382, 12, 12, fill=P["GREEN"], rx=3)
    c.text(145, 392, "بازپرداخت اصل (صعودی)", size=11, fill=P["GREEN"])
    c.rect(310, 382, 12, 12, fill=P["GOLD"], rx=3)
    c.text(378, 392, "هزینهٔ بهره (نزولی)", size=11, fill=P["GOLD"])
    save_svg("fin-24-timeline.svg", c.render())

    # 3. fin-25-npv-irr.svg: NPV profiles for A (-1000, 700, 500, 300) vs B (-1000, 200, 500, 950)
    def npv_a(r):
        return -1000 + 700 / (1 + r) + 500 / (1 + r) ** 2 + 300 / (1 + r) ** 3

    def npv_b(r):
        return -1000 + 200 / (1 + r) + 500 / (1 + r) ** 2 + 950 / (1 + r) ** 3

    r_star = math.sqrt(1.3) - 1  # ~14.02%
    npv_star = npv_a(r_star)     # ~200.94
    assert abs(npv_a(r_star) - npv_b(r_star)) < 1e-9

    def bisect_irr(fn):
        lo, hi = 0.0, 0.5
        for _ in range(60):
            mid = (lo + hi) / 2
            if fn(mid) > 0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    irr_a = bisect_irr(npv_a)  # ~26.25%
    irr_b = bisect_irr(npv_b)  # ~22.39%
    assert irr_b < irr_a and r_star < irr_b

    c = Canvas(
        "نیم‌رخ ارزش فعلی خالص و نرخ تقاطع فیشر",
        f"دو طرح ناسازگار الف (زودبازده) و ب (دیربازده) در نرخ تقاطع ۱۴٫۰۲٪ ارزش خالص برابر {fa(round(npv_star, 1))} دارند؛ زیر ۱۴٪ ب و بالای ۱۴٪ الف برتر است.",
    )
    c.header("نیم‌رخ NPV دو طرح ناسازگار و نرخ تقاطع فیشر", "پیش از نرخ تقاطع رتبه‌بندی NPV و IRR با هم اختلاف دارند")
    pl = Plot(c, 0, 32, -200, 700, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 5, 10, 14, 20, 26, 30], [-200, 0, 200, 400, 600], "نرخ تنزیل (٪)", "NPV", zero_line=True)
    pl.curve(lambda x: npv_a(x / 100), 0, 31, stroke=P["PURPLE"], sw=3.3)
    pl.curve(lambda x: npv_b(x / 100), 0, 31, stroke=P["GREEN"], sw=3.3)
    pl.vdash(r_star * 100, npv_star, color=P["GOLD"])
    pl.dot(r_star * 100, npv_star, f"تقاطع فیشر {fa('14.0٪')}", dx=44, dy=-26, color=P["GOLD"])
    pl.dot(irr_a * 100, 0, f"IRR الف {fa(round(irr_a*100,1))}٪", dx=10, dy=-18, color=P["PURPLE"])
    pl.dot(irr_b * 100, 0, f"IRR ب {fa(round(irr_b*100,1))}٪", dx=-30, dy=24, color=P["GREEN"])
    c.pill_text(215, 118, "طرح ب (دیربازده، شیب تندتر)", size=11.5, fill=P["GREEN"])
    c.pill_text(170, 224, "طرح الف (زودبازده)", size=11.5, fill=P["PURPLE"])
    save_svg("fin-25-npv-irr.svg", c.render())

    # 4. fin-25-cashflow.svg: Capital Budgeting Cash Flow Timeline (t=0, t=1..n, t=n)
    c = Canvas(
        "نقشهٔ جریان نقد افزایشی در پروژه‌های جایگزینی",
        "جریان نقد به سه ایستگاه زمان صفر، عملیات دوره‌ای (شامل سپر مالیاتی استهلاک) و پایان عمر تقسیم می‌شود.",
    )
    c.header("سه ایستگاه جریان نقد مرتبط در بودجه‌بندی سرمایه‌ای", "بهره و هزینهٔ غرق‌شده حذف می‌شوند؛ آثار جانبی و سرمایه در گردش وارد می‌شوند")
    cols = [
        (30, "۱. زمان صفر (t = 0)", P["PURPLE"], P["SOFT_P"], [
            "− بهای خرید و نصب دارایی جدید",
            "+ وجه فروش دارایی قدیم (در جایگزینی)",
            "∓ مالیات سود/زیان فروش دارایی قدیم",
            "− افزایش خالص سرمایه در گردش (ΔNWC)",
        ]),
        (210, "۲. عملیات سالانه (t = 1..n)", P["GREEN"], P["SOFT_G"], [
            "ΔOCF = (ΔS − ΔC)(1 − T) + ΔDep × T",
            "یا: ΔEBIT(1 − T) + ΔDep",
            "+/− آثار جانبی (هم‌خواری یا مکملی)",
            "× هزینهٔ بهره هیچ‌گاه کسر نمی‌شود",
        ]),
        (390, "۳. جریان پایانی (t = n)", P["GOLD"], P["SOFT_Y"], [
            "+ ارزش اسقاط واقعی دارایی جدید",
            "− ارزش اسقاط ازدست‌رفتهٔ قدیم",
            "∓ مالیات مابه‌التفاوت اسقاط و دفتری",
            "+ آزادسازی و برگشت ΔNWC اولیه",
        ]),
    ]
    for x, title, col, bg, items in cols:
        c.rect(x, 82, 178, 304, fill=P["CARD"], stroke=col, sw=2, rx=14)
        c.rect(x, 82, 178, 42, fill=col, rx=12)
        c.text(x + 89, 109, title, size=12.5, fill="white", weight="bold")
        for idx, line in enumerate(items):
            y = 148 + idx * 58
            c.rect(x + 10, y - 16, 158, 48, fill=bg, rx=8)
            c.text(x + 89, y + 11, line, size=10.5, fill=P["INK"], weight="normal", ltr=("=" in line))
    c.line(208, 220, 212, 220, stroke=P["INK"], sw=2)
    save_svg("fin-25-cashflow.svg", c.render())

    # 5. fin-26-capstruct.svg: Capital Structure Theories (MM No Tax, MM w/ Tax, Static Trade-off)
    c = Canvas(
        "مقایسهٔ نظریه‌های ساختار سرمایه بر WACC و ارزش شرکت",
        "در مدل MM بدون مالیات هزینه کل سرمایه ثابت است، با مالیات شرکتی پیوسته کاهش می‌یابد و در موازنهٔ ایستا به‌علت هزینهٔ درماندگی مالی شکل U دارد.",
    )
    c.header("تأثیر اهرم مالی بر میانگین موزون هزینهٔ سرمایه (WACC)", "مقایسهٔ سه الگوی اصلی ساختار سرمایه")
    pl = Plot(c, 0, 80, 10, 26, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 20, 40, 60, 80], [10, 14, 18, 22, 26], "نسبت بدهی به کل سرمایه D/V (٪)", "نرخ بازده / هزینه (٪)")
    # MM No Tax: k_e = 18 + (18 - 10)*(D/E), WACC = 18 constant
    pl.curve(lambda d: 18.0, 0, 78, stroke=P["MUTED"], sw=2.6, dash="6 5")
    # MM With Tax (T=0.25): WACC = 18 * (1 - 0.25 * d/100)
    pl.curve(lambda d: 18.0 * (1 - 0.25 * (d / 100.0)), 0, 78, stroke=P["GREEN"], sw=3.2)
    # Trade-off: WACC = 18*(1 - 0.25*d/100) + 12*((d/100)**3.2) * 3.5 -> convex U shape
    def wacc_to(d):
        x = d / 100.0
        return 18.0 * (1 - 0.25 * x) + 18.0 * (x ** 2.8)
    pl.curve(wacc_to, 0, 78, stroke=P["PURPLE"], sw=3.5)
    # Find minimum of trade-off curve numerically
    best_d = min(range(1, 78), key=wacc_to)
    pl.vdash(best_d, wacc_to(best_d), color=P["GOLD"])
    pl.dot(best_d, wacc_to(best_d), f"ساختار بهینه ({fa(best_d)}٪)", dx=0, dy=-15, color=P["GOLD"])
    c.pill_text(448, 178, "MM بدون مالیات (خط افقی)", size=11.5, fill=P["MUTED"])
    c.pill_text(455, 290, "MM با مالیات (نزولی)", size=11.5, fill=P["GREEN"])
    c.pill_text(438, 128, "موازنه ایستا (Uشکل)", size=11.5, fill=P["PURPLE"])
    save_svg("fin-26-capstruct.svg", c.render())

    # 6. fin-26-mcc.svg: Marginal Cost of Capital (MCC) step-function vs IOS
    c = Canvas(
        "نمودار هزینهٔ نهایی سرمایه (MCC) و فهرست فرصت‌های سرمایه‌گذاری (IOS)",
        "هزینهٔ سرمایه تا نقطهٔ شکست سود انباشته ۲۰۰ ثابت و ۱۴٪ است، سپس با انتشار سهام جدید به ۱۶٪ می‌پرد و تقاطع با IOS بودجهٔ بهینه ۲۵۰ را مشخص می‌کند.",
    )
    c.header("تقاطع هزینهٔ نهایی سرمایه (WMCC) و فرصت‌های سرمایه‌گذاری (IOS)", "نقطهٔ شکست سود انباشته = سود انباشته ÷ وزن سهام عادی")
    pl = Plot(c, 0, 400, 10, 24, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 100, 200, 250, 300, 400], [10, 14, 16, 18, 20, 24], "حجم سرمایهٔ جدید (میلیارد ریال)", "نرخ بازده / هزینه (٪)")
    c.polyline([
        (pl.px(0), pl.py(14)), (pl.px(200), pl.py(14)),
        (pl.px(200), pl.py(16)), (pl.px(320), pl.py(16)),
        (pl.px(320), pl.py(18.5)), (pl.px(400), pl.py(18.5)),
    ], stroke=P["PURPLE"], sw=3.5)
    c.polyline([
        (pl.px(0), pl.py(22)), (pl.px(120), pl.py(22)),
        (pl.px(120), pl.py(18)), (pl.px(250), pl.py(18)),
        (pl.px(250), pl.py(14.5)), (pl.px(360), pl.py(14.5)),
        (pl.px(360), pl.py(12)), (pl.px(400), pl.py(12)),
    ], stroke=P["GREEN"], sw=3.2)
    pl.vdash(200, 16, color=P["GOLD"])
    pl.dot(200, 14, "نقطهٔ شکست انباشته (BP)", dx=0, dy=20, color=P["GOLD"])
    pl.dot(250, 16, f"بودجهٔ بهینه ({fa(250)})", dx=35, dy=-14, color=P["RED"])
    c.pill_text(170, 118, "فرصت‌های سرمایه‌گذاری (IOS)", size=11.5, fill=P["GREEN"])
    c.pill_text(445, 222, "هزینهٔ نهایی (WMCC)", size=11.5, fill=P["PURPLE"])
    save_svg("fin-26-mcc.svg", c.render())

    # 7. fin-27-gordon-growth.svg: Stock value = No-growth value (E1/k) + PVGO, plus ROE vs k effect
    c = Canvas(
        "تجزیهٔ ارزش سهم به ارزش بدون رشد و ارزش فرصت‌های رشد (PVGO)",
        "وقتی بازده حقوق (ROE) از نرخ تنزیل (k) بیشتر باشد نگهداری سود ارزش خلق می‌کند و با افزایش نرخ نگهداری قیمت بالا می‌رود؛ در حالت برابر قیمت ثابت و در ROE کمتر از k ارزش تخریب می‌شود.",
    )
    c.header("اثر نرخ نگهداری سود (b) بر ارزش سهم و PVGO", "فرض: سود هر سهم ۱۰۰، نرخ تنزیل k = ۲۰٪ و سه سناریو برای ROE")
    pl = Plot(c, 0, 75, 200, 900, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 20, 40, 60, 75], [200, 350, 500, 700, 900], "نرخ نگهداری سود b (٪)", "ارزش ذاتی سهم P₀")
    pl.curve(lambda b: 100 * (1 - b / 100) / (0.20 - 0.23 * (b / 100)), 0, 72, stroke=P["GREEN"], sw=3.4)
    pl.curve(lambda b: 500.0, 0, 72, stroke=P["GOLD"], sw=2.6, dash="6 5")
    pl.curve(lambda b: 100 * (1 - b / 100) / (0.20 - 0.12 * (b / 100)), 0, 72, stroke=P["PURPLE"], sw=3.2)
    pl.dot(0, 500, f"ارزش بدون رشد E₁/k = {fa(500)}", dx=90, dy=-14, color=P["GOLD"])
    c.pill_text(435, 118, "بازده بالاتر از هزینه (PVGO مثبت)", size=11.5, fill=P["GREEN"])
    c.pill_text(445, 224, "بازده برابر هزینه (PVGO صفر)", size=11.5, fill=P["GOLD"])
    c.pill_text(435, 315, "بازده کمتر از هزینه (PVGO منفی)", size=11.5, fill=P["PURPLE"])
    save_svg("fin-27-gordon-growth.svg", c.render())

    # 8. fin-27-rights-split.svg: Structural comparison of Cash Dividend vs Bonus Shares vs Stock Split vs Rights Offering
    c = Canvas(
        "مقایسهٔ اثر رویدادهای سرمایه و سود بر ترازنامه و ثروت",
        "جدول تصویری تفاوت سود نقدی، سهام جایزه، تجزیهٔ سهام و افزایش سرمایه با حق‌تقدم بر دارایی، جمع حقوق مالکانه، تعداد سهم و ارزش اسمی.",
    )
    c.header("اثر رویدادهای تقسیم سود و افزایش سرمایه بر اقلام شرکت", "کدام تصمیم پول تازه می‌آورد و کدام فقط جابه‌جایی دفتری است؟")
    headers = ["رویداد", "تعداد سهم", "ارزش اسمی", "جمع حقوق مالکانه", "نقد شرکت"]
    rows_data = [
        ("تقسیم سود نقدی", "ثابت", "ثابت", "کاهش می‌یابد", "خروج نقد (−)"),
        ("سهام جایزه (انباشته)", "افزایش", "ثابت", "ثابت (جابه‌جایی)", "بی‌اثر"),
        ("تجزیه سهام (Split)", "افزایش", "کاهش متناسب", "ثابت", "بی‌اثر"),
        ("تجزیه معکوس", "کاهش", "افزایش متناسب", "ثابت", "بی‌اثر"),
        ("آورده نقدی / حق‌تقدم", "افزایش", "ثابت", "افزایش می‌یابد", "ورود نقد (+)"),
    ]
    col_x = [445, 355, 260, 145, 38]
    col_w = [125, 86, 91, 111, 103]
    y0 = 84
    for idx, h in enumerate(headers):
        c.rect(col_x[idx], y0, col_w[idx], 42, fill=P["PURPLE"], rx=8)
        c.text(col_x[idx] + col_w[idx] / 2, y0 + 26, h, size=11.5, fill="white", weight="bold")
    for r_i, row in enumerate(rows_data):
        ry = y0 + 48 + r_i * 54
        bg = P["SOFT_G"] if r_i == 4 else (P["SOFT_P"] if r_i % 2 == 0 else P["CARD"])
        for c_i, val in enumerate(row):
            c.rect(col_x[c_i], ry, col_w[c_i], 48, fill=bg, stroke=P["GRID"], sw=1, rx=8)
            col_txt = P["GREEN"] if ("+" in val or "افزایش می‌یابد" in val) else (P["RED"] if ("−" in val or "کاهش" in val) else P["INK"])
            c.text(col_x[c_i] + col_w[c_i] / 2, ry + 28, val, size=11, fill=col_txt, weight="bold" if c_i == 0 else "normal")
    save_svg("fin-27-rights-split.svg", c.render())

    # 9. fin-28-breakeven.svg: Accounting vs Cash Break-Even (P=100, V=60, FC=100k, Dep=40k)
    c = Canvas(
        "نقطهٔ سربه‌سر حسابداری در برابر نقطهٔ سربه‌سر نقدی",
        "با حذف استهلاک غیرنقدی ۴۰ هزار واحدی از هزینهٔ ثابت ۱۰۰ هزار واحدی، نقطهٔ سربه‌سر نقدی ۱۵۰۰ واحد و حسابداری ۲۵۰۰ واحد به دست می‌آید.",
    )
    c.header("نقطهٔ سربه‌سر حسابداری و نقدی", "فرض: قیمت ۱۰۰، هزینهٔ متغیر ۶۰، هزینهٔ ثابت ۱۰۰٬۰۰۰ و استهلاک ۴۰٬۰۰۰")
    pl = Plot(c, 0, 3500, 0, 350, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 1500, 2500, 3500], [0, 100, 150, 250, 350], "تعداد تولید و فروش (Q)", "مبلغ (هزار واحد)")
    pl.curve(lambda q: 0.1 * q, 0, 3500, stroke=P["PURPLE"], sw=3.3)
    pl.curve(lambda q: 100 + 0.06 * q, 0, 3500, stroke=P["RED"], sw=2.8)
    pl.curve(lambda q: 60 + 0.06 * q, 0, 3500, stroke=P["GREEN"], sw=3.0, dash="7 5")
    pl.vdash(1500, 150, color=P["GREEN"])
    pl.vdash(2500, 250, color=P["RED"])
    pl.dot(1500, 150, f"سربه‌سر نقدی ({fa(1500)})", dx=-24, dy=-20, color=P["GREEN"])
    pl.dot(2500, 250, f"سربه‌سر حسابداری ({fa(2500)})", dx=-20, dy=-18, color=P["RED"])
    c.pill_text(475, 118, "درآمد فروش (TR)", size=11.5, fill=P["PURPLE"])
    c.pill_text(485, 224, "هزینه کل حسابداری", size=11.5, fill=P["RED"])
    c.pill_text(475, 290, "هزینه نقدی (بدون استهلاک)", size=11.5, fill=P["GREEN"])
    save_svg("fin-28-breakeven.svg", c.render())

    # 10. fin-28-ebit-eps.svg: EBIT-EPS Indifference Point
    c = Canvas(
        "نقطهٔ بی‌تفاوتی تأمین مالی (EBIT-EPS)",
        "تلاقی دو خط سهام و بدهی در سود عملیاتی ۸۰ و سود هر سهم ۳۲۰ است؛ بالای این نقطه اهرم مالی EPS را بیشتر بالا می‌برد.",
    )
    c.header("تحلیل نقطهٔ بی‌تفاوتی تأمین مالی (EBIT − EPS)", "بالای نقطهٔ بی‌تفاوتی، بدهی به سود هر سهم بیشتر کمک می‌کند؛ زیر آن سهام امن‌تر است")
    pl = Plot(c, 0, 140, -320, 800, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 40, 80, 120, 140], [-320, 0, 320, 560, 800], "سود عملیاتی (EBIT)", "سود هر سهم (EPS)", zero_line=True)
    pl.curve(lambda e: 4 * e, 0, 140, stroke=P["GREEN"], sw=3.2)
    pl.curve(lambda e: 8 * (e - 40), 0, 140, stroke=P["PURPLE"], sw=3.4)
    pl.vdash(80, 320, color=P["GOLD"])
    pl.hdash(80, 320, color=P["GOLD"])
    pl.dot(80, 320, f"نقطهٔ بی‌تفاوتی ({fa(80)} , {fa(320)})", dx=-46, dy=-20, color=P["GOLD"])
    pl.dot(40, 0, f"بهره ({fa(40)})", dx=10, dy=20, color=P["PURPLE"])
    c.pill_text(425, 118, "طرح با بدهی (شیب تندتر)", size=11.5, fill=P["PURPLE"])
    c.pill_text(460, 232, "طرح تمام‌سهام (شیب کمتر)", size=11.5, fill=P["GREEN"])
    save_svg("fin-28-ebit-eps.svg", c.render())

    # 11. fin-29-ccc.svg: Cash Conversion Cycle + Miller-Orr Cash Bounds
    c = Canvas(
        "چرخهٔ تبدیل وجه نقد و الگوی کنترلی میلر-اور",
        "نمودار بالایی دورهٔ عملیاتی (انبار + وصول) منهای دورهٔ پرداخت را نشان می‌دهد و نمودار پایینی کران بالا، نقطهٔ بازگشت بهینه و کران پایین نقد را نمایش می‌دهد.",
    )
    c.header("چرخهٔ تبدیل وجه نقد (CCC) و مدیریت نقد میلر-اور", "چرخهٔ نقد = دورهٔ موجودی + دورهٔ وصول − مهلت پرداخت به تأمین‌کننده")
    c.rect(28, 74, 544, 132, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 96, "چرخهٔ عملیاتی (۱۰۵ روز) و چرخهٔ تبدیل وجه نقد (۷۵ روز)", size=12.5, fill=P["PURPLE"])
    # Operating cycle bar from x=70 to x=510
    c.rect(70, 114, 250, 30, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.6, rx=6)
    c.text(195, 133, "دورهٔ موجودی (DIO = ۶۰ روز)", size=11, fill=P["PURPLE"])
    c.rect(322, 114, 188, 30, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.6, rx=6)
    c.text(416, 133, "دورهٔ وصول (DSO = ۴۵ روز)", size=11, fill=P["GREEN"])
    # Payables below DIO, CCC remainder
    c.rect(70, 158, 125, 30, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.6, rx=6)
    c.text(132, 177, "پرداخت (DPO = ۳۰)", size=10.5, fill=P["GOLD"])
    c.rect(198, 158, 312, 30, fill=P["PURPLE"], rx=6)
    c.text(354, 177, "چرخهٔ تبدیل وجه نقد (CCC = ۷۵ روز نیازمند تأمین مالی)", size=11, fill="white")

    # Bottom panel: Miller-Orr
    c.rect(28, 218, 544, 184, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 240, "مدل کنترل تصادفی نقد میلر-اور:  H = 3Z* − 2L", size=12.5, fill=P["GREEN"])
    c.line(76, 264, 540, 264, stroke=P["RED"], sw=2, dash="6 4")
    c.line(76, 326, 540, 326, stroke=P["GREEN"], sw=2.2, dash="6 4")
    c.line(76, 366, 540, 366, stroke=P["GOLD"], sw=2.2)
    c.text(52, 268, "H", size=12, fill=P["RED"], ltr=True)
    c.text(52, 330, "Z*", size=12, fill=P["GREEN"], ltr=True)
    c.text(52, 370, "L", size=12, fill=P["GOLD"], ltr=True)
    # Random walk hitting H then jumping down to Z*, then hitting L jumping up to Z*
    c.polyline([(82, 326), (118, 312), (148, 286), (176, 298), (204, 264)], stroke=P["PURPLE"], sw=2.4)
    c.line(204, 264, 204, 326, stroke=P["RED"], sw=2, dash="3 3", marker_end="arrR")
    c.polyline([(204, 326), (242, 344), (275, 335), (308, 355), (336, 366)], stroke=P["PURPLE"], sw=2.4)
    c.line(336, 366, 336, 326, stroke=P["GOLD"], sw=2, dash="3 3", marker_end="arrY")
    c.polyline([(336, 326), (382, 310), (425, 318), (470, 296), (520, 312)], stroke=P["PURPLE"], sw=2.4)
    c.text(248, 282, "خرید اوراق (H−Z*)", size=10.5, fill=P["RED"])
    c.text(388, 352, "فروش اوراق (Z*−L)", size=10.5, fill=P["GOLD"])
    save_svg("fin-29-ccc.svg", c.render())

    # 12. fin-30-cashflow.svg: Free Cash Flow Identity (CFFA = OCF - NCS - dNWC = CF_Debt + CF_Equity)
    c = Canvas(
        "هویت جریان نقد دارایی‌ها و تجزیهٔ دوپونت",
        "جریان نقد عملیاتی پس از کسر مخارج سرمایه‌ای خالص و تغییر سرمایه در گردش برابر جریان نقد آزاد شرکت است که به بستانکاران و مالکان می‌رسد.",
    )
    c.header("هویت بنیادی جریان نقد شرکت و تجزیهٔ دوپونت", "CFFA = OCF − NCS − ΔNWC  =  CF(بستانکاران) + CF(سهامداران)")
    c.box_label(185, 76, 230, 52, "جریان نقد عملیاتی (OCF)", "EBIT + استهلاک − مالیات پرداختی", fill=P["SOFT_P"], stroke=P["PURPLE"])
    c.box_label(45, 160, 235, 52, "− مخارج سرمایه‌ای خالص (NCS)", "دارایی ثابت پایان − آغاز + استهلاک", fill=P["SOFT_Y"], stroke=P["GOLD"])
    c.box_label(320, 160, 235, 52, "− تغییر سرمایه در گردش (ΔNWC)", "تغییر خالص (دارایی جاری − بدهی جاری)", fill=P["SOFT_Y"], stroke=P["GOLD"])
    c.line(250, 128, 175, 160, stroke=P["INK"], sw=1.8, marker_end="arrI")
    c.line(350, 128, 425, 160, stroke=P["INK"], sw=1.8, marker_end="arrI")
    c.box_label(165, 240, 270, 52, "جریان نقد آزاد دارایی‌ها (CFFA / FCFF)", "وجه قابل توزیع میان همهٔ تأمین‌کنندگان سرمایه", fill=P["SOFT_G"], stroke=P["GREEN"])
    c.line(175, 212, 245, 240, stroke=P["GREEN"], sw=1.8, marker_end="arrG")
    c.line(425, 212, 355, 240, stroke=P["GREEN"], sw=1.8, marker_end="arrG")
    c.box_label(45, 326, 235, 54, "جریان نقد بستانکاران", "بهرهٔ پرداختی − خالص وام‌گیری جدید", fill=P["CARD"], stroke=P["PURPLE"])
    c.box_label(320, 326, 235, 54, "جریان نقد سهامداران", "سود سهام پرداختی − خالص انتشار سهام", fill=P["CARD"], stroke=P["GREEN"])
    c.line(250, 292, 175, 326, stroke=P["PURPLE"], sw=1.8, marker_end="arrP")
    c.line(350, 292, 425, 326, stroke=P["GREEN"], sw=1.8, marker_end="arrG")
    save_svg("fin-30-cashflow.svg", c.render())

    # 13. fin-30-dupont-growth.svg: EFN vs Sales Growth Rate showing IGR & SGR
    # Suppose A/S=1.0, L*/S=0.2, PM=10%, b=0.5, ROE=20% => ROA=10%
    # IGR = 0.05/0.95 = 5.263%, SGR = 0.10/0.90 = 11.111%
    # Assets = 100, L* = 20, Debt = 30, E = 50, S0 = 100 => A/S=1.0, L*/S=0.2
    # EFN(g) = (1.0 - 0.2)*100*g - 10*(1+g)*0.5 = 80*g - 5 - 5*g = 75*g - 5
    #Wait: when EFN=0 => g = 5/75 = 6.67%? Wait: why IGR formula gives b*ROA/(1-b*ROA) = 0.05/0.95 = 5.26%? Because in IGR ALL L is fixed (L*/S=0)! If L*/S=0: EFN(g)=100g - 5(1+g)=95g-5=0 => g=5/95=5.263%!
    # And for SGR (constant D/E => spontaneous & financial debt grows with E): EFN_eq(g) = 0 when ΔA/A = ΔE/E => g = b*ROE/(1-b*ROE) = 11.11%!
    igr = 0.05 / 0.95 * 100  # 5.263%
    sgr = 0.10 / 0.90 * 100  # 11.111%
    c = Canvas(
        "نیاز مالی خارجی (EFN)، نرخ رشد داخلی و نرخ رشد پایدار",
        "بدون هیچ استقراضی حداکثر رشد با سود انباشته IGR=۵٫۲۶٪ و با حفظ نسبت بدهی به حقوق SGR=۱۱٫۱۱٪ است؛ رشد فراتر نیاز به انتشار سهام دارد.",
    )
    c.header("نیاز مالی خارجی در برابر نرخ رشد فروش (IGR و SGR)", "فرض: دارایی ۱۰۰، حقوق ۵۰، حاشیه سود ۱۰٪، نگهداری سود ۵۰٪")
    pl = Plot(c, 0, 20, -6, 15, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 5, 11, 15, 20], [-5, 0, 5, 10, 15], "نرخ رشد فروش g (٪)", "نیاز مالی خارجی (EFN)", zero_line=True)
    # Curve 1: Zero new borrowing (L fixed): EFN(g) = 100*(g/100) - 5*(1+g/100)
    pl.curve(lambda g: 95 * (g / 100) - 5, 0, 20, stroke=P["PURPLE"], sw=3.3)
    # Curve 2: Constant D/E (borrowing grows proportionally with E: 1:1 => every 1 retained allows 1 debt, so funds=2*5*(1+g)): NewEqNeeded = 50*(g/100) - 5*(1+g/100) = 45*g/100 - 5
    pl.curve(lambda g: 45 * (g / 100) - 5, 0, 20, stroke=P["GREEN"], sw=3.3)
    pl.dot(igr, 0, f"رشد داخلی IGR = {fa('5.26')}٪", dx=6, dy=-16, color=P["PURPLE"])
    pl.dot(sgr, 0, f"رشد پایدار SGR = {fa('11.11')}٪", dx=22, dy=20, color=P["GREEN"])
    c.text(435, 128, "بدون استقراض (منحنی بالایی)", size=11.5, fill=P["PURPLE"])
    c.text(430, 240, "با حفظ نسبت D/E (منحنی پایینی)", size=11.5, fill=P["GREEN"])
    save_svg("fin-30-dupont-growth.svg", c.render())

    # 14. fin-31-risk-return.svg: Negative correlation scatter (-1 < rho < 0) + CV comparison
    c = Canvas(
        "نمودار پراکندگی همبستگی منفی و مقایسهٔ ضریب تغییرات (CV)",
        "ابر نقاط از بالا-چپ به پایین-راست کشیده شده ولی روی یک خط نیست، پس همبستگی بین منفی یک و صفر است؛ در کنار آن ضریب تغییرات ریسک هر واحد بازده را می‌سنجد.",
    )
    c.header("خواندن همبستگی منفی از ابر نقاط و ریسک نسبی (CV)", "اگر ریسک مطلق دو دارایی برابر باشد، دارایی با بازده کمتر CV بزرگ‌تر (ریسک نسبی بیشتر) دارد")
    pl = Plot(c, 0, 25, -5, 25, left=70, right=340, top=88, bottom=340)
    pl.draw_axes([0, 10, 20], [-5, 5, 15, 25], "بازده دارایی الف (٪)", "بازده دارایی ب (٪)", zero_line=True)
    pts = [(3, 21), (5, 17), (7, 19), (9, 13), (11, 15), (13, 10), (15, 11), (17, 6), (19, 8), (21, 3), (23, 4)]
    pl.curve(lambda x: 23.5 - 0.88 * x, 2, 24, stroke=P["GOLD"], sw=2.2, dash="5 4")
    for x, y in pts:
        c.circle(pl.px(x), pl.py(y), r=4.8, fill=P["PURPLE"], stroke="white", sw=1.5)
    c.text(215, 102, "همبستگی منفی ناقص (بین −۱ و ۰)", size=11.5, fill=P["PURPLE"], ltr=False)

    # Right side CV comparison box
    c.rect(368, 88, 204, 254, fill=P["CARD"], stroke=P["GREEN"], sw=1.8, rx=14)
    c.text(470, 116, "مقایسهٔ ضریب تغییرات", size=13, fill=P["GREEN"])
    c.text(470, 138, "CV = σ / E(R)", size=12.5, fill=P["INK"], ltr=True)
    c.rect(384, 158, 172, 74, fill=P["SOFT_P"], rx=10)
    c.text(470, 182, "طرح الف: μ=10٪  σ=8٪", size=11.5, fill=P["INK"])
    c.text(470, 210, "CV(A) = 8 / 10 = 0.80", size=12, fill=P["PURPLE"], ltr=True)
    c.rect(384, 248, 172, 74, fill=P["SOFT_G"], rx=10)
    c.text(470, 272, "طرح ب: μ=20٪  σ=8٪", size=11.5, fill=P["INK"])
    c.text(470, 300, "CV(B) = 8 / 20 = 0.40", size=12, fill=P["GREEN"], ltr=True)
    c.text(470, 366, "انحراف معیار برابر ← CV(B) نصف است", size=11.5, fill=P["MUTED"])
    save_svg("fin-31-risk-return.svg", c.render())

    # 13. fin-29-eoq-miller-orr.svg: Baumol EOQ total-cost minimum & Miller-Orr stochastic cash band
    c = Canvas(
        "الگوی قطعی نقد بومول و کران‌های کنترلی میلر-اور",
        "نمودار چپ کمینه هزینه کل نقد را در نقطه تلاقی هزینه نگهداری و انتقال بومول نشان می‌دهد و نمودار راست کران‌های L و Z* و H را در نوسان تصادفی میلر-اور ترسیم می‌کند.",
        w=600,
        h=446,
    )
    c.header("مدیریت نقد: الگوی بومول (قطعی) و میلر-اور (تصادفی)", "در بومول با برابری دو هزینه، C* به دست می‌آید؛ در میلر-اور فاصله تا سقف دو برابر فاصله تا کف است")
    c.text(175, 80, "الگوی بومول (تلاقی هزینه انتقال و نگهداری)", size=11.4, fill=P["PURPLE"], rtl=True)
    c.text(445, 80, "الگوی میلر-اور (نوار کنترل نقد)", size=11.4, fill=P["GREEN"], rtl=True)

    # Left: Baumol EOQ Plot (T=500, b=10, i=0.10 => C*=100, TC_min=10)
    pl = Plot(c, 0, 200, 0, 20, left=60, right=286, top=110, bottom=338)
    pl.draw_axes([0, 50, 100, 150, 200], [0, 5, 10, 15, 20], "اندازه انتقال نقد (C)", "هزینه")
    pl.curve(lambda cv: 0.05 * cv + 500.0 / cv, 32, 200, stroke=P["PURPLE"], sw=3.0)
    pl.curve(lambda cv: 500.0 / cv, 28, 200, stroke=P["GOLD"], sw=2.1, dash="6 4")
    pl.curve(lambda cv: 0.05 * cv, 0, 200, stroke=P["GREEN"], sw=2.1, dash="4 3")
    pl.vdash(100, 10, color=P["PURPLE"])
    pl.dot(100, 10, f"کمینه={fa(100)}", dx=4, dy=-16, color=P["PURPLE"])
    pl.dot(100, 5, f"تلاقی={fa(5)}", dx=48, dy=3, color=P["GREEN"])
    c.pill_text(226, 134, "هزینه کل", size=10.2, fill=P["PURPLE"], rtl=True)
    c.pill_text(242, 260, "نگهداری", size=9.8, fill=P["GREEN"], rtl=True)
    c.pill_text(220, 316, "انتقال", size=9.8, fill=P["GOLD"], rtl=True)

    # Right: Miller-Orr control band card (H=132, Z*=222, L=267 -> 90px vs 45px exact 2:1 ratio)
    c.rect(304, 96, 278, 248, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=12)
    c.line(322, 132, 540, 132, stroke=P["RED"], sw=1.8, dash="6 4")
    c.line(322, 222, 540, 222, stroke=P["PURPLE"], sw=2.0)
    c.line(322, 267, 540, 267, stroke=P["GOLD"], sw=1.8, dash="6 4")
    c.text(560, 136, "H", size=12, fill=P["RED"], ltr=True)
    c.text(560, 226, "Z*", size=12, fill=P["PURPLE"], ltr=True)
    c.text(560, 271, "L", size=12, fill=P["GOLD"], ltr=True)

    # Cash path hitting H (x=395) -> drop to Z*, then hitting L (x=475) -> rise to Z*
    c.polyline([(326, 242), (344, 212), (362, 230), (378, 175), (395, 132)], stroke=P["INK"], sw=2.2)
    c.line(395, 132, 395, 222, stroke=P["PURPLE"], sw=2.2, marker_end="arrP")
    c.pill_text(395, 114, "خرید اوراق به پایین", size=9.8, fill=P["PURPLE"], rtl=True)

    c.polyline([(395, 222), (416, 236), (434, 204), (454, 248), (475, 267)], stroke=P["INK"], sw=2.2)
    c.line(475, 267, 475, 222, stroke=P["GREEN"], sw=2.2, marker_end="arrG")
    c.pill_text(475, 290, "فروش اوراق به بالا", size=9.8, fill=P["GREEN"], rtl=True)
    c.polyline([(475, 222), (496, 198), (518, 215), (534, 190)], stroke=P["INK"], sw=2.2)

    c.text(443, 326, "نسبت ۲ به ۱: فاصله بالا دو برابر فاصله پایین", size=10.2, fill=P["MUTED"], rtl=True)
    c.rect(18, 398, 564, 34, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=8)
    c.text(170, 419, "Baumol: C* = sqrt(2bT / i)", size=10.4, fill=P["PURPLE"], weight="bold", ltr=True)
    c.text(438, 419, "Miller-Orr: H = 3Z* - 2L  |  E(C) = (4Z* - L)/3", size=10.2, fill=P["INK"], weight="bold", ltr=True)
    save_svg("fin-29-eoq-miller-orr.svg", c.render())

    # 14. fin-31-sml-diversification.svg: Diversification risk reduction + CAPM SML alpha plot
    c = Canvas(
        "کاهش ریسک غیرسیستماتیک با متنوع‌سازی و خط بازار اوراق بهادار (SML)",
        "منحنی چپ افت ریسک کل سبد به سمت کف ریسک سیستماتیک را با افزایش تعداد سهام نشان می‌دهد و نمودار راست خط SML و جایگاه دارایی‌های کم‌قیمت و گران‌قیمت را ترسیم می‌کند.",
        w=600,
        h=446,
    )
    c.header("تنوع‌بخشی سبد سهام و خط بازار اوراق بهادار (SML)", "تنوع‌بخشی ریسک خاص را حذف می‌کند؛ تنها بتا در بازار متعادل بازده اضافی می‌آفریند")
    c.text(175, 80, "حذف ریسک خاص با افزایش تعداد سهام (N)", size=11.2, fill=P["PURPLE"], rtl=True)
    c.text(456, 80, "خط تعادل CAPM و آلفای دارایی (SML)", size=11.2, fill=P["GREEN"], rtl=True)

    # Left: Diversification curve (total risk = 15 + 18/sqrt(N))
    pl1 = Plot(c, 1, 30, 10, 35, left=60, right=286, top=110, bottom=338)
    pl1.draw_axes([1, 10, 20, 30], [10, 15, 25, 35], "تعداد سهام در سبد (N)", "ریسک (٪)")
    pl1.curve(lambda n: 15.0 + 18.0 / math.sqrt(n), 1, 30, stroke=P["PURPLE"], sw=3.2)
    pl1.curve(lambda n: 15.0, 1, 30, stroke=P["GREEN"], sw=2.2, dash="6 4")
    c.line(pl1.px(4), pl1.py(15), pl1.px(4), pl1.py(24), stroke=P["GOLD"], sw=2.0, marker_end="arrY", marker_start="arrY")
    c.pill_text(pl1.px(16.5), pl1.py(28.5), "ریسک غیرسیستماتیک (قابل حذف)", size=9.6, fill=P["GOLD"], rtl=True)
    c.pill_text(pl1.px(17), pl1.py(12.8), "کف ریسک سیستماتیک", size=9.8, fill=P["GREEN"], rtl=True)

    # Right: SML (Rf=10%, Rm=20%, slope=10%)
    pl2 = Plot(c, 0, 2.0, 0, 30, left=348, right=578, top=110, bottom=338)
    pl2.draw_axes([0, 0.5, 1.0, 1.5, 2.0], [0, 10, 20, 30], "بتا (ریسک سیستماتیک β)", "بازده (٪)")
    pl2.curve(lambda b: 10.0 + 10.0 * b, 0, 2.0, stroke=P["PURPLE"], sw=3.0)
    pl2.dot(0, 10, f"Rf={fa(10)}٪", dx=34, dy=12, color=P["MUTED"])
    pl2.dot(1.0, 20, "پرتفوی بازار", dx=46, dy=-8, color=P["INK"])
    pl2.dot(0.8, 25, "کم‌قیمت (آلفا مثبت)", dx=-4, dy=-16, color=P["GREEN"])
    c.line(pl2.px(0.8), pl2.py(18), pl2.px(0.8), pl2.py(25), stroke=P["GREEN"], sw=1.6, dash="3 3")
    pl2.dot(1.4, 17, "گران‌قیمت (آلفا منفی)", dx=-8, dy=20, color=P["RED"])
    c.line(pl2.px(1.4), pl2.py(24), pl2.px(1.4), pl2.py(17), stroke=P["RED"], sw=1.6, dash="3 3")

    c.rect(18, 398, 564, 34, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.2, rx=8)
    c.text(154, 419, "E(R) = Rf + β[E(Rm) - Rf]", size=10.4, fill=P["GREEN"], weight="bold", ltr=True)
    c.text(426, 419, "دارایی بالای خط SML بازده اضافی مثبت و ارزشمندی دارد", size=10.2, fill=P["INK"], rtl=True)
    save_svg("fin-31-sml-diversification.svg", c.render())
