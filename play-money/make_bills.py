"""Generate printable sheets of 100 original play-money bills.

Edit EVENT / DENOM below, then:  python3 make_bills.py && node to_pdf.js
"""
import math, sys

EVENT = "PARTY BUCKS"          # name printed on the bill
DENOM = "100"                  # value shown on the bill
COUNT = 100                    # how many bills
PAPER = ("8.5in", "11in")      # US Letter; use ("210mm","297mm") for A4

def rosette(cx, cy, r, k, petals, turns=60):
    pts = []
    for i in range(turns * 12 + 1):
        t = 2 * math.pi * i / (turns * 12) * 1
        rr = r * (0.78 + 0.22 * math.cos(petals * t))
        a = t * k
        pts.append(f"{cx + rr*math.cos(a):.1f},{cy + rr*math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"

def waves(w, h):
    out = []
    for j in range(9):
        y0 = 18 + j * (h - 36) / 8
        d = "M0," + f"{y0:.1f}" + "".join(
            f" L{x},{y0 + 4*math.sin(x/9 + j):.1f}" for x in range(0, w + 1, 6))
        out.append(f'<path d="{d}"/>')
    return "".join(out)

W, H = 470, 200
ROS = "".join(f'<path d="{rosette(235, 100, 62 - i*9, 1, 12 + i*2, 1)}"/>' for i in range(5))
WAV = waves(W, H)

def bill(serial):
    s = f"PB{serial:05d}"
    return f'''<svg class="bill" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <linearGradient id="og" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFB547"/><stop offset="1" stop-color="#E0661B"/></linearGradient>
  <radialGradient id="cg"><stop offset="0" stop-color="#F7F4E8"/><stop offset="1" stop-color="#DCE6D3"/></radialGradient>
 </defs>
 <rect width="{W}" height="{H}" fill="#EEF1E4"/>
 <g fill="none" stroke="#A9C3A6" stroke-width=".8" opacity=".8">{WAV}</g>
 <rect x="7" y="7" width="{W-14}" height="{H-14}" rx="4" fill="none" stroke="#2E5B3B" stroke-width="7"/>
 <rect x="16" y="16" width="{W-32}" height="{H-32}" rx="3" fill="none" stroke="#2E5B3B" stroke-width="1.2"/>
 <ellipse cx="172" cy="100" rx="64" ry="62" fill="url(#cg)" stroke="#2E5B3B" stroke-width="1.5"/>
 <g fill="none" stroke="#5E8C66" stroke-width=".8" transform="translate(-63 0) scale(1)">{ROS}</g>
 <text x="172" y="116" font-size="48" fill="#2E5B3B" text-anchor="middle" font-family="DejaVu Sans">★</text>
 <text x="172" y="142" font-size="9" font-weight="700" fill="#2E5B3B" text-anchor="middle" letter-spacing="2" font-family="DejaVu Sans">GOOD TIMES</text>
 <g font-family="DejaVu Serif" font-weight="900" fill="#2E5B3B">
  <text x="28" y="50" font-size="30">{DENOM}</text>
  <text x="28" y="{H-26}" font-size="30">{DENOM}</text>
 </g>
 <text x="{W-26}" y="144" font-size="84" font-weight="900" fill="url(#og)" stroke="#4B3C9E" stroke-width="3" paint-order="stroke" text-anchor="end" font-family="DejaVu Sans" letter-spacing="-3">{DENOM}</text>
 <text x="182" y="34" font-size="15" font-weight="900" fill="#2E5B3B" text-anchor="middle" letter-spacing="3" font-family="DejaVu Serif">{EVENT}</text>
 <text x="{W-90}" y="44" font-size="12" fill="#2E5B3B" text-anchor="middle" font-family="DejaVu Sans Mono" font-weight="700">{s}</text>
 <text x="{W-90}" y="62" font-size="9" fill="#2E5B3B" text-anchor="middle" letter-spacing="1" font-family="DejaVu Sans">ONE HUNDRED FUN</text>
 <text x="{W/2}" y="{H-22}" font-size="11" font-weight="700" fill="#B3261E" text-anchor="middle" letter-spacing="1.5" font-family="DejaVu Sans">PLAY MONEY · NOT LEGAL TENDER</text>
</svg>'''

def page_html(cols, rows, margin_in):
    pw = float(PAPER[0][:-2]) if PAPER[0].endswith("in") else float(PAPER[0][:-2]) / 25.4
    ph = float(PAPER[1][:-2]) if PAPER[1].endswith("in") else float(PAPER[1][:-2]) / 25.4
    uw, uh = pw - 2 * margin_in, ph - 2 * margin_in
    bw = min(uw / cols, uh / rows * W / H)       # largest bill that fits the grid
    bh = bw * H / W
    per = cols * rows
    pages = []
    for p in range(0, COUNT, per):
        cells = "".join(bill(i + 1) for i in range(p, min(p + per, COUNT)))
        pages.append(f'<section class="page"><div class="grid">{cells}</div></section>')
    css = f'''@page {{ size:{PAPER[0]} {PAPER[1]}; margin:0 }}
html,body {{ margin:0; background:#fff }}
.page {{ width:{pw}in; height:{ph}in; display:flex; justify-content:center; align-items:center; page-break-after:always; overflow:hidden }}
.grid {{ display:grid; grid-template-columns:repeat({cols},{bw:.4f}in); grid-auto-rows:{bh:.4f}in }}
.bill {{ width:100%; height:100%; display:block; outline:0.5px dashed #999; outline-offset:-0.25px }}'''
    info = f"{cols}x{rows} = {per}/page, bill {bw:.2f} x {bh:.2f} in, {len(pages)} page(s)"
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{"".join(pages)}</body></html>', info

def best_one_page(margin_in=0.25):
    pw, ph = 8.5 - 2*margin_in, 11 - 2*margin_in
    best = None
    for cols in range(1, COUNT + 1):
        rows = math.ceil(COUNT / cols)
        bw = min(pw / cols, ph / rows * W / H)
        if not best or bw > best[0]:
            best = (bw, cols, rows)
    return best[1], best[2]

layouts = {
    "bills_100_one_page": (*best_one_page(), 0.25),   # all 100 on ONE sheet, as big as possible
    "bills_100_large": (2, 7, 0.25),                  # bigger, easier-to-cut bills, 14 per sheet
}
for name, (c, r, m) in layouts.items():
    html, info = page_html(c, r, m)
    open(f"{name}.html", "w").write(html)
    print(name, "->", info)
