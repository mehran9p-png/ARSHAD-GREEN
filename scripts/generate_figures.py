"""Generate mathematically verified, crisp Persian/LTR educational SVGs for Taraz."""
import html
import importlib
import math
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIG_DIR = ROOT / "figures"
sys.path.insert(0, str(ROOT / "scripts"))

# Unified Taraz visual palette
BG = "#f8f7ff"
CARD = "#ffffff"
SOFT_P = "#efedff"
SOFT_G = "#e2f5ee"
SOFT_Y = "#fff4dc"
GRID = "#e2dff3"
INK = "#1d203b"
MUTED = "#555978"
PURPLE = "#6041d8"
GREEN = "#0a7c66"
GOLD = "#b87004"
RED = "#b83743"

FA_TRANS = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")


def fa(val):
    return str(val).translate(FA_TRANS)


class Canvas:
    def __init__(self, title, desc, w=600, h=420):
        self.w = w
        self.h = h
        self.title = title
        self.desc = desc
        self.els = []
        self.defs = []

    def add_arrow_markers(self):
        for name, color in [
            ("arrP", PURPLE),
            ("arrG", GREEN),
            ("arrY", GOLD),
            ("arrI", INK),
            ("arrM", MUTED),
            ("arrR", RED),
        ]:
            self.defs.append(
                f'<marker id="{name}" viewBox="0 0 10 10" refX="8" refY="5" '
                f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                f'<path d="M1,1 L9,5 L1,9 z" fill="{color}"/></marker>'
            )

    def rect(self, x, y, w, h, fill=CARD, stroke=None, sw=1.5, rx=12, opacity=None):
        op = f' opacity="{opacity}"' if opacity is not None else ""
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        self.els.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}{op}/>')

    def line(self, x1, y1, x2, y2, stroke=INK, sw=2, dash=None, marker_end=None, marker_start=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        me = f' marker-end="url(#{marker_end})"' if marker_end else ""
        ms = f' marker-start="url(#{marker_start})"' if marker_start else ""
        self.els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"{ds}{me}{ms}/>')

    def polyline(self, pts, stroke=PURPLE, sw=3.2, dash=None, fill="none", opacity=None):
        pstr = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        op = f' opacity="{opacity}"' if opacity is not None else ""
        self.els.append(f'<polyline points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"{ds}{op}/>')

    def polygon(self, pts, fill=SOFT_P, stroke="none", sw=0, opacity=0.65):
        pstr = " ".join(f"{x:.2f},{y:.2f}" for x, y in pts)
        self.els.append(f'<polygon points="{pstr}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>')

    def path(self, d, stroke=PURPLE, sw=2.5, fill="none", dash=None, marker_end=None):
        ds = f' stroke-dasharray="{dash}"' if dash else ""
        me = f' marker-end="url(#{marker_end})"' if marker_end else ""
        self.els.append(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"{ds}{me}/>')

    def circle(self, cx, cy, r=5.5, fill=PURPLE, stroke="white", sw=2):
        self.els.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, txt, size=14, fill=INK, weight="bold", anchor="middle", rtl=True, ltr=False):
        if rtl and not ltr and re.search(r"[\u0600-\u06FF]", str(txt)) and re.search(r"[<>≤≥]", str(txt)):
            raise ValueError(f"BiDi-unsafe comparison symbol in RTL SVG text: {txt!r}")
        d = ' direction="ltr"' if ltr else (' direction="rtl"' if rtl else "")
        w = f' font-weight="{weight}"' if weight else ""
        self.els.append(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{d}>{html.escape(str(txt))}</text>')

    def pill_text(self, x, y, txt, size=12, fill=INK, weight="bold", rtl=True, ltr=False, pad_x=8, pad_y=4):
        est_w = max(38, len(str(txt)) * (size * 0.60) + pad_x * 2)
        est_h = size + pad_y * 2
        self.rect(x - est_w / 2, y - size + 1 - pad_y / 2, est_w, est_h, fill=BG, stroke=GRID, sw=1, rx=6, opacity=0.92)
        self.text(x, y, txt, size=size, fill=fill, weight=weight, anchor="middle", rtl=rtl, ltr=ltr)

    def header(self, title_txt, subtitle_txt=None):
        n_t = len(str(title_txt))
        t_size = 18.5 if n_t <= 34 else (16.0 if n_t <= 45 else (14.2 if n_t <= 56 else 12.6))
        self.text(self.w / 2, 34, title_txt, size=t_size, fill=INK, weight="bold", rtl=True)
        if subtitle_txt:
            n_s = len(str(subtitle_txt))
            s_size = 12.0 if n_s <= 58 else (10.6 if n_s <= 76 else 9.5)
            self.text(self.w / 2, 56, subtitle_txt, size=s_size, fill=MUTED, weight="normal", rtl=True)

    def box_label(self, x, y, w, h, title_txt, sub_txt=None, fill=SOFT_P, stroke=PURPLE, title_fill=INK, sub_fill=MUTED, rx=12, tsize=13.5, ssize=11.5):
        self.rect(x, y, w, h, fill=fill, stroke=stroke, sw=1.8, rx=rx)
        if sub_txt:
            sub_lines = [s for s in str(sub_txt).split("\n") if s]
            self.text(x + w / 2, y + h * (0.28 if len(sub_lines) > 1 else 0.43), title_txt, size=tsize, fill=title_fill, weight="bold", rtl=True)
            start_y = y + h * (0.50 if len(sub_lines) > 1 else 0.76)
            step = (h * 0.46) / max(1, len(sub_lines))
            for k, sl in enumerate(sub_lines):
                is_ltr = not bool(re.search(r"[\u0600-\u06FF]", sl))
                self.text(x + w / 2, start_y + k * step, sl, size=ssize, fill=sub_fill, weight="normal", rtl=not is_ltr, ltr=is_ltr)
        else:
            self.text(x + w / 2, y + h * 0.58, title_txt, size=tsize, fill=title_fill, weight="bold", rtl=True)

    def table(self, x, y, w, row_h, rows, col_widths, header=None, fills=None, strokes=None, font_size=10.5):
        assert abs(sum(col_widths) - w) < 1e-6, f"col_widths sum {sum(col_widths)} != {w}"
        cols = []
        cursor = x + w
        for cw in col_widths:
            cursor -= cw
            cols.append((cursor + cw / 2, cw, cursor))
        all_rows = ([header] if header else []) + list(rows)
        for r_idx, row in enumerate(all_rows):
            ry = y + r_idx * (row_h + 6)
            is_hdr = header is not None and r_idx == 0
            bg = SOFT_P if is_hdr else (fills[r_idx - (1 if header else 0)] if fills else CARD)
            st = PURPLE if is_hdr else (strokes[r_idx - (1 if header else 0)] if strokes else GRID)
            self.rect(x, ry, w, row_h, fill=bg, stroke=st, sw=1.5 if is_hdr else 1.2, rx=8)
            for c_idx in range(len(col_widths) - 1):
                _, _, x_left = cols[c_idx]
                self.line(x_left, ry + 6, x_left, ry + row_h - 6, stroke=GRID, sw=1.0)
            for c_idx, cell in enumerate(row):
                cx, _, _ = cols[c_idx]
                txt = str(cell)
                is_ltr = not bool(re.search(r"[\u0600-\u06FF]", txt))
                col_fill = PURPLE if is_hdr else (INK if c_idx == 0 or is_ltr else MUTED)
                wt = "bold" if (is_hdr or c_idx == 0 or is_ltr) else "normal"
                sz = font_size if len(txt) <= 28 else max(8.5, font_size - 1.0)
                self.text(cx, ry + row_h * 0.62, txt, size=sz, fill=col_fill, weight=wt, anchor="middle", rtl=not is_ltr, ltr=is_ltr)

    def render(self):
        self.add_arrow_markers()
        defs = f"<defs>{''.join(self.defs)}</defs>" if self.defs else ""
        bg = f'<rect width="{self.w}" height="{self.h}" rx="18" fill="{BG}"/>'
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
            f'viewBox="0 0 {self.w} {self.h}" font-family="DejaVu Sans,Tahoma,sans-serif">'
            f'<title>{html.escape(self.title)}</title>'
            f'<desc>{html.escape(self.desc)}</desc>'
            f'{defs}{bg}{"".join(self.els)}</svg>'
        )
        ET.fromstring(svg)
        return svg


class Plot:
    """Coordinate-mapped quantitative plot helper inside a Canvas."""

    def __init__(self, canvas: Canvas, xmin, xmax, ymin, ymax, left=76, right=560, top=82, bottom=346):
        self.c = canvas
        self.xmin, self.xmax = xmin, xmax
        self.ymin, self.ymax = ymin, ymax
        self.left, self.right = left, right
        self.top, self.bottom = top, bottom

    def px(self, x):
        return self.left + (x - self.xmin) / (self.xmax - self.xmin) * (self.right - self.left)

    def py(self, y):
        return self.bottom - (y - self.ymin) / (self.ymax - self.ymin) * (self.bottom - self.top)

    def draw_axes(self, xticks, yticks, xlabel, ylabel, xfmt=fa, yfmt=fa, zero_line=False):
        for xv in xticks:
            x = self.px(xv)
            self.c.line(x, self.top, x, self.bottom, stroke=GRID, sw=1.2)
            self.c.text(x, self.bottom + 20, xfmt(xv), size=12, fill=MUTED, weight="normal", ltr=True)
        for yv in yticks:
            y = self.py(yv)
            self.c.line(self.left, y, self.right, y, stroke=GRID, sw=1.2)
            self.c.text(self.left - 8, y + 4, yfmt(yv), size=12, fill=MUTED, weight="normal", anchor="end", ltr=True)
        if zero_line and self.ymin < 0 < self.ymax:
            y0 = self.py(0)
            self.c.line(self.left, y0, self.right, y0, stroke=MUTED, sw=1.8, dash="5 4")
        if zero_line and self.xmin < 0 < self.xmax:
            x0 = self.px(0)
            self.c.line(x0, self.top, x0, self.bottom, stroke=MUTED, sw=1.8, dash="5 4")
        self.c.line(self.left, self.top, self.left, self.bottom, stroke=INK, sw=2.2)
        self.c.line(self.left, self.bottom, self.right, self.bottom, stroke=INK, sw=2.2)
        self.c.text((self.left + self.right) / 2, self.bottom + 46, xlabel, size=13.5, fill=INK, weight="bold", rtl=True)
        self.c.text(max(14, self.left - 18), self.top - 10, ylabel, size=11.5, fill=INK, weight="bold", anchor="end", rtl=True)

    def curve(self, fn, x0, x1, steps=120, stroke=PURPLE, sw=3.2, dash=None):
        pts = []
        for k in range(steps + 1):
            x = x0 + (x1 - x0) * k / steps
            y = fn(x)
            if y is not None and math.isfinite(y):
                pts.append((self.px(x), self.py(y)))
        self.c.polyline(pts, stroke=stroke, sw=sw, dash=dash)

    def dot(self, x, y, label=None, dx=0, dy=-12, color=PURPLE, r=5.5, ltr=False, pill=True):
        px, py = self.px(x), self.py(y)
        self.c.circle(px, py, r=r, fill=color, stroke="white", sw=2)
        if label:
            if pill:
                self.c.pill_text(px + dx, py + dy, label, size=11.5, fill=color, weight="bold", rtl=not ltr, ltr=ltr)
            else:
                self.c.text(px + dx, py + dy, label, size=12, fill=color, weight="bold", rtl=not ltr, ltr=ltr)

    def vdash(self, x, y, color=MUTED):
        self.c.line(self.px(x), self.py(y), self.px(x), self.bottom, stroke=color, sw=1.4, dash="4 4")

    def hdash(self, x, y, color=MUTED):
        self.c.line(self.left, self.py(y), self.px(x), self.py(y), stroke=color, sw=1.4, dash="4 4")


def save_svg(name, svg_text):
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    path = FIG_DIR / name
    path.write_text(svg_text, encoding="utf-8")
    return path


FIGURE_BUILDERS = []


def main():
    # Dynamically register builders from any completed scripts/lessons_src/fig_*.py modules
    for mod_name in [
        "lessons_src.fig_finance",
        "lessons_src.fig_risk",
        "lessons_src.fig_accounting",
        "lessons_src.fig_economics",
        "lessons_src.fig_math",
        "lessons_src.fig_management",
        "lessons_src.fig_islam",
        "lessons_src.fig_language",
    ]:
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            continue
        mod.generate_all(save_svg, Canvas, Plot, fa, {
            "BG": BG, "CARD": CARD, "SOFT_P": SOFT_P, "SOFT_G": SOFT_G, "SOFT_Y": SOFT_Y,
            "GRID": GRID, "INK": INK, "MUTED": MUTED, "PURPLE": PURPLE, "GREEN": GREEN,
            "GOLD": GOLD, "RED": RED,
        })
    print("Generated all registered SVG figures in", FIG_DIR)


if __name__ == "__main__":
    main()
