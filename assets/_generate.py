"""Generate custom SVG assets for the GitHub profile README (dark + light)."""
import os, math, random
from xml.sax.saxutils import escape as esc

OUT = os.path.dirname(os.path.abspath(__file__))  # run: python assets/_generate.py
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', 'Helvetica Neue', Ubuntu, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES = {
    "dark": dict(bg="#0d1117", card="#161b22", card2="#0f1722", border="#30363d",
                 text="#e6edf3", muted="#8b949e", accent="#58a6ff", accent2="#a371f7",
                 grid="#1f2937", chipbg="#1f2a3a", chiptext="#9ecbff"),
    "light": dict(bg="#ffffff", card="#f6f8fa", card2="#eef3fb", border="#d0d7de",
                  text="#1f2328", muted="#59636e", accent="#0969da", accent2="#8250df",
                  grid="#e5e9ef", chipbg="#ddf4ff", chiptext="#0550ae"),
}
STATUS = {"green": ("#3fb950", "#1a7f37"), "orange": ("#f0883e", "#bc4c00"),
          "blue": ("#58a6ff", "#0969da"), "gray": ("#8b949e", "#59636e")}


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


# ---------------------------------------------------------------- header
def header(theme):
    t = THEMES[theme]
    W, H = 1200, 320
    rnd = random.Random(7)
    # neural-net nodes on the right side
    layers = [3, 5, 5, 3]
    xs = [850, 935, 1020, 1105]
    nodes = []
    for li, n in enumerate(layers):
        gap = 200 / (n - 1)
        nodes.append([(xs[li], 60 + i * gap) for i in range(n)])
    edges, pulses = [], []
    pid = 0
    for li in range(len(layers) - 1):
        for a in nodes[li]:
            for b in nodes[li + 1]:
                edges.append(f'<line x1="{a[0]}" y1="{a[1]:.1f}" x2="{b[0]}" y2="{b[1]:.1f}" class="edge"/>')
                if rnd.random() < 0.22:
                    dur = rnd.uniform(2.2, 4.0)
                    begin = rnd.uniform(0, 4)
                    pulses.append(
                        f'<circle r="2.6" class="pulse"><animateMotion dur="{dur:.2f}s" begin="{begin:.2f}s" '
                        f'repeatCount="indefinite" path="M{a[0]},{a[1]:.1f} L{b[0]},{b[1]:.1f}"/>'
                        f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"/></circle>')
                    pid += 1
    node_svg = []
    for li, layer in enumerate(nodes):
        for (x, y) in layer:
            d = rnd.uniform(0, 3)
            node_svg.append(
                f'<circle cx="{x}" cy="{y:.1f}" r="7" class="node"><animate attributeName="r" values="6;8;6" dur="3s" begin="{d:.2f}s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x}" cy="{y:.1f}" r="2.5" class="core"/>')
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1" class="dot"/>'
                   for x in range(20, W, 28) for y in range(20, H, 28))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Ananya Shukla - AI/ML research">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{t['bg']}"/><stop offset="1" stop-color="{t['card2']}"/>
  </linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.82" cy="0.5" r="0.45">
    <stop offset="0" stop-color="{t['accent']}" stop-opacity="0.18"/><stop offset="1" stop-color="{t['accent']}" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="r"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
  .dot{{fill:{t['grid']}}}
  .edge{{stroke:{t['accent']};stroke-opacity:.16;stroke-width:1}}
  .node{{fill:{t['card']};stroke:{t['accent']};stroke-width:1.6}}
  .core{{fill:{t['accent2']}}}
  .pulse{{fill:{t['accent']}}}
  .name{{font:700 64px {SANS};fill:url(#name)}}
  .tag{{font:600 24px {SANS};fill:{t['text']}}}
  .sub{{font:400 17px {MONO};fill:{t['muted']}}}
  .fade{{opacity:0;animation:in .9s ease-out forwards}}
  .d1{{animation-delay:.15s}} .d2{{animation-delay:.35s}} .d3{{animation-delay:.55s}}
  @keyframes in{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
  .cursor{{animation:blink 1.1s steps(1) infinite;fill:{t['accent']}}}
  @keyframes blink{{50%{{opacity:0}}}}
</style>
<g clip-path="url(#r)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  {dots}
  <rect width="{W}" height="{H}" fill="url(#glow)"/>
  {''.join(edges)}
  {''.join(pulses)}
  {''.join(node_svg)}
  <rect x="64" y="70" width="6" height="168" rx="3" fill="url(#name)" class="fade"/>
  <text x="96" y="132" class="name fade d1">Ananya Shukla</text>
  <text x="98" y="178" class="tag fade d2">AI / ML Research  ·  Computer Vision  ·  Document Forensics</text>
  <text x="98" y="222" class="sub fade d3">&gt; B.Tech CSE @ Manipal University Jaipur · 2024–2028 <tspan class="cursor">▌</tspan></text>
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="18" fill="none" stroke="{t['border']}"/>
</g>
</svg>'''


# ---------------------------------------------------------------- focus tiles
ICONS = {
    # simple line icons drawn in a 48x48 box
    "vision": '<circle cx="24" cy="24" r="17"/><circle cx="24" cy="24" r="7"/><path d="M24 7v6M24 35v6M7 24h6M35 24h6"/>',
    "forensics": '<path d="M12 6h16l8 8v22H12z"/><path d="M28 6v8h8"/><path d="M17 20h12M17 26h8"/><circle cx="33" cy="35" r="6"/><path d="M37.5 39.5L43 45"/>',
    "eval": '<path d="M8 40h34"/><rect x="11" y="26" width="6" height="14"/><rect x="21" y="18" width="6" height="22"/><rect x="31" y="10" width="6" height="30"/><path d="M9 20l9-8 8 5 13-11"/>',
    "data": '<ellipse cx="24" cy="11" rx="14" ry="5"/><path d="M10 11v26c0 2.8 6.3 5 14 5s14-2.2 14-5V11"/><path d="M10 20c0 2.8 6.3 5 14 5s14-2.2 14-5M10 29c0 2.8 6.3 5 14 5s14-2.2 14-5"/>',
}
FOCUS = [
    ("vision", "Computer Vision", ["Detection & restoration on", "degraded, real-world images"]),
    ("forensics", "Document Forensics", ["Spotting forged ID documents", "with vision + structural rules"]),
    ("eval", "Honest ML Evaluation", ["Frozen protocols, baselines,", "controls and ablations"]),
    ("data", "Applied ML & Data", ["From raw data to models", "and interactive dashboards"]),
]


def focus_tile(theme, key, title, lines):
    t = THEMES[theme]
    W, H = 290, 158
    body = "".join(f'<text x="22" y="{114 + i * 21}" class="b">{esc(l)}</text>' for i, l in enumerate(lines))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(title)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
<style>
 .t{{font:700 20px {SANS};fill:{t['text']}}} .b{{font:400 15.5px {SANS};fill:{t['muted']}}}
 .ic{{fill:none;stroke:url(#g);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}}
 .card{{animation:in .8s ease-out both}} @keyframes in{{from{{opacity:0}}to{{opacity:1}}}}
</style>
<clipPath id="c"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14"/></clipPath>
<g class="card">
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t['card']}" stroke="{t['border']}"/>
<rect x="1" y="1" width="{W-2}" height="4" fill="url(#g)" clip-path="url(#c)"/>
<g transform="translate(18,16) scale(0.85)" class="ic">{ICONS[key]}</g>
<text x="22" y="84" class="t">{esc(title)}</text>
{body}
</g>
</svg>'''


# ---------------------------------------------------------------- project cards
PROJECTS = [
    dict(file="proj-forgery", status=("JOURNAL SUBMISSION", "green"),
         title="Structure-Aware ID Forgery Detection",
         sub="Aadhaar & PAN · with S. Phulwaria, D. K. Saini",
         lines=["Fuses checksum & format rules with a", "ResNet-50 visual detector, tested on real OCR."],
         metric=("13.4% → 36.1%", "forged-document recall at 5% FPR"),
         chips=["PyTorch", "ResNet-50", "OCR", "10.8k images"]),
    dict(file="proj-face", status=("IN PROGRESS · CVBL IIIT-A", "orange"),
         title="Face Restoration for CCTV Detection",
         sub="Winter research internship · IIIT Allahabad",
         lines=["Does GFPGAN / CodeFormer help detectors on", "degraded CCTV frames, or invent fake faces?"],
         metric=("4 × 2 × 3", "pipelines × detectors × datasets"),
         chips=["RetinaFace", "SCRFD", "Real-ESRGAN", "WIDER FACE"]),
    dict(file="proj-congestion", status=("LAB PAPER", "blue"),
         title="Network Congestion Prediction",
         sub="QoS routing · with Dr. Praneet Saurabh",
         lines=["Random Forest forecasts congested links;", "predictions drive capacity-aware rerouting."],
         metric=("59k", "real Abilene + GÉANT traffic matrices"),
         chips=["scikit-learn", "NetworkX", "pandas", "Wilcoxon"]),
    dict(file="proj-gametheory", status=("COURSE PROJECT", "gray"),
         title="Game Theory of Online Ads",
         sub="Team of 5 · interactive Streamlit dashboard",
         lines=["Five models of ad-budget wars & auctions,", "solved exactly and checked by simulation."],
         metric=("5 models", "GSP · VCG · Tullock · RTB · repeated"),
         chips=["Python", "Streamlit", "NumPy", "20 tests"]),
]


def chip_row(t, chips, x, y):
    out, cx = [], x
    for c in chips:
        w = 14 + len(c) * 7.4
        out.append(f'<rect x="{cx}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{t["chipbg"]}"/>'
                   f'<text x="{cx + w / 2:.0f}" y="{y + 16.5}" class="chip" text-anchor="middle">{esc(c)}</text>')
        cx += w + 8
    return "".join(out)


def project_card(theme, p):
    t = THEMES[theme]
    W, H = 440, 260
    s_text, s_col = p["status"]
    sc = STATUS[s_col][0 if theme == "dark" else 1]
    sw = 32 + len(s_text) * 7.6
    body = "".join(f'<text x="24" y="{116 + i * 21}" class="b">{esc(l)}</text>' for i, l in enumerate(p["lines"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{esc(p['title'])}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['accent']}"/><stop offset="1" stop-color="{t['accent2']}"/></linearGradient></defs>
<style>
 .t{{font:700 19px {SANS};fill:{t['text']}}} .s{{font:400 13px {SANS};fill:{t['muted']}}}
 .b{{font:400 14.5px {SANS};fill:{t['text']};opacity:.88}}
 .m{{font:700 22px {SANS};fill:url(#g)}} .ml{{font:400 12.5px {SANS};fill:{t['muted']}}}
 .chip{{font:600 12px {MONO};fill:{t['chiptext']}}} .st{{font:700 11px {SANS};fill:{sc};letter-spacing:.6px}}
 .card{{animation:in .8s ease-out both}} @keyframes in{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
 .live{{animation:pulse 1.8s ease-in-out infinite}} @keyframes pulse{{50%{{opacity:.25}}}}
</style>
<clipPath id="c"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14"/></clipPath>
<g class="card">
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="14" fill="{t['card']}" stroke="{t['border']}"/>
<rect x="1" y="1" width="5" height="{H-2}" fill="url(#g)" clip-path="url(#c)"/>
<rect x="24" y="20" width="{sw:.0f}" height="22" rx="11" fill="{sc}" fill-opacity=".14" stroke="{sc}" stroke-opacity=".5"/>
<circle cx="37" cy="31" r="3.5" fill="{sc}" class="live"/>
<text x="47" y="35" class="st">{esc(s_text)}</text>
<text x="24" y="68" class="t">{esc(p['title'])}</text>
<text x="24" y="87" class="s">{esc(p['sub'])}</text>
{body}
<text x="24" y="180" class="m">{esc(p['metric'][0])}</text>
<text x="24" y="199" class="ml">{esc(p['metric'][1])}</text>
{chip_row(t, p['chips'], 24, 216)}
<text x="{W - 22}" y="36" class="s" text-anchor="end">view repo ↗</text>
</g>
</svg>'''


for th in THEMES:
    write(f"header-{th}.svg", header(th))
    for key, title, lines in FOCUS:
        write(f"focus-{key}-{th}.svg", focus_tile(th, key, title, lines))
    for p in PROJECTS:
        write(f"{p['file']}-{th}.svg", project_card(th, p))
print(sorted(os.listdir(OUT)))
