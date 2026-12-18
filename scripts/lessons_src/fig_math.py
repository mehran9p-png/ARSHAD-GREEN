"""Mathematically verified SVG figures for Subject 2: Mathematics & Statistics."""
import math


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. math-08-limits-deriv.svg: 2-panel (Cubic Extremum/Inflection/Tangent & Rational Oblique Asymptote)
    c = Canvas(
        "مشتق، اکسترمم و عطف در برابر مجانب‌های قائم و مایل",
        "نمودار راست: نقاط بحرانی (۱−، ۲) بیشینه، (۰، ۰) عطف، (۱، ۲−) کمینه و خط مماس در (۲، ۲)؛ نمودار چپ: مجانب قائم x=1 و مجانب مایل y=2x+2.",
        h=436,
    )
    c.header(
        "هندسهٔ مشتق، نقطهٔ عطف و تحلیل مجانب‌های قائم و مایل",
        "تغییر علامت f′ اکسترمم و تغییر علامت f″ نقطهٔ عطف می‌سازد؛ تقسیم چندجمله‌ای مجانب مایل را آشکار می‌کند",
    )
    # Right panel: f(x) = x^3 - 3x on [-2.3, 2.5]
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "اکسترمم، عطف و مماس (f = x³ − 3x)", size=10.8, fill=P["PURPLE"])
    p_d = Plot(c, -2.4, 2.6, -4.5, 4.5, left=350, right=564, top=122, bottom=284)
    p_d.draw_axes([-2, -1, 0, 1, 2], [-3, 0, 2], "x", "f(x)", zero_line=True)
    p_d.curve(lambda x: x ** 3 - 3 * x, -2.18, 2.18, stroke=P["PURPLE"], sw=2.7)
    # Tangent at (2, 2): f'(2) = 12 - 3 = 9 => y = 2 + 9(x-2) for y in [-3, 4.2] => x in [1.44, 2.24]
    p_d.curve(lambda x: 2 + 9 * (x - 2), 1.45, 2.22, stroke=P["GOLD"], sw=2.2, dash="5 3")
    p_d.dot(-1, 2, "بیشینه", dx=-22, dy=-12, color=P["GREEN"])
    p_d.dot(0, 0, "عطف", dx=22, dy=-12, color=P["GOLD"])
    p_d.dot(1, -2, "کمینه", dx=-22, dy=15, color=P["RED"])
    p_d.dot(2, 2, "(۲، ۲)", dx=-24, dy=-12, color=P["PURPLE"])
    c.text(444, 348, "در x=2 شیب مماس ۹ و شیب خط عمود ۱/۹− است", size=8.6, fill=P["INK"], weight="normal")

    # Left panel: (2x^2 + 3)/(x - 1) -> x=1 vertical asymp, y=2x+2 oblique asymp
    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "مجانب قائم و مایل  (2x²+3)/(x−1)", size=10.5, fill=P["GREEN"])
    p_a = Plot(c, -4, 6, -12, 20, left=62, right=276, top=122, bottom=284)
    p_a.draw_axes([-3, 1, 5], [-10, 0, 10, 18], "x", "y", zero_line=True)
    c.line(p_a.px(1), p_a.py(-12), p_a.px(1), p_a.py(20), stroke=P["RED"], sw=1.8, dash="4 3")
    p_a.curve(lambda x: 2 * x + 2, -4, 5.8, stroke=P["GOLD"], sw=2.0, dash="6 3")
    p_a.curve(lambda x: (2 * x * x + 3) / (x - 1), -3.8, 0.56, stroke=P["GREEN"], sw=2.6)
    p_a.curve(lambda x: (2 * x * x + 3) / (x - 1), 1.44, 5.8, stroke=P["GREEN"], sw=2.6)
    c.text(p_a.px(1.3), p_a.py(-8), "x=1", size=8.8, fill=P["RED"], anchor="start", ltr=True)
    c.text(p_a.px(-2.2), p_a.py(4.5), "y=2x+2", size=8.8, fill=P["GOLD"], ltr=True)
    c.text(156, 348, "خارج قسمت تقسیم همان معادلهٔ مجانب مایل است", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 374, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 394, "در نقاط بحرانی درونی: علامت + به − در f′ بیشینه و تغییر علامت f″ نقطهٔ عطف است؛ حذف عامل مشترک حفره را پر نمی‌کند.", size=8.8, fill=P["INK"], weight="normal")
    c.text(300, 413, "شیب مجانب مایل m = lim f(x)/x و عرض از مبدأ b = lim[f(x) − mx] برای هر سمت (+∞ و −∞) جداگانه سنجیده می‌شود.", size=8.8, fill=P["PURPLE"], weight="normal")
    save_svg("math-08-limits-deriv.svg", c.render())

    # 2. math-08-integral-area.svg: Area between curves (y=2x vs y=x^2) + Consumer Surplus (D=20-q^2, S=8+4q)
    c = Canvas(
        "انتگرال معین: مساحت میان دو منحنی و کاربرد مازاد مصرف‌کننده",
        "نمودار راست: مساحت کل بین خط 2x و سهمی x² از صفر تا سه با جدا کردن ناحیهٔ پس از تقاطع x=2؛ نمودار چپ: مازاد مصرف‌کننده از انتگرال زیر تقاضا.",
        h=436,
    )
    c.header(
        "محاسبهٔ مساحت بین منحنی‌ها و انتگرال مازاد مصرف‌کننده",
        "انتگرال علامت‌دار صفر می‌شود اما مساحت واقعی برابر انتگرال قدرمطلق فاصله در هر زیربازه است",
    )
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "مساحت بین y = 2x و y = x² در [0, 3]", size=10.5, fill=P["PURPLE"])
    p_ar = Plot(c, 0, 3.3, 0, 9.5, left=350, right=564, top=122, bottom=284)
    p_ar.draw_axes([0, 1, 2, 3], [0, 4, 9], "x", "y")
    # Shade [0,2] between 2x and x^2
    poly1 = [(p_ar.px(k * 2 / 24), p_ar.py(2 * (k * 2 / 24))) for k in range(25)] + [
        (p_ar.px(2 - k * 2 / 24), p_ar.py((2 - k * 2 / 24) ** 2)) for k in range(25)
    ]
    c.polygon(poly1, fill=P["SOFT_P"], opacity=0.8)
    # Shade [2,3] between x^2 and 2x
    poly2 = [(p_ar.px(2 + k / 16), p_ar.py((2 + k / 16) ** 2)) for k in range(17)] + [
        (p_ar.px(3 - k / 16), p_ar.py(2 * (3 - k / 16))) for k in range(17)
    ]
    c.polygon(poly2, fill=P["SOFT_G"], opacity=0.8)
    p_ar.curve(lambda x: 2 * x, 0, 3.1, stroke=P["GREEN"], sw=2.5)
    p_ar.curve(lambda x: x * x, 0, 3.05, stroke=P["PURPLE"], sw=2.6)
    p_ar.dot(2, 4, "تقاطع (۲، ۴)", dx=-28, dy=-12, color=P["GOLD"])
    c.text(p_ar.px(1.0), p_ar.py(1.4), "۴/۳", size=9.2, fill=P["PURPLE"])
    c.text(p_ar.px(2.65), p_ar.py(6.5), "۴/۳", size=9.2, fill=P["GREEN"])
    c.text(444, 348, "کل مساحت = ۴/۳ + ۴/۳ = ۸/۳ (انتگرال علامت‌دار صفر!)", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "مازاد مصرف‌کننده (D=20−q², S=8+4q)", size=10.2, fill=P["GREEN"])
    p_cs = Plot(c, 0, 3.2, 0, 22, left=62, right=276, top=122, bottom=284)
    p_cs.draw_axes([0, 1, 2, 3], [0, 8, 16, 20], "q", "P")
    cs_poly = [(p_cs.px(k * 2 / 20), p_cs.py(20 - (k * 2 / 20) ** 2)) for k in range(21)] + [(p_cs.px(2), p_cs.py(16)), (p_cs.px(0), p_cs.py(16))]
    c.polygon(cs_poly, fill=P["SOFT_Y"], opacity=0.85)
    p_cs.curve(lambda q: 20 - q * q, 0, 3.1, stroke=P["PURPLE"], sw=2.6)
    p_cs.curve(lambda q: 8 + 4 * q, 0, 3.0, stroke=P["GREEN"], sw=2.6)
    p_cs.hdash(2, 16, color=P["GOLD"])
    p_cs.vdash(2, 16, color=P["GOLD"])
    p_cs.dot(2, 16, "تعادل (۲، ۱۶)", dx=-32, dy=15, color=P["GOLD"])
    c.text(p_cs.px(0.85), p_cs.py(17.8), "CS=16/3", size=9.0, fill=P["GOLD"], ltr=True)
    c.text(156, 348, "CS = ∫₀² (20 − q² − 16) dq = ۱۶/۳", size=8.8, fill=P["INK"], ltr=False)

    c.rect(20, 374, 560, 50, fill=P["SOFT_G"], stroke=P["GREEN"], sw=1.2, rx=10)
    c.text(300, 394, "تغییر متغیر معین: با انتخاب u=g(x)، حدهای بالا و پایین را هم به مقادیر u تبدیل کنید تا نیاز به بازگردانی متغیر نباشد.", size=8.8, fill=P["INK"], weight="normal")
    c.text(300, 413, "در جزءبه‌جزء (∫u dv = uv − ∫v du): تابع لگاریتم و چندجمله‌ای را معمولاً u و نمایی و مثلثاتی را dv می‌گیریم.", size=8.8, fill=P["GREEN"], weight="normal")
    save_svg("math-08-integral-area.svg", c.render())

    # 3. math-08-multivar-opt.svg: Constrained Opt Contour Plot + Hessian Classification Table
    c = Canvas(
        "بهینه‌سازی چندمتغیره (مقید و نامقید) و آزمون دترمینان هسین",
        "نمودار چپ: کمینهٔ مجموع مربعات x²+y² روی خط x+2y=10 در نقطهٔ تماس (۲، ۴) با مقدار ۲۰؛ جدول راست: طبقه‌بندی نقاط بحرانی دو متغیره.",
        h=436,
    )
    c.header(
        "آزمون هسین در بهینه‌سازی دو متغیره و کمینه‌سازی مقید خطی",
        "نقاط بحرانی از صفر کردن هر دو مشتق جزئی نخست به دست می‌آیند و با D = fₓₓfᵧᵧ − fₓᵧ² رده‌بندی می‌شوند",
    )
    # Right side: Hessian 2x2 table
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 92, "آزمون دترمینان هسین: D = fₓₓfᵧᵧ − fₓᵧ²", size=10.5, fill=P["PURPLE"])
    c.table(
        318, 104, 252, 27,
        [
            ["D بیش از ۰، fₓₓ مثبت", "کمینهٔ محلی"],
            ["D بیش از ۰، fₓₓ منفی", "بیشینهٔ محلی"],
            ["D کمتر از ۰", "نقطهٔ زینی"],
            ["D مساوی ۰", "آزمون بی‌نتیجه"],
        ],
        [134, 118],
        header=["شرط در نقطهٔ بحرانی", "نوع نقطه"],
        fills=[P["SOFT_G"], P["SOFT_P"], "#fdeaea", P["SOFT_Y"]],
        font_size=9.0,
    )
    c.box_label(318, 282, 252, 70, "قاعدهٔ فاصله از صفحه در R³", "کمینهٔ (x²+y²+z²) روی ax+by+cz=d\nبرابر d² / (a²+b²+c²) است", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10.5, ssize=9.2)

    # Left panel: x^2 + y^2 contour tangent to x + 2y = 10 at (2, 4) -> min r^2 = 20
    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "کمینهٔ x²+y² با قید x+2y=10 (لاگرانژ)", size=10.2, fill=P["GREEN"])
    p_co = Plot(c, 0, 10.5, 0, 7.0, left=60, right=276, top=122, bottom=284)
    p_co.draw_axes([0, 2, 5, 10], [0, 2, 4, 5], "x", "y")
    p_co.curve(lambda x: 5.0 - 0.5 * x, 0, 10, stroke=P["GREEN"], sw=2.7)
    p_co.curve(lambda x: math.sqrt(max(0, 10 - x * x)), 0, math.sqrt(10), stroke=P["MUTED"], sw=1.6, dash="4 3")
    p_co.curve(lambda x: math.sqrt(max(0, 20 - x * x)), 0, math.sqrt(20), stroke=P["PURPLE"], sw=2.6)
    p_co.curve(lambda x: math.sqrt(max(0, 34 - x * x)), 0, math.sqrt(34), stroke=P["GOLD"], sw=1.8, dash="5 3")
    c.line(p_co.px(0), p_co.py(0), p_co.px(2), p_co.py(4), stroke=P["RED"], sw=1.8, dash="3 3")
    p_co.dot(2, 4, "تماس (۲، ۴)", dx=34, dy=-14, color=P["PURPLE"])
    c.text(p_co.px(7.4), p_co.py(1.9), "x+2y=10", size=8.8, fill=P["GREEN"], ltr=True)
    c.text(156, 348, "در نقطهٔ تماس گرادیان هدف و قید هم‌راستایند (f=20)", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 374, 560, 50, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 394, "بیشینهٔ حاصل‌ضرب با مجموع ثابت (نامساوی حسابی-هندسی): عوامل را برابر بگیرید ← 2x+y+2z=20 برای x²yz در x=y=5, z=2.5.", size=8.7, fill=P["INK"], weight="normal")
    c.text(300, 413, "تقریب خطی دیفرانسیل: dz = zₓ dx + zᵧ dy  |  زنجیره‌ای چندمتغیره: zₓ = zᵤ uₓ + zᵥ vₓ.", size=8.9, fill=P["MUTED"], weight="normal")
    save_svg("math-08-multivar-opt.svg", c.render())

    # 4. math-09-matrix-det.svg: Determinant, Checkerboard Cofactors & Inverse Entry Formula
    c = Canvas(
        "محاسبهٔ دترمینان، علامت همسازه و استخراج تک‌خانهٔ ماتریس وارون",
        "نمودار ماتریس سه‌درسهٔ [[2,1,0],[0,3,1],[1,0,2]] با دترمینان ۱۳، شبکهٔ علامت همسازه‌ها، فرمول ترانهادهٔ همسازه برای وارون و جدول قواعد کلیدی ماتریس‌ها.",
        h=430,
    )
    c.header(
        "دترمینان، علامت شطرنجی همسازه و استخراج تک‌درایه از وارون",
        "برای خانهٔ سطر i و ستون j ماتریس معکوس، ابتدا شمارهٔ سطر و ستون را جابه‌جا کنید (Cⱼᵢ / det A)",
    )
    # Top row: Matrix M | Signs | Formula
    c.rect(396, 74, 180, 134, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.5, rx=12)
    c.text(486, 94, "ماتریس نمونه M (det = ۱۳)", size=10.8, fill=P["PURPLE"])
    c.table(414, 106, 144, 29, [["۲", "۱", "۰"], ["۰", "۳", "۱"], ["۱", "۰", "۲"]], [48, 48, 48], font_size=11.5)

    c.rect(210, 74, 174, 134, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.5, rx=12)
    c.text(297, 94, "علامت شطرنجی (-1)^(i+j)", size=10.2, fill=P["GOLD"])
    c.table(225, 106, 144, 29, [["+", "−", "+"], ["−", "+", "−"], ["+", "−", "+"]], [48, 48, 48], font_size=11.5)

    c.box_label(
        24, 74, 174, 134,
        "هدف: خانهٔ (۱، ۲) در M⁻¹",
        "۱. چرخش اندیس: C₂₁\n۲. حذف سطر ۲ و ستون ۱ ← ۲\n۳. علامت (۲+۱ فرد) ← −۲\n۴. تقسیم بر det=13 ← −۲/۱۳",
        fill=P["SOFT_G"], stroke=P["GREEN"], tsize=10.5, ssize=9.0,
    )

    c.table(
        24, 222, 552, 35,
        [
            ["وارون ضرب و ترانهاده", "(AB)⁻¹ = B⁻¹A⁻¹  •  (AB)ᵀ = BᵀAᵀ", "ترتیب عامل‌ها برعکس می‌شود (جمع پخش نمی‌شود!)"],
            ["دترمینان مضرب اسکالر", "det(kA) = kⁿ det(A)", "در ماتریس n×n عدد k از هر n سطر بیرون می‌آید"],
            ["ماتریس مثلثی و وارون", "det(مثلثی) = Π روی قطر  •  det(A⁻¹)=1/det(A)", "خارج قطر در دترمینان مثلثی بی‌تأثیر است"],
            ["معادلهٔ ماتریسی سمتی", "AX = B ⇒ X = A⁻¹B  |  XA = B ⇒ X = BA⁻¹", "جهت ضرب در معکوس باید سمت متناظر باشد"],
        ],
        [136, 224, 192],
        header=["قاعدهٔ ماتریسی", "رابطهٔ دقیق", "توضیح و دام کنکوری"],
        fills=[P["CARD"], P["SOFT_P"], P["CARD"], P["SOFT_G"]],
        font_size=9.5,
    )
    save_svg("math-09-matrix-det.svg", c.render())

    # 5. math-09-linear-systems.svg: Rouché-Capelli Consistency Table, Geometry & Eigenvalues
    c = Canvas(
        "قضیهٔ روشه-کاپلی (سازگاری و رتبه)، تقاطع صفحه‌ها و مقادیر ویژه",
        "جدول سه وضعیت دستگاه سه معادله و سه مجهول بر حسب رتبهٔ ضرایب و ماتریس افزوده، نمونهٔ حل خط مشترک و استخراج مقادیر ویژه از det(A−λI)=0.",
        h=430,
    )
    c.header(
        "تشخیص پاسخ دستگاه خطی (رتبه و روشه-کاپلی) و مقادیر ویژه",
        "تا پایان حذف گاوسی، ستون سمت راست b را همراه سطرها نگه دارید تا تناقض از بی‌نهایت جواب تفکیک شود",
    )
    c.table(
        24, 80, 552, 34,
        [
            ["r(A) = r([A:b]) = ۳", "جواب یکتا (صفر متغیر آزاد)", "تقاطع در یک نقطهٔ یکتا", "همگن فقط جواب صفر دارد"],
            ["r(A) = r([A:b]) = ۲", "۱ متغیر آزاد (بی‌نهایت جواب)", "تقاطع روی یک خط مشترک", "یک متغیر آزاد مثل z=t"],
            ["r(A) کمتر از r([A:b])", "ناسازگار (بدون جواب)", "تناقض 0 = c ≠ 0", "صفحات موازی یا منشوری"],
        ],
        [136, 146, 140, 130],
        header=["مقایسهٔ دو رتبه (n=۳)", "وضعیت پاسخ", "تفسیر هندسی", "نکتهٔ آزمونی"],
        fills=[P["SOFT_G"], P["SOFT_P"], "#fdeaea"],
        font_size=8.6,
    )
    c.box_label(
        308, 230, 268, 128,
        "نمونهٔ دستگاه پارامتری با ۳ صفحه",
        "x+y+z=4  |  x−y+2z=2  |  ax+y+4z=b\nسطر۳ = 2(سطر۱)+سطر۲ ← برای بی‌نهایت\nباید a=3 و b=10 (خط: (3−3t/2, 1+t/2, t))\nاگر a=3 ولی b≠10 ← دستگاه ناسازگار است",
        fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11, ssize=9.5,
    )
    c.box_label(
        24, 230, 268, 128,
        "مقادیر ویژه: det(A − λI) = 0",
        "ماتریس [[4, 2], [1, 3]] ← (4−λ)(3−λ)−2 = 0\nλ² − 7λ + 10 = 0  ⇒  λ₁ = 5 , λ₂ = 2\nکنترل طلایی: Σλ = اثر (tr = 4+3 = 7)\nΠλ = دترمینان (det = 12−2 = 10)",
        fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11, ssize=9.5,
    )
    c.rect(24, 372, 552, 44, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 398, "دستگاه همگن Ax = 0 همیشه جواب صفر دارد؛ شرط جواب غیربدیهی: det(A) = 0 یا داشتن ستون بدون محور است.", size=8.6, fill=P["INK"])
    save_svg("math-09-linear-systems.svg", c.render())

    # 6. math-10-prob-bayes.svg: Bayes Partition Tree + Series/Parallel Reliability
    c = Canvas(
        "درخت افراز بیز و مقایسهٔ اتصال سری و موازی در قابلیت اطمینان",
        "نمودار درختی احتمال کل و بازگشت شرطی بیز برای تولید روز (۷۰٪، خرابی ۲٪) و شب (۳۰٪، خرابی ۶٪) در برابر بلوک‌های سری و موازی.",
        h=430,
    )
    c.header(
        "درخت افراز برای قاعدهٔ بیز و قابلیت اطمینان سیستم‌های مستقل",
        "در بیز جهت شرط از معلول به علت برمی‌گردد؛ خرابی کلی جمع دو مسیر روز و شب است",
    )
    # Right side (Tree): Production shifts
    c.rect(288, 76, 290, 268, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(433, 96, "افراز بیز: احتمال شیفت شب در صورت معیوب بودن", size=10.2, fill=P["PURPLE"])
    c.box_label(506, 186, 62, 44, "کارگاه", "۱۰۰۰ عدد", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=10, ssize=8.5)
    c.line(506, 198, 448, 144, stroke=P["GREEN"], sw=2.0, marker_end="arrG")
    c.line(506, 218, 448, 272, stroke=P["GOLD"], sw=2.0, marker_end="arrY")
    c.box_label(384, 118, 64, 48, "شیفت روز", "0.70", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=9.5, ssize=9.5)
    c.box_label(384, 248, 64, 48, "شیفت شب", "0.30", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=9.5, ssize=9.5)
    c.line(384, 142, 344, 142, stroke=P["GREEN"], sw=1.8, marker_end="arrG")
    c.line(384, 272, 344, 272, stroke=P["RED"], sw=1.8, marker_end="arrP")
    c.box_label(296, 116, 48, 52, "خراب", "2%\n0.014", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=9, ssize=8.2)
    c.box_label(296, 246, 48, 52, "خراب", "6%\n0.018", fill="#fdeaea", stroke=P["RED"], tsize=9, ssize=8.2)
    c.box_label(300, 306, 266, 30, "P(خراب) = 0.032  ←  P(شب | خراب) = 18/32 = 9/16", None, fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=9.2)

    # Left side: Series vs Parallel reliability + Mutually Exclusive != Independent
    c.rect(20, 76, 256, 268, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(148, 96, "سیستم‌های سری و موازی مستقل", size=10.8, fill=P["GREEN"])
    # Series diagram
    c.text(148, 120, "سری (کارکرد هم‌زمان هر دو لازم)", size=9.3, fill=P["INK"])
    c.line(40, 144, 72, 144, stroke=P["INK"], sw=2)
    c.box_label(72, 130, 62, 28, "A: 0.9", None, fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=9.5)
    c.line(134, 144, 158, 144, stroke=P["INK"], sw=2)
    c.box_label(158, 130, 62, 28, "B: 0.8", None, fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=9.5)
    c.line(220, 144, 252, 144, stroke=P["INK"], sw=2)
    c.text(148, 174, "احتمال کارکرد سری: ۰٫۹ × ۰٫۸ = ۰٫۷۲", size=9.3, fill=P["PURPLE"])
    # Parallel diagram
    c.text(148, 198, "موازی (توقف فقط با خرابی هر دو)", size=9.3, fill=P["INK"])
    c.line(42, 244, 78, 244, stroke=P["INK"], sw=2)
    c.line(78, 224, 78, 264, stroke=P["INK"], sw=2)
    c.line(78, 224, 108, 224, stroke=P["INK"], sw=2)
    c.line(78, 264, 108, 264, stroke=P["INK"], sw=2)
    c.box_label(108, 211, 78, 24, "A: 0.9", None, fill=P["SOFT_G"], stroke=P["GREEN"], tsize=9)
    c.box_label(108, 251, 78, 24, "B: 0.8", None, fill=P["SOFT_G"], stroke=P["GREEN"], tsize=9)
    c.line(186, 224, 214, 224, stroke=P["INK"], sw=2)
    c.line(186, 264, 214, 264, stroke=P["INK"], sw=2)
    c.line(214, 224, 214, 264, stroke=P["INK"], sw=2)
    c.line(214, 244, 250, 244, stroke=P["INK"], sw=2)
    c.text(148, 292, "احتمال کارکرد موازی: ۱ − ۰٫۰۲ = ۰٫۹۸", size=9.3, fill=P["GREEN"])
    c.box_label(32, 306, 232, 30, "دو پیشامد ناسازگار با احتمال مثبت مستقل نیستند!", None, fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=8.8)

    c.rect(20, 362, 558, 52, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 383, "وزن شرط «دقیقاً یک برنده» با احتمال‌های مستقل کمتر از یک: نسبت شانس wᵢ = pᵢ/(1−pᵢ) ← سهم برنده i مساوی wᵢ / Σwⱼ است.", size=8.8, fill=P["INK"], weight="normal")
    c.text(300, 402, "ترکیب دوتایی با تکرار از پیشامد: P(Aᶜ∪Bᶜ) = 1 − P(A∩B) (متمم «هر دو»)  |  P(Aᶜ∩Bᶜ) = 1 − P(A∪B) (متمم «حداقل یکی»).", size=8.7, fill=P["PURPLE"], weight="normal")
    save_svg("math-10-prob-bayes.svg", c.render())

    # 7. math-10-discrete-dist.svg: Binomial(12, 0.25) vs Poisson(m=3) PMF Bars
    c = Canvas(
        "مقایسهٔ توزیع دوجمله‌ای B(12, 0.25) و تقریب پواسون P(λ = 3)",
        "نمودار میله‌ای جرم احتمال برای k = ۰ تا ۸ در توزیع دوجمله‌ای (میانگین ۳ و واریانس ۲٫۲۵) در برابر پواسون (میانگین و واریانس مساوی ۳).",
        h=434,
    )
    c.header(
        "مقایسهٔ تابع جرم احتمال دوجمله‌ای و پواسون در میانگین برابر ۳",
        "وقتی n بزرگ و p کوچک باشد (m = np ثابت)، توزیع دوجمله‌ای به پواسون همگرا می‌شود",
    )
    p_b = Plot(c, -0.5, 8.5, 0, 0.30, left=76, right=560, top=80, bottom=306)
    p_b.draw_axes(list(range(9)), [0, 0.1, 0.2, 0.25], "تعداد موفقیت / رخداد (k)", "احتمال P(X=k)", xfmt=fa, yfmt=lambda v: fa(f"{v:.2f}"))
    for k in range(9):
        pb = math.comb(12, k) * (0.25 ** k) * (0.75 ** (12 - k))
        pp = math.exp(-3.0) * (3.0 ** k) / math.factorial(k)
        # Binomial bar (left half)
        x1 = p_b.px(k - 0.32)
        w1 = p_b.px(k - 0.02) - x1
        y1 = p_b.py(pb)
        c.rect(x1, y1, w1, p_b.bottom - y1, fill=P["PURPLE"], stroke=P["INK"], sw=0.8, rx=2)
        # Poisson bar (right half)
        x2 = p_b.px(k + 0.02)
        w2 = p_b.px(k + 0.32) - x2
        y2 = p_b.py(pp)
        c.rect(x2, y2, w2, p_b.bottom - y2, fill=P["GREEN"], stroke=P["INK"], sw=0.8, rx=2)

    # Legend inside upper right
    c.rect(340, 88, 212, 54, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=8)
    c.rect(350, 99, 12, 12, fill=P["PURPLE"], stroke=P["INK"], sw=0.8, rx=2)
    c.text(370, 110, "B(12, 0.25): μ=3, σ²=2.25", size=9.5, fill=P["PURPLE"], anchor="start", ltr=True)
    c.rect(350, 121, 12, 12, fill=P["GREEN"], stroke=P["INK"], sw=0.8, rx=2)
    c.text(370, 132, "Poisson(3): μ=3, σ²=3.00", size=9.5, fill=P["GREEN"], anchor="start", ltr=True)

    c.rect(24, 360, 552, 58, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 381, "آزمون نسبت واریانس به میانگین: دوجمله‌ای (σ²/μ = 1−p کمتر از ۱)  |  پواسون (σ² = μ)  |  دوجمله‌ای منفی (σ²/μ = 1/p بیش از ۱).", size=8.6, fill=P["INK"], weight="normal")
    c.text(300, 400, "فقط دو توزیع هندسی (گسسته) و نمایی (پیوسته) دارای خاصیت بی‌حافظگی هستند؛ زمان انتظار بین رخدادهای پواسون نمایی است.", size=8.7, fill=P["PURPLE"], weight="normal")
    save_svg("math-10-discrete-dist.svg", c.render())

    # 8. math-10-continuous-dist.svg: Standard Normal Bands & Continuity Correction
    c = Canvas(
        "توزیع نرمال استاندارد، بازه‌های اطمینان کلیدی و تصحیح پیوستگی",
        "منحنی چگالی نرمال استاندارد با نمایش بازه‌های ۶۸٫۳٪ (۱±)، ۹۰٪ (۱٫۶۴±) و ۹۵٪ (۱٫۹۶±) و قانون تصحیح نیم‌واحدی دوجمله‌ای به نرمال.",
        h=430,
    )
    c.header(
        "نرمال استاندارد Φ(z)، تقارن دُم‌ها و تصحیح پیوستگی دوجمله‌ای",
        "در توزیع متقارن Z: احتمال بیرون از ±1.96 برابر ۵٪ (در هر دم ۲٫۵٪) و بیرون از ±1.645 برابر ۱۰٪ است",
    )
    pl = Plot(c, -3.4, 3.4, 0, 0.45, left=76, right=560, top=80, bottom=306)
    pl.draw_axes([-2.58, -1.96, -1, 0, 1, 1.96, 2.58], [0, 0.2, 0.4], "نمرهٔ استاندارد (z)", "چگالی φ(z)", xfmt=lambda v: fa(f"{v:.2g}"), yfmt=lambda v: fa(f"{v:.1f}"))
    phi = lambda z: math.exp(-0.5 * z * z) / math.sqrt(2 * math.pi)
    # 95% band [-1.96, 1.96]
    pts95 = [(pl.px(-1.96), pl.py(0))] + [(pl.px(-1.96 + 3.92 * k / 50), pl.py(phi(-1.96 + 3.92 * k / 50))) for k in range(51)] + [(pl.px(1.96), pl.py(0))]
    c.polygon(pts95, fill=P["SOFT_P"], opacity=0.7)
    # 68.3% band [-1, 1]
    pts68 = [(pl.px(-1), pl.py(0))] + [(pl.px(-1 + 2 * k / 30), pl.py(phi(-1 + 2 * k / 30))) for k in range(31)] + [(pl.px(1), pl.py(0))]
    c.polygon(pts68, fill=P["SOFT_G"], opacity=0.85)
    # Right tail > 1.96
    pts_rt = [(pl.px(1.96), pl.py(0))] + [(pl.px(1.96 + 1.44 * k / 20), pl.py(phi(1.96 + 1.44 * k / 20))) for k in range(21)] + [(pl.px(3.4), pl.py(0))]
    c.polygon(pts_rt, fill="#f9d8d4", opacity=0.85)
    pl.curve(phi, -3.4, 3.4, stroke=P["PURPLE"], sw=3.0)
    c.line(pl.px(0), pl.py(0), pl.px(0), pl.py(phi(0)), stroke=P["MUTED"], sw=1.4, dash="4 3")
    c.pill_text(pl.px(0), pl.py(0.18), "۶۸٫۲۷٪ (±1σ)", size=10, fill=P["GREEN"])
    c.pill_text(pl.px(1.48), pl.py(0.06), "۹۵٪ (±1.96)", size=9.2, fill=P["PURPLE"])
    c.text(pl.px(2.6), pl.py(0.06), "دم ۲٫۵٪", size=9.2, fill=P["RED"])

    c.rect(24, 360, 552, 58, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 381, "تصحیح پیوستگی: برای P(X کمتر از یا مساوی k) مرز k + 0.5 و برای P(X حداقل k) مرز k − 0.5 را با μ=np و σ=√(npq) استاندارد کنید.", size=8.6, fill=P["INK"], weight="normal")
    c.text(300, 400, "نامساوی چبیشف (بدون فرض نرمال!): P(|X−μ| کمتر از kσ) حداقل برابر 1 − 1/k² است (برای k=2 حداقل ۷۵٪ و k=3 حداقل ۸۸٫۹٪).", size=8.6, fill=P["MUTED"], weight="normal")
    save_svg("math-10-continuous-dist.svg", c.render())

    # 9. math-11-skew-box.svg: Skewness Central Order + Unequal-Width Histogram / Quartiles
    c = Canvas(
        "ترتیب شاخص‌های مرکز در توزیع‌های چوله و بافت‌نگار چگالی فراوانی",
        "نمودار راست: جایگاه نما، میانه و میانگین حسابی در توزیع متقارن و چوله به راست؛ نمودار چپ: بافت‌نگار داده‌های طبقه‌ای و ربع‌های چارکی.",
        h=434,
    )
    c.header(
        "چولگی (مقایسهٔ میانگین، میانه و نما) و بافت‌نگار با عرض نابرابر",
        "در بافت‌نگار مساحت مستطیل متناسب با فراوانی است (ارتفاع = فراوانی ÷ عرض)؛ دُم بلند میانگین حسابی را می‌کشد",
    )
    # Right panel: Right-skewed curve showing Mode < Median < Mean
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "چولگی راست مثبت (دُم در مقادیر بزرگ)", size=10.5, fill=P["PURPLE"])
    p_sk = Plot(c, 0, 10, 0, 0.52, left=346, right=564, top=122, bottom=284)
    p_sk.draw_axes([2, 3.2, 4.5], [0, 0.4], "مقدار", "چگالی", xfmt=lambda v: {2: "نما", 3.2: "میانه", 4.5: "میانگین"}[v], yfmt=lambda v: "")
    # Gamma/lognormal-like skewed density: f(x) = 0.5*(x/1.8)^2 * exp(-(x/1.8 - 1)) approx -> use x*exp(-x/1.2) scaled!
    # Mode at x=2: g(x) = 0.65 * (x/2)**2 * exp(2 - x) => max at x=2 is 0.65? Wait derivative of x^2 exp(-x) zero at x=2! Scale: 0.45*(x*x*math.exp(-x)/0.5413)
    p_sk.curve(lambda x: 0.44 * (x * x * math.exp(-x) / 0.54134), 0, 9.6, stroke=P["PURPLE"], sw=2.7)
    p_sk.vdash(2.0, 0.44, color=P["GREEN"])
    p_sk.vdash(3.2, 0.34, color=P["GOLD"])
    p_sk.vdash(4.5, 0.21, color=P["RED"])
    c.text(444, 348, "در چولگی مثبت: نما کمتر از میانه کمتر از میانگین است", size=8.6, fill=P["INK"], weight="normal")

    # Left panel: Grouped Histogram & Boxplot summary (baseline [0,10]:4, [10,20]:12, [20,30]:16, [30,40]:8)
    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "بافت‌نگار طبقه‌ای و ربع‌های چارکی (N=40)", size=10.2, fill=P["GREEN"])
    p_hg = Plot(c, 0, 42, 0, 2.0, left=60, right=276, top=122, bottom=284)
    p_hg.draw_axes([0, 10, 20, 30, 40], [0, 0.8, 1.2, 1.6], "طبقه", "تراکم f/w")
    bars = [(0, 10, 0.4, P["MUTED"]), (10, 20, 1.2, P["PURPLE"]), (20, 30, 1.6, P["GREEN"]), (30, 40, 0.8, P["GOLD"])]
    for a, b, hval, col in bars:
        x0, x1 = p_hg.px(a), p_hg.px(b)
        y0 = p_hg.py(hval)
        c.rect(x0, y0, x1 - x0, p_hg.bottom - y0, fill=col, stroke=P["CARD"], sw=1.4, opacity=0.78, rx=2)
    c.line(p_hg.px(15), p_hg.py(1.8), p_hg.px(28.75), p_hg.py(1.8), stroke=P["INK"], sw=2.6)
    p_hg.dot(15, 1.8, "Q₁=15", dx=-12, dy=-12, color=P["PURPLE"], ltr=True)
    p_hg.dot(22.5, 1.8, "Me=22.5", dx=4, dy=15, color=P["GOLD"], ltr=True)
    p_hg.dot(28.75, 1.8, "Q₃=28.8", dx=18, dy=-12, color=P["RED"], ltr=True)
    c.text(156, 348, "نما = ۲۳٫۳۳  |  میانگین = ۲۲  |  انحراف چارکی = ۶٫۸۷۵", size=8.6, fill=P["INK"], weight="normal")

    c.rect(20, 374, 560, 50, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=1.2, rx=10)
    c.text(300, 394, "چولگی دوم پیرسون Sk₂ = 3(μ − Me)/σ  |  چولگی بولی B = (Q₃ + Q₁ − 2Q₂)/(Q₃ − Q₁)  |  کشیدگی اضافی γ₂ = μ₄/σ⁴ − 3.", size=8.6, fill=P["INK"], weight="normal")
    c.text(300, 413, "ترتیب میانگین‌ها برای اعداد مثبت: H کمتر یا مساوی G و G کمتر یا مساوی A (در سرعت مسافت برابر هارمونیک و در رشد مرکب هندسی بر عامل رشد!).", size=8.6, fill=P["MUTED"], weight="normal")
    save_svg("math-11-skew-box.svg", c.render())

    # 10. math-11-regression-corr.svg: OLS Scatter, Residuals & Two Regression Slopes
    # Baseline data: (1,8), (2,5), (3,6), (4,3), (5,3) => mean (3,5), b_yx = -1.2, y_hat = 8.6 - 1.2x, R^2 = 0.8
    c = Canvas(
        "رگرسیون خطی حداقل مربعات (OLS)، خطای باقیمانده و ضریب تعیین",
        "نمودار پراکنش ۵ زوج (۱،۸)، (۲،۵)، (۳،۶)، (۴،۳)، (۵،۳)، گذر خط رگرسیون ŷ = 8.6 − 1.2x از نقطهٔ میانگین‌ها (۳، ۵) و باقیمانده‌های عمودی.",
        h=430,
    )
    c.header(
        "برازش خط رگرسیون کمترین مربعات، باقیمانده‌ها و پیوند دو شیب",
        "خط رگرسیون Y روی X از مرکز داده‌ها (x̄=3, ȳ=5) گذشته و مجموع مربعات خطاهای عمودی را کمینه می‌کند",
    )
    pl = Plot(c, 0, 6, 0, 10, left=76, right=560, top=80, bottom=306)
    pl.draw_axes([0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 5, 6, 8, 10], "متغیر مستقل (x)", "متغیر پاسخ (y)")
    pts = [(1, 8), (2, 5), (3, 6), (4, 3), (5, 3)]
    yhat = lambda x: 8.6 - 1.2 * x
    # Vertical residual lines
    for xv, yv in pts:
        c.line(pl.px(xv), pl.py(yv), pl.px(xv), pl.py(yhat(xv)), stroke=P["RED"], sw=2.0, dash="4 3")
    pl.curve(yhat, 0.3, 5.7, stroke=P["PURPLE"], sw=3.0)
    for xv, yv in pts:
        dy_val = -14 if (xv, yv) in ((1, 8), (3, 6), (5, 3)) else 16
        dx_val = -12 if xv == 2 else 14
        pl.dot(xv, yv, f"({fa(xv)}، {fa(yv)})", dx=dx_val, dy=dy_val, color=P["GREEN"])
    pl.dot(3, 5, "مرکز (۳، ۵)", dx=28, dy=16, color=P["GOLD"])

    c.rect(24, 360, 552, 58, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 381, "Sxx = 10, Syy = 18, Sxy = −12  ⇒  b_yx = −1.2,  b_xy = −12/18 = −2/3  ⇒  R² = b_yx · b_xy = 0.80  و  r = −0.894", size=8.8, fill=P["INK"], ltr=False)
    c.text(300, 400, "هشدار کنکوری: همواره R² حداکثر ۱ است؛ اگر حاصل‌ضرب دو شیب گزارش‌شده بیش از یک بود، دو خط با دادهٔ واقعی ناسازگارند!", size=8.7, fill=P["RED"], weight="normal")
    save_svg("math-11-regression-corr.svg", c.render())

    # 11. math-12-sampling-ci.svg: 2-panel (Asymmetric Chi-Square CI for Variance vs Worst-Case p(1-p))
    c = Canvas(
        "فاصلهٔ اطمینان نامتقارن واریانس (کای‌دو) و تعیین حجم نمونهٔ نسبت",
        "نمودار راست: توزیع نامتقارن χ²(8) که عدد بزرگ‌تر ۱۷٫۵۴ کران پایین و عدد کوچک‌تر ۲٫۱۸ کران بالای واریانس را می‌سازد؛ نمودار چپ: بیشینهٔ p(1−p) در p=0.5.",
        h=436,
    )
    c.header(
        "فاصلهٔ اطمینان نامتقارن کای‌دو (واریانس) و طراحی حجم نمونهٔ نسبت",
        "برخلاف میانگین، فاصلهٔ اطمینان واریانس حول s² متقارن نیست؛ مخرج کوچک‌تر کران بالا و مخرج بزرگ‌تر کران پایین می‌دهد",
    )
    # Right panel: chi2(df=8) density f(x) = x^3 * exp(-x/2) / 96 (Wait Gamma(4)=6, 2^4=16 => 6*16=96!)
    # Check max: at x=6, f(6) = 216 * exp(-3)/96 ≈ 0.112
    c.rect(308, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(444, 90, "فاصلهٔ ۹۵٪ واریانس: توزیع χ² با df = 8", size=10.5, fill=P["PURPLE"])
    p_chi = Plot(c, 0, 22, 0, 0.14, left=348, right=564, top=122, bottom=284)
    p_chi.draw_axes([0, 2.18, 8, 17.5], [0, 0.05, 0.10], "χ²", "چگالی", xfmt=lambda v: fa(f"{v:.1f}"), yfmt=lambda v: fa(f"{v:.2f}"))
    f_chi = lambda x: (x ** 3) * math.exp(-x / 2.0) / 96.0 if x >= 0 else 0
    # Left tail [0, 2.18]
    pl_l = [(p_chi.px(2.18 * k / 15), p_chi.py(f_chi(2.18 * k / 15))) for k in range(16)] + [(p_chi.px(2.18), p_chi.py(0)), (p_chi.px(0), p_chi.py(0))]
    c.polygon(pl_l, fill=P["SOFT_Y"], opacity=0.9)
    # Right tail [17.535, 22]
    pl_r = [(p_chi.px(17.535), p_chi.py(0))] + [(p_chi.px(17.535 + 4.465 * k / 15), p_chi.py(f_chi(17.535 + 4.465 * k / 15))) for k in range(16)] + [(p_chi.px(22), p_chi.py(0))]
    c.polygon(pl_r, fill=P["SOFT_G"], opacity=0.9)
    p_chi.curve(f_chi, 0, 22, stroke=P["PURPLE"], sw=2.6)
    p_chi.dot(2.18, f_chi(2.18), "۲٫۱۸ (کران بالا)", dx=34, dy=-12, color=P["GOLD"])
    p_chi.dot(17.535, f_chi(17.535), "۱۷٫۵۴ (کران پایین)", dx=-32, dy=-14, color=P["GREEN"])
    c.text(444, 348, "در νs² = ۷۲: فاصلهٔ واریانس [۴٫۱۱ ، ۳۳٫۰۳] می‌شود", size=8.6, fill=P["INK"], weight="normal")

    # Left panel: p(1-p) parabola
    c.rect(20, 72, 272, 290, fill=P["CARD"], stroke=P["GRID"], sw=1.2, rx=12)
    c.text(156, 90, "حداکثر واریانس نسبت: p(1 − p) حداکثر ۰٫۲۵", size=10.5, fill=P["GREEN"])
    p_pr = Plot(c, 0, 1.0, 0, 0.30, left=62, right=276, top=122, bottom=284)
    p_pr.draw_axes([0, 0.2, 0.5, 0.8, 1.0], [0, 0.16, 0.25], "نسبت (p)", "p(1−p)", xfmt=lambda v: fa(f"{v:.1f}"), yfmt=lambda v: fa(f"{v:.2f}"))
    p_pr.curve(lambda p: p * (1 - p), 0, 1, stroke=P["GREEN"], sw=2.7)
    p_pr.vdash(0.5, 0.25, color=P["GOLD"])
    p_pr.hdash(0.5, 0.25, color=P["GOLD"])
    p_pr.dot(0.2, 0.16, "(۰٫۲، ۰٫۱۶)", dx=16, dy=-12, color=P["PURPLE"])
    p_pr.dot(0.5, 0.25, "بیشینه ۰٫۲۵", dx=0, dy=-14, color=P["GOLD"])
    c.text(156, 348, "بدون اطلاع مقدماتی یا با بازهٔ شامل ۰٫۵ مقدار p = 0.5 بگذارید", size=8.4, fill=P["INK"], weight="normal")

    c.rect(20, 374, 560, 50, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 394, "واریانس میانگین بدون جایگذاری: Var(x̄) = (1 − n/N)·S²/n  (ضریب تصحیح جامعهٔ محدود)؛ برای نصف کردن خطای معیار حجم را ۴ برابر کنید.", size=8.6, fill=P["INK"], weight="normal")
    c.text(300, 413, "حداقل حجم نمونه n = (zσ/d)² اگر اعشاری بود (مثلاً ۳۸۴٫۱۶)، برای تضمین دقت همیشه رو به بالا گرد می‌شود (۳۸۵).", size=8.7, fill=P["PURPLE"], weight="normal")
    save_svg("math-12-sampling-ci.svg", c.render())

    # 12. math-12-hypothesis-errors.svg: Hypothesis Testing H0 vs H1 Curves, Alpha, Beta & Power
    c = Canvas(
        "آزمون فرض آماری: خطای نوع اول (α)، نوع دوم (β) و توان آزمون (1 − β)",
        "توزیع آمارهٔ میانگین تحت فرض صفر (μ₀=۱۵) و فرض مقابل (μ₁=۱۷) با مرز بحرانی ۱۶٫۲ و نمایش گرافیکی α، β و توان آزمون.",
        h=430,
    )
    c.header(
        "رابطهٔ خطای نوع اول (α)، خطای نوع دوم (β) و توان آزمون (Power)",
        "کاهش سطح خطای α با سخت‌تر کردن مرز بحرانی، به‌صورت هم‌زمان خطای β را بالا و توان را پایین می‌آورد",
    )
    pl = Plot(c, 12, 20, 0, 0.56, left=76, right=560, top=80, bottom=306)
    pl.draw_axes([13, 15, 17, 19], [0, 0.2, 0.4], "برآورد میانگین (x̄)", "چگالی احتمال", xfmt=lambda v: fa(v), yfmt=lambda v: fa(f"{v:.1f}"))
    # H0 ~ N(15, 0.8^2), H1 ~ N(17, 0.8^2), critical cutoff x_c = 16.2
    sig = 0.8
    g0 = lambda x: math.exp(-0.5 * ((x - 15.0) / sig) ** 2) / (sig * math.sqrt(2 * math.pi))
    g1 = lambda x: math.exp(-0.5 * ((x - 17.0) / sig) ** 2) / (sig * math.sqrt(2 * math.pi))
    xc = 16.2
    # Shade Beta (under H1, x in [14, xc])
    p_beta = [(pl.px(14), pl.py(0))] + [(pl.px(14 + (xc - 14) * k / 20), pl.py(g1(14 + (xc - 14) * k / 20))) for k in range(21)] + [(pl.px(xc), pl.py(0))]
    c.polygon(p_beta, fill=P["SOFT_Y"], opacity=0.88)
    # Shade Alpha (under H0, x in [xc, 19])
    p_alpha = [(pl.px(xc), pl.py(0))] + [(pl.px(xc + (19 - xc) * k / 20), pl.py(g0(xc + (19 - xc) * k / 20))) for k in range(21)] + [(pl.px(19), pl.py(0))]
    c.polygon(p_alpha, fill="#f9d8d4", opacity=0.9)
    # Shade Power (under H1, x in [xc, 19.6])
    p_pow = [(pl.px(xc), pl.py(0))] + [(pl.px(xc + (19.6 - xc) * k / 30), pl.py(g1(xc + (19.6 - xc) * k / 30))) for k in range(31)] + [(pl.px(19.6), pl.py(0))]
    c.polygon(p_pow, fill=P["SOFT_G"], opacity=0.55)

    pl.curve(g0, 12.2, 18.0, stroke=P["PURPLE"], sw=2.8)
    pl.curve(g1, 14.0, 19.8, stroke=P["GREEN"], sw=2.8)
    c.line(pl.px(xc), pl.py(0), pl.px(xc), pl.py(0.54), stroke=P["RED"], sw=2.2, dash="5 3")

    c.pill_text(pl.px(15.0), pl.py(0.51), "توزیع فرض صفر (H₀)", size=9.5, fill=P["PURPLE"])
    c.pill_text(pl.px(17.4), pl.py(0.51), "توزیع فرض مقابل (H₁)", size=9.5, fill=P["GREEN"])
    c.pill_text(pl.px(16.2), pl.py(0.39), "مرز بحرانی ۱۶٫۲", size=8.8, fill=P["RED"])
    c.text(pl.px(15.65), pl.py(0.06), "β", size=11, fill=P["GOLD"], ltr=True)
    c.text(pl.px(16.6), pl.py(0.04), "α", size=11, fill=P["RED"], ltr=True)
    c.pill_text(pl.px(17.8), pl.py(0.24), "توان = 1 − β", size=9.5, fill=P["GREEN"])

    c.rect(24, 360, 552, 58, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=1.2, rx=10)
    c.text(300, 381, "خطای نوع اول (α): رد کردن H₀ درست (سطح معناداری)  |  خطای نوع دوم (β): عدم رد H₀ غلط در نقطهٔ مشخصی از H₁.", size=8.7, fill=P["INK"], weight="normal")
    c.text(300, 400, "جهت آزمون: ادعای تغییر به فرض مقابل H₁ می‌رود (اگر p کمتر یا بیشتر خواسته شد یک‌دامنه، اگر مساوی/نامساوی دودامنه).", size=8.7, fill=P["PURPLE"], weight="normal")
    save_svg("math-12-hypothesis-errors.svg", c.render())
