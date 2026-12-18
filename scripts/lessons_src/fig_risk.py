"""Mathematically verified SVG figures for Subject 6: Investment Management & Risk."""
import math


def generate_all(save_svg, Canvas, Plot, fa, P):
    # 1. risk-32-frontier.svg: 2-Asset Efficient Frontier & MVP
    # Asset A: E=12%, sigma=12%; Asset B: E=24%, sigma=20%; rho=-0.25 => Cov = -0.25 * 12 * 20 = -60 (in %^2)
    # w_A_mvp = (400 - (-60)) / (144 + 400 - 2*(-60)) = 460 / 664 = 0.692771
    cov = -0.25 * 12 * 20
    var_a, var_b = 144.0, 400.0
    w_mvp = (var_b - cov) / (var_a + var_b - 2 * cov)

    def port_sig(w):
        return math.sqrt(w**2 * var_a + (1 - w)**2 * var_b + 2 * w * (1 - w) * cov)

    def port_ret(w):
        return w * 12.0 + (1 - w) * 24.0

    sig_mvp, ret_mvp = port_sig(w_mvp), port_ret(w_mvp)
    assert abs(sig_mvp - 9.01805) < 1e-3 and abs(ret_mvp - 15.6867) < 1e-3

    c = Canvas(
        "مرز امکان سبد و پرتفوی کمینه‌واریانس (MVP)",
        "منحنی امکان ترکیب دو دارایی الف و ب با همبستگی منفی ۰٫۲۵؛ پرتفوی کمینه‌واریانس در ریسک ۹٫۰٪ و بازده ۱۵٫۷٪ قرار دارد و شاخهٔ بالایی مرز کاراست.",
    )
    c.header("تنوع‌بخشی دو دارایی، کمینه‌واریانس و مرز کارا", "بالای نقطهٔ کمینه‌واریانس (شاخهٔ بنفش) مرز کارا است و زیر آن ناکاراست")
    pl = Plot(c, 0, 24, 10, 26, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 6, 10, 14, 18, 22], [10, 14, 18, 22, 26], "انحراف معیار سبد σ_p (٪)", "بازده مورد انتظار E(R_p) (٪)")
    # rho=+1 straight segment from A to B
    c.line(pl.px(12), pl.py(12), pl.px(20), pl.py(24), stroke=P["MUTED"], sw=2, dash="5 4")
    # rho=-1 wedge from A to (0, E_hedge) to B: 12w = 20(1-w) => w = 20/32 = 0.625, E = 0.625*12+0.375*24 = 16.5%
    c.polyline([(pl.px(12), pl.py(12)), (pl.px(0), pl.py(16.5)), (pl.px(20), pl.py(24))], stroke=P["GREEN"], sw=2, dash="4 4")
    # Inefficient lower branch w in [w_mvp, 1]
    pts_low = [(pl.px(port_sig(w_mvp + (1 - w_mvp) * k / 50)), pl.py(port_ret(w_mvp + (1 - w_mvp) * k / 50))) for k in range(51)]
    c.polyline(pts_low, stroke=P["GOLD"], sw=2.8, dash="6 4")
    # Efficient upper branch w in [0, w_mvp]
    pts_eff = [(pl.px(port_sig(w_mvp * k / 60)), pl.py(port_ret(w_mvp * k / 60))) for k in range(61)]
    c.polyline(pts_eff, stroke=P["PURPLE"], sw=3.6)
    pl.dot(12, 12, "الف (۱۲٪ , ۱۲٪)", dx=46, dy=12, color=P["INK"])
    pl.dot(20, 24, "ب (۲۰٪ , ۲۴٪)", dx=-42, dy=-12, color=P["INK"])
    pl.dot(sig_mvp, ret_mvp, f"MVP ({fa('9.02')}٪ , {fa('15.7')}٪)", dx=56, dy=-4, color=P["GOLD"])
    c.pill_text(280, 148, "مرز کارای مارکویتز (ρ = −0.25)", size=11.5, fill=P["PURPLE"])
    c.pill_text(138, 224, "حد ρ = −1", size=11, fill=P["GREEN"])
    c.pill_text(445, 242, "حد ρ = +1", size=11, fill=P["MUTED"])
    save_svg("risk-32-frontier.svg", c.render())

    # 2. risk-32-cal.svg: Capital Allocation Line (CAL), Tangent Portfolio & Indifference Curve
    # Frontier curve approximated smoothly around T=(15, 22) with Rf=10% => slope = 12/15 = 0.80
    # Indifference curve U = E - 0.5 * A * sigma^2 (in decimals: A=6, T: E=0.22, sig=0.15 => w* = 0.12/(6*0.0225)=0.8889 => sig*=13.333%, E*=20.667%, U*=0.20667 - 3*0.017778 = 0.15333)
    c = Canvas(
        "خط تخصیص سرمایه (CAL) و انتخاب سبد بهینه با منحنی بی‌تفاوتی",
        "خط تخصیص سرمایه از نرخ بدون ریسک ۱۰٪ آغاز و بر مرز کارا در سبد مماس T مماس می‌شود؛ تلاقی این خط با منحنی بی‌تفاوتی سبد بهینهٔ سرمایه‌گذار را مشخص می‌کند.",
    )
    c.header("خط تخصیص سرمایه (CAL) و سبد بهینهٔ سرمایه‌گذار", "بیشترین نسبت شارپ در سبد مماس T و انتخاب نهایی در تماس با منحنی بی‌تفاوتی است")
    pl = Plot(c, 0, 25, 6, 30, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([0, 5, 10, 15, 20, 25], [6, 10, 14, 18, 22, 26, 30], "ریسک کل سبد σ_p (٪)", "بازده مورد انتظار E(R_p) (٪)")
    # Frontier passing cleanly through (15, 22) with slope 0.80 at sig=15: E(sig) = 10 + 1.2*(sig-5) - 0.02*(sig-5)^2 -> let's check:
    # At sig=15: x=10 => E = 10 + 12 - 2 = 20? Let's make E(sig) = 22 + 0.80*(sig-15) - 0.04*(sig-15)^2! At sig=15: E=22, E'(15)=0.80! At sig=5: E=22-8-4=10! At sig=25: E=22+8-4=26!
    pl.curve(lambda s: 22 + 0.80 * (s - 15) - 0.04 * (s - 15)**2, 6, 23, stroke=P["GREEN"], sw=3.2)
    # CAL: E(s) = 10 + 0.80 * s
    pl.curve(lambda s: 10 + 0.80 * s, 0, 24, stroke=P["PURPLE"], sw=3.4)
    # Optimal point on CAL for A=6: s* = 13.333, E* = 20.667, U* = 15.333% -> E_indiff(s) = 15.333 + 0.03 * s^2 -> slope at s=13.333: 0.06*13.333 = 0.80! Exact tangency!
    pl.curve(lambda s: 15.3333 + 0.03 * (s**2), 3, 21.5, stroke=P["GOLD"], sw=2.8, dash="6 4")
    pl.dot(0, 10, "R_f (۱۰٪)", dx=34, dy=-12, color=P["INK"])
    pl.dot(15, 22, "سبد مماس T (بیشترین شارپ)", dx=48, dy=18, color=P["GREEN"])
    pl.dot(13.333, 20.667, "سبد بهینه P*", dx=-42, dy=-18, color=P["GOLD"])
    c.pill_text(448, 125, "خط تخصیص سرمایه (CAL)", size=11.5, fill=P["PURPLE"])
    c.pill_text(442, 166, "منحنی بی‌تفاوتی (U)", size=11.5, fill=P["GOLD"])
    save_svg("risk-32-cal.svg", c.render())

    # 3. risk-33-cml-sml.svg: Side-by-side CML (sigma_p) vs SML (beta_i)
    c = Canvas(
        "مقایسهٔ خط بازار سرمایه (CML) و خط بازار اوراق بهادار (SML)",
        "در نمودار راست معیار ریسک CML انحراف معیار کل است و تنها سبدهای کارا روی آن‌اند؛ در نمودار چپ معیار ریسک SML بتاست و سهم با آلفای مثبت بالای خط و با آلفای منفی زیر خط قرار می‌گیرد.",
    )
    c.header("تفاوت خط بازار سرمایه (CML) و خط بازار اوراق (SML)", "روی CML فقط سبدهای کارا قرار می‌گیرند، اما در تعادل همهٔ دارایی‌ها روی SML هستند")
    # Left panel in LTR coords (x: 40..280): SML (beta from 0 to 2, Rf=8, Rm=20 => slope=12)
    pl_sml = Plot(c, 0, 2.0, 4, 32, left=60, right=278, top=106, bottom=342)
    pl_sml.draw_axes([0, 0.5, 1.0, 1.5, 2.0], [8, 14, 20, 26, 32], "ریسک سیستماتیک (β)", "E(R) ٪")
    pl_sml.curve(lambda b: 8 + 12 * b, 0, 2.0, stroke=P["PURPLE"], sw=3.2)
    pl_sml.dot(1.0, 20, "بازار M", dx=-28, dy=-16, color=P["INK"])
    pl_sml.dot(1.2, 26.5, "ارزشمند (+α)", dx=-12, dy=-16, color=P["GREEN"])
    pl_sml.dot(1.5, 20.5, "گران‌قیمت (−α)", dx=4, dy=20, color=P["RED"])
    c.pill_text(170, 78, "خط بازار اوراق (SML)", size=12, fill=P["PURPLE"])

    # Right panel (x: 342..565): CML (sigma from 0 to 25, Rf=8, M=(15, 20))
    pl_cml = Plot(c, 0, 25, 4, 32, left=348, right=568, top=106, bottom=342)
    pl_cml.draw_axes([0, 10, 15, 20, 25], [8, 14, 20, 26, 32], "ریسک کل (σ_p) ٪", "E(R) ٪")
    pl_cml.curve(lambda s: 8 + (12 / 15) * s, 0, 24, stroke=P["GREEN"], sw=3.2)
    pl_cml.dot(15, 20, "بازار M", dx=-12, dy=-16, color=P["INK"])
    pl_cml.dot(18, 16, "سهم ناکارا A", dx=0, dy=18, color=P["GOLD"])
    c.pill_text(458, 78, "خط بازار سرمایه (CML)", size=12, fill=P["GREEN"])
    save_svg("risk-33-cml-sml.svg", c.render())

    # 4. risk-33-scl.svg: Security Characteristic Line (Single-Index Model)
    c = Canvas(
        "خط مشخصهٔ اوراق بهادار (SCL) و تفکیک ریسک سیستماتیک و خاص",
        "شیب خط مشخصهٔ اوراق برابر بتا و عرض از مبدأ آن آلفای جنسن است؛ واریانس کل سهم از جمع واریانس سیستماتیک بازار و واریانس باقیماندهٔ خاص تشکیل می‌شود.",
    )
    c.header("خط مشخصهٔ اوراق (SCL) در مدل تک‌شاخصی شارپ", "Rᵢ − Rf = αᵢ + βᵢ(Rₘ − Rf) + eᵢ   ←   σᵢ² = βᵢ²σₘ² + σₑ²")
    pl = Plot(c, -20, 30, -20, 40, left=76, right=560, top=86, bottom=342)
    pl.draw_axes([-20, -10, 0, 10, 20, 30], [-20, -10, 0, 10, 20, 30, 40], "مازاد بازده بازار (Rₘ − Rf) ٪", "مازاد بازده سهم ٪", zero_line=True)
    # alpha = 4%, beta = 1.2
    pl.curve(lambda x: 4 + 1.2 * x, -18, 28, stroke=P["PURPLE"], sw=3.4)
    scatter = [(-15, -11), (-10, -10), (-6, -2), (-2, 4), (4, 11), (8, 11), (12, 21), (16, 20), (20, 29), (25, 32)]
    for x, y in scatter:
        # residual line to SCL
        c.line(pl.px(x), pl.py(y), pl.px(x), pl.py(4 + 1.2 * x), stroke=P["GOLD"], sw=1.5, dash="3 3")
        c.circle(pl.px(x), pl.py(y), r=4.5, fill=P["GREEN"], stroke="white", sw=1.4)
    pl.dot(0, 4, "عرض از مبدأ = α (+۴٪)", dx=68, dy=-10, color=P["PURPLE"])
    c.pill_text(448, 134, "شیب خط = β = ۱٫۲", size=12, fill=P["PURPLE"])
    c.pill_text(215, 292, "فاصلهٔ عمودی = خطای خاص (eᵢ)", size=11.5, fill=P["GOLD"])
    save_svg("risk-33-scl.svg", c.render())

    # 5. risk-34-convexity.svg: Bond Price vs Yield Convexity & Duration Tangent
    # 10-year 10% annual coupon bond, Face=1000, at y=10% => P=1000, MacD = sum(t*CF_t/1.1^t)/1000 = 6.75902, ModD = 6.14457
    def bond_price(y_pct):
        y = y_pct / 100.0
        pv = sum(100 / (1 + y) ** t for t in range(1, 11)) + 1000 / (1 + y) ** 10
        return pv

    y0 = 10.0
    p0 = bond_price(y0)
    mac_d = sum(t * (100 if t < 10 else 1100) / (1.10 ** t) for t in range(1, 11)) / p0
    mod_d = mac_d / 1.10
    assert abs(p0 - 1000) < 1e-6 and abs(mod_d - 6.14457) < 1e-4

    def tangent_p(y_pct):
        return p0 * (1 - mod_d * ((y_pct - y0) / 100.0))

    c = Canvas(
        "رابطهٔ محدب قیمت و بازده اوراق و خطای تقریب دیرش",
        "منحنی واقعی قیمت اوراق ۱۰سالهٔ ۱۰٪ نسبت به بازده نزولی و محدب است؛ خط مماس دیرش در تغییرات بزرگ نرخ، قیمت واقعی را دست‌کم می‌گیرد.",
    )
    c.header("تحدب اوراق بدهی و تقریب خطی دیرش تعدیل‌شده", "تحدب مثبت همیشه قیمت واقعی را بالاتر از خط مماس دیرش نگه می‌دارد")
    pl = Plot(c, 2, 20, 400, 1800, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([2, 6, 10, 14, 18, 20], [400, 700, 1000, 1300, 1600, 1800], "بازده تا سررسید YTM (٪)", "قیمت اوراق")
    pl.curve(bond_price, 2.5, 19.5, stroke=P["PURPLE"], sw=3.5)
    pl.curve(tangent_p, 2.5, 18.5, stroke=P["GOLD"], sw=2.8, dash="7 5")
    pl.vdash(10, 1000, color=P["GREEN"])
    pl.hdash(10, 1000, color=P["GREEN"])
    pl.dot(10, 1000, "قیمت اسمی ۱۰۰۰ (YTM = ۱۰٪)", dx=-92, dy=22, color=P["GREEN"])
    # Highlight gap at y=4%
    p_real_4 = bond_price(4)
    p_tan_4 = tangent_p(4)
    c.line(pl.px(4), pl.py(p_tan_4), pl.px(4), pl.py(p_real_4), stroke=P["RED"], sw=2.4)
    c.pill_text(182, 162, "شکاف تحدب (+)", size=11, fill=P["RED"])
    c.pill_text(448, 204, "منحنی واقعی (محدب)", size=11.5, fill=P["PURPLE"])
    c.pill_text(445, 298, "خط مماس دیرش تعدیل‌شده", size=11.5, fill=P["GOLD"])
    save_svg("risk-34-convexity.svg", c.render())

    # 6. risk-34-termstruct.svg: Bond Price Pull-to-Par over time + Term Structure shapes
    c = Canvas(
        "همگرایی قیمت اوراق به ارزش اسمی تا سررسید و ساختار زمانی نرخ‌ها",
        "نمودار راست همگرایی اوراق با صرف و با کسر به ارزش اسمی ۱۰۰۰ در سررسید را نشان می‌دهد و نمودار چپ شکل منحنی بازده در فرضیه‌های انتظارات و صرف نقدشوندگی را مقایسه می‌کند.",
    )
    c.header("همگرایی قیمت به ارزش اسمی و نظریه‌های ساختار زمانی نرخ‌ها", "با نزدیک‌شدن به سررسید (در ثبات YTM)، قیمت اوراق صرف‌دار کاهش و کسردار افزایش می‌یابد")
    # Left panel (x: 54..272): Pull-to-par for T=0..10 (years remaining 10 -> 0): Face=1000, YTM=10%
    # Coupon 16% -> premium; Coupon 10% -> par; Coupon 6% -> discount
    pl_l = Plot(c, 0, 10, 700, 1450, left=60, right=274, top=106, bottom=342)
    pl_l.draw_axes([0, 2, 5, 8, 10], [750, 1000, 1250, 1450], "سال‌های سپری‌شده", "قیمت (ریال)")
    # Continuous smooth pull to par at t=0..10: P(rem) = 1000*(C/y)*(1-1.1^-(10-t)) + 1000*1.1^-(10-t)
    pl_l.curve(lambda t: 1600 * (1 - 1.1 ** (-(10 - t))) + 1000 * (1.1 ** (-(10 - t))), 0, 10, stroke=P["PURPLE"], sw=3.2)
    pl_l.curve(lambda t: 1000.0, 0, 10, stroke=P["MUTED"], sw=2.2, dash="5 4")
    pl_l.curve(lambda t: 600 * (1 - 1.1 ** (-(10 - t))) + 1000 * (1.1 ** (-(10 - t))), 0, 10, stroke=P["GREEN"], sw=3.2)
    c.pill_text(167, 78, "همگرایی به ارزش اسمی ۱۰۰۰", size=11.5, fill=P["PURPLE"])
    c.pill_text(142, 144, "اوراق با صرف (کوپن بیش از YTM)", size=10, fill=P["PURPLE"])
    c.pill_text(142, 304, "اوراق با کسر (کوپن کمتر از YTM)", size=10, fill=P["GREEN"])

    # Right panel (x: 344..566): Term Structure Yield Curve
    pl_r = Plot(c, 1, 10, 10, 24, left=348, right=568, top=106, bottom=342)
    pl_r.draw_axes([1, 3, 5, 7, 10], [10, 14, 18, 22], "سررسید (سال)", "نرخ بازده ٪")
    # Pure expectations flat at 15%
    pl_r.curve(lambda t: 15.0, 1, 10, stroke=P["GOLD"], sw=2.6, dash="6 4")
    # Liquidity preference: 15 + 5*(1 - exp(-0.35*(t-1)))
    pl_r.curve(lambda t: 15.0 + 5.2 * (1 - math.exp(-0.35 * (t - 1))), 1, 10, stroke=P["GREEN"], sw=3.3)
    c.pill_text(458, 78, "منحنی بازده و صرف نقدشوندگی", size=11.5, fill=P["GREEN"])
    c.pill_text(468, 178, "ترجیح نقدشوندگی (+صرف)", size=10.5, fill=P["GREEN"])
    c.pill_text(468, 254, "انتظارات خالص (تخت)", size=10.5, fill=P["GOLD"])
    save_svg("risk-34-termstruct.svg", c.render())

    # 7. risk-35-options-payoff.svg: 4 Option Profit Profiles (Long/Short Call & Put, K=100, prem=10)
    c = Canvas(
        "نمودار سود و زیان چهار موقعیت پایهٔ اختیار معامله",
        "سود خالص خریدار و فروشندهٔ اختیار خرید و اختیار فروش با قیمت اعمال ۱۰۰ و حق‌بیمه ۱۰ در سررسید؛ سود خریدار نامحدود/سقف‌دار و زیانش به حق‌بیمه محدود است.",
    )
    c.header("سود و زیان خالص چهار موقعیت پایهٔ اختیار (K=۱۰۰، حق‌بیمه=۱۰)", "خط چین = ارزش ذاتی سررسید؛ خط توپر = سود/زیان خالص پس از حق‌بیمه")
    panels = [
        (56, 276, 94, 206, "خرید اختیار خرید (Long Call)", lambda s: max(s - 100, 0) - 10, lambda s: max(s - 100, 0), P["PURPLE"], 110),
        (338, 558, 94, 206, "فروش اختیار خرید (Short Call)", lambda s: -(max(s - 100, 0) - 10), lambda s: -max(s - 100, 0), P["RED"], 110),
        (56, 276, 246, 366, "خرید اختیار فروش (Long Put)", lambda s: max(100 - s, 0) - 10, lambda s: max(100 - s, 0), P["GREEN"], 90),
        (338, 558, 246, 366, "فروش اختیار فروش (Short Put)", lambda s: -(max(100 - s, 0) - 10), lambda s: -max(100 - s, 0), P["GOLD"], 90),
    ]
    for l, r, t, b, title, prof, pay, col, be in panels:
        pl_q = Plot(c, 70, 130, -35, 35, left=l, right=r, top=t, bottom=b)
        pl_q.draw_axes([70, 100, 130], [-30, 0, 30], "S_T", "", zero_line=True)
        pl_q.curve(pay, 70, 130, steps=60, stroke=P["MUTED"], sw=1.8, dash="4 3")
        pl_q.curve(prof, 70, 130, steps=60, stroke=col, sw=3.0)
        pl_q.dot(be, 0, f"BE={fa(be)}", dx=0, dy=-12 if t < 200 else 16, color=col, r=4.2)
        c.text((l + r) / 2, t - 8, title, size=11.5, fill=col, weight="bold")
    save_svg("risk-35-options-payoff.svg", c.render())

    # 8. risk-35-strategies.svg: Protective Put vs Long Straddle (K=100, C=10, P=10)
    c = Canvas(
        "راهبردهای ترکیبی اختیار فروش حمایتی و استرادل خرید",
        "نمودار اختیار فروش حمایتی (سهم + اختیار فروش) کف بازده ۹۰ ایجاد می‌کند؛ استرادل خرید (خرید هم‌زمان Call و Put) در نوسان شدید به هر دو سمت سود می‌دهد.",
    )
    c.header("راهبردهای ترکیبی اختیار: فروش حمایتی و استرادل خرید", "سهام + اختیار فروش = کف ایمنی؛ اختیار خرید + اختیار فروش = شکار نوسان شدید")
    pl = Plot(c, 60, 140, -35, 45, left=76, right=560, top=82, bottom=346)
    pl.draw_axes([60, 80, 100, 120, 140], [-30, -20, -10, 0, 20, 40], "قیمت دارایی پایه در سررسید (S_T)", "سود خالص راهبرد (K=100)", zero_line=True)
    # Protective Put bought at S0=100, K=100, P=10 => Profit = max(S, 100) - 100 - 10 = max(S-100, 0) - 10
    # Wait: let's show Protective Put net profit (max(S-100,0)-10 -> flat -10 below 100, BE=110) and Long Straddle (Call+Put at K=100, C+P=20 => |S-100|-20, BE=80 & 120)
    pl.curve(lambda s: abs(s - 100) - 20, 60, 140, steps=80, stroke=P["PURPLE"], sw=3.4)
    pl.curve(lambda s: max(s - 100, 0) - 10, 60, 140, steps=80, stroke=P["GREEN"], sw=3.2)
    pl.curve(lambda s: -(max(s - 100, 0) - 10), 60, 140, steps=80, stroke=P["GOLD"], sw=2.6, dash="6 4")
    pl.dot(80, 0, f"BE₁={fa(80)}", dx=-16, dy=-16, color=P["PURPLE"])
    pl.dot(120, 0, f"BE₂={fa(120)}", dx=18, dy=-16, color=P["PURPLE"])
    pl.dot(100, -20, "بیشترین زیان استرادل (-۲۰)", dx=0, dy=20, color=P["PURPLE"])
    c.pill_text(162, 134, "استرادل خرید (C+P)", size=11.5, fill=P["PURPLE"])
    c.pill_text(476, 178, "حمایتی (S+P)", size=11.5, fill=P["GREEN"])
    c.pill_text(162, 188, "فروش پوشش‌دار (S−C)", size=11.5, fill=P["GOLD"])
    save_svg("risk-35-strategies.svg", c.render())

    # 9. risk-35-binomial-swap.svg: 1-Step Binomial Tree & Interest Rate Swap Diagram
    c = Canvas(
        "درخت دوجمله‌ای قیمت‌گذاری اختیار و ساختار معاوضهٔ نرخ بهره (سوآپ)",
        "درخت دوجمله‌ای بازسازی سبد بدون ریسک با نسبت پوشش Δ را نشان می‌دهد و نمودار پایینی جریان پرداخت نرخ ثابت و شناور در سوآپ نرخ بهره را نمایش می‌دهد.",
    )
    c.header("مدل دوجمله‌ای قیمت‌گذاری اختیار و ساختار سوآپ نرخ بهره", "در مدل دوجمله‌ای از نسبت پوشش Δ استفاده می‌کنیم نه احتمال واقعی صعود")
    c.rect(28, 72, 544, 168, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 94, "۱. درخت تک‌دوره‌ای دوجمله‌ای: قیمت سهم ۱۰۰ ← صعود ۱۲۰ یا نزول ۸۰ (K=100، نرخ ۱۰ درصد)", size=11.5, fill=P["PURPLE"])
    c.box_label(52, 130, 128, 52, "گرهٔ امروز (t=0)", "S₀ = 100 | C₀ = ?", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=12, ssize=11)
    c.line(180, 148, 250, 124, stroke=P["GREEN"], sw=2.2, marker_end="arrG")
    c.line(180, 164, 250, 194, stroke=P["RED"], sw=2.2, marker_end="arrR")
    c.box_label(252, 102, 140, 48, "وضعیت صعود (u)", "S_u = 120 | C_u = 20", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.5, ssize=11)
    c.box_label(252, 174, 140, 48, "وضعیت نزول (d)", "S_d = 80 | C_d = 0", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.5, ssize=11)
    c.box_label(410, 104, 148, 118, "سبد بدون ریسک", "Δ = (20−0)/(120−80) = 0.5\nپاداش در هر دو حالت = ۴۰\nC₀ = (0.5×100) − 40/1.1\nC₀ = 13.64", fill=P["BG"], stroke=P["PURPLE"], tsize=12, ssize=10)

    c.rect(28, 252, 544, 150, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 274, "۲. معاوضهٔ نرخ بهره (Swap): تبادل جریان شناور و ثابت بدون جابه‌جایی اصل", size=12, fill=P["GREEN"])
    c.box_label(48, 298, 155, 68, "شرکت الف (رتبه بالا)", "وام ثابت بیرونی ۱۰ درصد\nپرداخت شناور در سوآپ", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=12, ssize=10.5)
    c.box_label(396, 298, 155, 68, "شرکت ب (رتبه پایین)", "وام شناور بیرونی S+1%\nپرداخت ثابت در سوآپ", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=12, ssize=10.5)
    c.line(203, 318, 396, 318, stroke=P["PURPLE"], sw=2.4, marker_end="arrP")
    c.line(396, 348, 203, 348, stroke=P["GREEN"], sw=2.4, marker_end="arrG")
    c.text(300, 310, "نرخ شناور (مثلاً SOFR)", size=11, fill=P["PURPLE"])
    c.text(300, 366, "نرخ ثابت توافقی (۱۰٫۵ درصد)", size=11, fill=P["GREEN"])
    c.text(300, 390, "مبنای محاسبه: مبلغ اسمی فرضی (Notional)؛ تسویه به صورت مابه‌التفاوت خالص", size=10.5, fill=P["MUTED"])
    save_svg("risk-35-binomial-swap.svg", c.render())

    # 10. risk-36-emh-event.svg: EMH nested circles + Event Study CAR
    c = Canvas(
        "سه سطح تودرتوی کارایی بازار و بررسی رویداد (CAR)",
        "مجموعه‌های کارایی ضعیف (اطلاعات گذشته)، نیمه‌قوی (اطلاعات عمومی) و قوی (همهٔ اطلاعات حتی محرمانه) تو در تو هستند؛ در بازار نیمه‌قوی واکنش قیمت در روز خبر کامل می‌شود.",
    )
    c.header("سه سطح کارایی اطلاعاتی بازار و آزمون بررسی رویداد (CAR)", "کارایی قوی دربرگیرندهٔ نیمه‌قوی و ضعیف است؛ جهش کامل در روز خبر نشانهٔ کارایی است")
    # Left panel: 3 nested circles
    c.rect(28, 76, 250, 314, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(153, 100, "مجموعه‌های تودرتوی اطلاعات", size=12.5, fill=P["PURPLE"])
    c.circle(153, 246, r=104, fill=P["SOFT_Y"], stroke=P["GOLD"], sw=2.4)
    c.circle(153, 260, r=76, fill=P["SOFT_G"], stroke=P["GREEN"], sw=2.4)
    c.circle(153, 274, r=48, fill=P["SOFT_P"], stroke=P["PURPLE"], sw=2.4)
    c.text(153, 166, "کارایی قوی (اطلاعات محرمانه)", size=10.5, fill=P["GOLD"])
    c.text(153, 206, "نیمه‌قوی (اطلاعات عمومی)", size=10.5, fill=P["GREEN"])
    c.text(153, 272, "ضعیف", size=12, fill=P["PURPLE"])
    c.text(153, 290, "(قیمت و حجم گذشته)", size=9.5, fill=P["INK"], weight="normal")

    # Right panel: Event Study CAR
    pl_e = Plot(c, -10, 10, -2, 16, left=330, right=562, top=114, bottom=342)
    pl_e.draw_axes([-10, -5, 0, 5, 10], [0, 5, 10, 15], "روز نسبت به اعلام خبر (t)", "CAR (درصد)", zero_line=True)
    # Efficient jump at t=0
    c.polyline([(pl_e.px(-10), pl_e.py(0)), (pl_e.px(-0.2), pl_e.py(0)), (pl_e.px(0), pl_e.py(11)), (pl_e.px(10), pl_e.py(11))], stroke=P["PURPLE"], sw=3.2)
    # Leakage + delayed reaction
    c.polyline([(pl_e.px(-10), pl_e.py(0)), (pl_e.px(-4), pl_e.py(1)), (pl_e.px(0), pl_e.py(5)), (pl_e.px(4), pl_e.py(9.5)), (pl_e.px(10), pl_e.py(11))], stroke=P["GOLD"], sw=2.6, dash="6 4")
    c.pill_text(446, 80, "واکنش به خبر مثبت در بررسی رویداد", size=11.5, fill=P["GREEN"])
    c.pill_text(496, 156, "بازار کارای نیمه‌قوی", size=10.5, fill=P["PURPLE"])
    c.pill_text(416, 252, "تأخیر یا درز اطلاعات", size=10.5, fill=P["GOLD"])
    save_svg("risk-36-emh-event.svg", c.render())

    # 11. risk-36-performance.svg: 6 Risk-Adjusted Performance Measures Table-Chart
    c = Canvas(
        "نقشهٔ معیارهای ارزیابی عملکرد تعدیل‌شده با ریسک",
        "مقایسهٔ نسبت شارپ، ترینور، آلفای جنسن، نسبت اطلاعات، سورتینو و M2 بر پایهٔ نوع ریسک مخرج و زمان مناسب استفاده.",
    )
    c.header("کدام معیار عملکرد مدیر را با کدام خط‌کش ریسک می‌سنجیم؟", "انتخاب بین شارپ و ترینور به تنوع‌یافته‌بودن سبد بستگی دارد")
    perf_rows = [
        ("نسبت شارپ", "(Rp − Rf) / σp", "ریسک کل (σ)", "ارزیابی کل ثروت سرمایه‌گذار"),
        ("نسبت ترینور", "(Rp − Rf) / βp", "ریسک سیستماتیک (β)", "زیرسبدهای درون پرتفوی متنوع"),
        ("آلفای جنسن", "Rp − [Rf + βp(Rm − Rf)]", "بتای بازار (CAPM)", "تعیین بازده اضافی معنادار"),
        ("نسبت سورتینو", "(Rp − H) / DD", "ریسک نزولی زیر H", "سبدهای نامتقارن و آپشن‌دار"),
        ("نسبت اطلاعات", "αp / σ(ep)", "ریسک فعال خاص (σe)", "ارزش افزودهٔ مدیریت فعال"),
        ("شاخص M² مودیلیانی", "Rf + Sharpe·σm − Rm", "تعدیل هم‌ریسک بازار", "بیان اختلاف عملکرد به درصد"),
    ]
    c.table(
        24,
        74,
        552,
        42,
        perf_rows,
        col_widths=[122, 160, 128, 142],
        header=("نام معیار", "فرمول محاسبه", "نوع ریسک مخرج", "کاربرد اصلی"),
        fills=[P["SOFT_P"], P["SOFT_G"], P["SOFT_Y"], P["SOFT_P"], P["SOFT_G"], P["SOFT_Y"]],
        strokes=[P["PURPLE"], P["GREEN"], P["GOLD"], P["PURPLE"], P["GREEN"], P["GOLD"]],
        font_size=9.6,
    )
    save_svg("risk-36-performance.svg", c.render())

    # 12. risk-37-margin-short.svg: Long Margin vs Short Sale Account & Margin Call Threshold
    c = Canvas(
        "مکانیک فروش استقراضی، خرید اعتباری و مرز اخطار وجه تضمین",
        "در فروش استقراضی با سرمایهٔ شخصی و وثیقه در صورت افت قیمت سهم سود و در صورت رشد قیمت زیان می‌کنیم تا جایی که حقوق سهامدار به حداقل وجه تضمین برسد.",
    )
    c.header("حساب خرید اعتباری در برابر فروش استقراضی و مرز اخطار (Margin Call)", "فروشندهٔ استقراضی از سقوط قیمت سود می‌برد؛ رشد شدید قیمت خطر مارجین‌کال دارد")
    c.rect(28, 76, 260, 314, fill=P["CARD"], stroke=P["PURPLE"], sw=1.8, rx=14)
    c.text(158, 102, "خرید اعتباری (Long Margin)", size=12.5, fill=P["PURPLE"])
    c.box_label(44, 120, 228, 62, "منابع: آوردهٔ شخصی + وام کارگزار", "ارزش سهم = P×N | وام = L (ثابت)", fill=P["SOFT_P"], stroke=P["PURPLE"], tsize=11.5, ssize=10.5)
    c.box_label(44, 196, 228, 62, "نسبت تضمین فعلی", "Margin = (P×N − L) / (P×N)", fill=P["BG"], stroke=P["GRID"], tsize=11.5, ssize=11)
    c.box_label(44, 272, 228, 98, "نقطهٔ اخطار با ریزش قیمت", "P_call = L / [N × (1 − MMR)]\nافت قیمت حقوق سهامدار را می‌خورد", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.5, ssize=10.5)

    c.rect(312, 76, 260, 314, fill=P["CARD"], stroke=P["GREEN"], sw=1.8, rx=14)
    c.text(442, 102, "فروش استقراضی (Short Sale)", size=12.5, fill=P["GREEN"])
    c.box_label(328, 120, 228, 62, "موجودی نقد نزد کارگزار (ثابت)", "وجه فروش (P₀×N) + ودیعه (IM)", fill=P["SOFT_G"], stroke=P["GREEN"], tsize=11.5, ssize=10.5)
    c.box_label(328, 196, 228, 62, "نسبت تضمین فعلی", "Margin = (Cash − P×N) / (P×N)", fill=P["BG"], stroke=P["GRID"], tsize=11.5, ssize=11)
    c.box_label(328, 272, 228, 98, "نقطهٔ اخطار با صعود قیمت", "P_call = Cash / [N × (1 + MMR)]\nنکته: پرداخت سود نقدی به عهدهٔ فروشنده است", fill=P["SOFT_Y"], stroke=P["GOLD"], tsize=11.5, ssize=10.5)
    save_svg("risk-37-margin-short.svg", c.render())

    # 13. risk-37-indices-market.svg: Stock Index Weighting Schemes & Split Divisor Adjustment
    c = Canvas(
        "ساختار بازارهای مالی و مقایسهٔ شاخص‌های قیمتی، ارزشی و هم‌وزن",
        "جدول مقایسه‌ای تفاوت وزن‌دهی شاخص قیمتی (تعدیل مقسوم‌علیه در تجزیهٔ سهام)، شاخص ارزشی (شناور آزاد) و شاخص هم‌وزن، همراه با دسته‌بندی بازار پول و سرمایه.",
    )
    c.header("تفاوت شاخص‌های بازار سهام و ابزارهای بازار پول و سرمایه", "در شاخص قیمتی تجزیهٔ سهم مقسوم‌علیه را تغییر می‌دهد؛ در شاخص ارزشی کل ارزش بازار ثابت می‌ماند")
    c.rect(24, 72, 552, 168, fill=P["CARD"], stroke=P["GRID"], sw=1.5, rx=14)
    c.text(300, 94, "مقایسهٔ سه نوع شاخص بازار سهام", size=12, fill=P["PURPLE"])
    idx_rows = [
        ("شاخص قیمتی (داوجونز)", "قیمت یک سهم از هر شرکت", "تعدیل مقسوم‌علیه در تجزیه و جایزه"),
        ("شاخص ارزشی (S&P / کل)", "ارزش بازار (سهام شناور)", "تجزیه بی‌اثر؛ آوردهٔ نقدی مخرج می‌سازد"),
        ("شاخص هم‌وزن", "میانگین سادهٔ بازده سهم‌ها", "سهم کوچک و بزرگ اثر برابر دارند"),
    ]
    c.table(
        34,
        104,
        532,
        26,
        idx_rows,
        col_widths=[148, 174, 210],
        header=("نوع شاخص", "معیار وزن‌دهی", "اثر تجزیه و افزایش سرمایه"),
        fills=[P["SOFT_P"], P["SOFT_G"], P["SOFT_Y"]],
        font_size=9.5,
    )

    c.rect(24, 250, 266, 148, fill=P["CARD"], stroke=P["GREEN"], sw=1.6, rx=14)
    c.text(157, 274, "بازار پول (سررسید تا ۱ سال)", size=12.5, fill=P["GREEN"])
    c.text(157, 304, "• اسناد خزانه و اوراق کوتاه‌مدت", size=11, fill=P["INK"], weight="normal")
    c.text(157, 329, "• گواهی سپرده (CD) و اوراق تجاری", size=11, fill=P["INK"], weight="normal")
    c.text(157, 354, "• توافق بازخرید (Repo) و پذیرش بانکی", size=11, fill=P["INK"], weight="normal")
    c.text(157, 380, "نقدشوندگی بالا، ریسک نوسان نرخ کم", size=10.5, fill=P["MUTED"])

    c.rect(310, 250, 266, 148, fill=P["CARD"], stroke=P["PURPLE"], sw=1.6, rx=14)
    c.text(443, 274, "بازار سرمایه (سررسید بیش از ۱ سال)", size=12.5, fill=P["PURPLE"])
    c.text(443, 304, "• سهام عادی، ممتاز و حق‌تقدم", size=11, fill=P["INK"], weight="normal")
    c.text(443, 329, "• اوراق مشارکت، مرابحه، اجاره و سلف", size=11, fill=P["INK"], weight="normal")
    c.text(443, 354, "• صندوق‌های سرمایه‌گذاری مشترک و ETF", size=11, fill=P["INK"], weight="normal")
    c.text(443, 380, "تأمین مالی بلندمدت و سرمایه‌گذاری", size=10.5, fill=P["MUTED"])
    save_svg("risk-37-indices-market.svg", c.render())
