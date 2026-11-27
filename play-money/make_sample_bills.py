"""100 'SAMPLE' bills from the reference photo, laid out for printing.

Kept within US Treasury rules for currency illustrations (31 CFR 411):
one-sided only, and well under 75% of real size (real bill = 6.14 x 2.61 in).
"""
import math

COUNT = 100
MARGIN = 0.25
PW, PH = 8.5, 11            # US Letter
RATIO = 768 / 328           # width/height of assets/front.jpg
MAX_W = 6.14 * 0.70         # stay below 75% of a real bill's width

def bill():
    return ('<div class="bill"><img src="assets/front.jpg">'
            '<span class="stamp">SAMPLE</span>'
            '<span class="note">SAMPLE · NOT LEGAL TENDER</span></div>')

def build(name, cols, rows):
    uw, uh = PW - 2*MARGIN, PH - 2*MARGIN
    bw = min(uw/cols, uh/rows*RATIO, MAX_W)
    bh = bw / RATIO
    per = cols*rows
    pages = "".join(
        f'<section class="page"><div class="grid">{bill()*min(per, COUNT-p)}</div></section>'
        for p in range(0, COUNT, per))
    css = f'''@page {{ size:{PW}in {PH}in; margin:0 }}
html,body {{ margin:0; background:#fff }}
.page {{ width:{PW}in; height:{PH}in; display:flex; justify-content:center; align-items:center; page-break-after:always; overflow:hidden }}
.grid {{ display:grid; grid-template-columns:repeat({cols},{bw:.4f}in); grid-auto-rows:{bh:.4f}in }}
.bill {{ position:relative; overflow:hidden; outline:.5px dashed #888; outline-offset:-.25px }}
.bill img {{ width:100%; height:100%; object-fit:cover; display:block }}
.stamp {{ position:absolute; left:50%; top:50%; transform:translate(-50%,-50%) rotate(-14deg);
  font:900 {bh*0.42:.3f}in/1 "DejaVu Sans",sans-serif; letter-spacing:.06em; color:rgba(220,20,20,.78);
  border:{bh*0.035:.3f}in solid rgba(220,20,20,.78); padding:0 .12em; border-radius:.08em; white-space:nowrap }}
.note {{ position:absolute; left:0; right:0; bottom:{bh*0.02:.3f}in; text-align:center;
  font:700 {bh*0.075:.3f}in/1 "DejaVu Sans",sans-serif; color:#c00; letter-spacing:.08em }}'''
    open(f"{name}.html","w").write(f'<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>{pages}</body></html>')
    print(f"{name}: {cols}x{rows}={per}/page, {bw:.2f} x {bh:.2f} in ({bw/6.14:.0%} of real), {math.ceil(COUNT/per)} page(s)")

def best_one_page():
    uw, uh = PW-2*MARGIN, PH-2*MARGIN
    return max(((min(uw/c, uh/math.ceil(COUNT/c)*RATIO), c, math.ceil(COUNT/c)) for c in range(1, COUNT+1)))[1:]

build("sample_100_one_page", *best_one_page())
build("sample_100_large", 2, 7)
