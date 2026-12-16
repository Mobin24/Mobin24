"""Generates assets/banner-dark.svg and banner-light.svg (animated, sky blue/teal). Run: python3 scripts/build_banner.py"""
import base64, io, json, pathlib
from PIL import Image

root = pathlib.Path(__file__).resolve().parent.parent
im = Image.open(root / "assets/logo.png").convert("RGB").resize((200, 200), Image.LANCZOS)
buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
LOGO = base64.b64encode(buf.getvalue()).decode()

THEMES = {
    "dark":  dict(bg1="#06101b", bg2="#0b2236", text="#ffffff", sub="#a9d8f0", chip="#ffffff12", chipb="#1a9ad6aa", glow="#1a9ad6"),
    "light": dict(bg1="#f5fbff", bg2="#dcefff", text="#0b2236", sub="#0f6e9e", chip="#1a9ad61a", chipb="#1a9ad6aa", glow="#8fd0f0"),
}
TAGLINES = [
    "Aspiring DevOps &amp; IT Support Engineer",
    "Front-end AI Engineer Intern @ FlyRank AI",
    "Linux · AWS · Docker · Kubernetes · Terraform",
    "CS @ Northern University Bangladesh · 2027",
]
STATS = [("Linux", "Windows · Ubuntu"), ("AWS", "EC2 · S3 · IAM"), ("CI/CD", "Actions · Jenkins"), ("Observe", "Prom · Grafana")]

def build(name, t):
    tag = ""
    n = len(TAGLINES); dur = n * 3
    for i, s in enumerate(TAGLINES):
        a, b = i / n * 100, (i + 1) / n * 100
        tag += f'<text class="tag{' t0' if i==0 else ''}" x="250" y="168" style="animation:cycle {dur}s infinite;animation-delay:{i*3}s">{s}</text>\n'
    chips = ""
    for i, (v, l) in enumerate(STATS):
        x = 250 + i * 175
        chips += f'''<g style="animation:rise .8s {0.4+i*.12}s backwards"><rect x="{x}" y="205" width="160" height="58" rx="14" fill="{t['chip']}" stroke="{t['chipb']}"/>
<text x="{x+80}" y="233" text-anchor="middle" class="num">{v}</text><text x="{x+80}" y="252" text-anchor="middle" class="lab">{l}</text></g>\n'''
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300" role="img" aria-label="Md Abdullah All Mobin: aspiring DevOps and IT Support Engineer">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset="1" stop-color="{t['bg2']}"/></linearGradient>
<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="#1a9ad6"><animate attributeName="stop-color" values="#1a9ad6;#4fd1c5;#1a9ad6" dur="6s" repeatCount="indefinite"/></stop><stop offset="1" stop-color="#4fd1c5"><animate attributeName="stop-color" values="#4fd1c5;#1a9ad6;#4fd1c5" dur="6s" repeatCount="indefinite"/></stop></linearGradient>
<radialGradient id="g1"><stop offset="0" stop-color="{t['glow']}" stop-opacity=".55"/><stop offset="1" stop-color="{t['glow']}" stop-opacity="0"/></radialGradient>
<radialGradient id="g2"><stop offset="0" stop-color="#4fd1c5" stop-opacity=".35"/><stop offset="1" stop-color="#4fd1c5" stop-opacity="0"/></radialGradient>
<clipPath id="r"><rect x="40" y="50" width="180" height="180" rx="36"/></clipPath>
<clipPath id="c"><rect width="1000" height="300" rx="20"/></clipPath>
</defs>
<style>
text{{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif}}
.name{{font-size:46px;font-weight:800;fill:url(#name)}}
.tag{{font-size:22px;font-weight:600;fill:{t["sub"]};opacity:0}}
.num{{font-size:22px;font-weight:800;fill:{t['text']}}}
.lab{{font-size:12px;fill:{t['sub']};letter-spacing:1px;text-transform:uppercase}}
@keyframes cycle{{0%{{opacity:0;transform:translateY(8px)}}4%,22%{{opacity:1;transform:none}}26%,100%{{opacity:0}}}}
@keyframes rise{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
@keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.t0{{opacity:1}}}}
</style>
<g clip-path="url(#c)">
<rect width="1000" height="300" fill="url(#bg)"/>
<circle cx="120" cy="140" r="220" fill="url(#g1)"><animate attributeName="cx" values="120;220;120" dur="9s" repeatCount="indefinite"/></circle>
<circle cx="900" cy="60" r="200" fill="url(#g2)"><animate attributeName="cy" values="60;140;60" dur="11s" repeatCount="indefinite"/></circle>
<g stroke="{t['glow']}" stroke-opacity=".12">{"".join(f'<line x1="{x}" y1="0" x2="{x}" y2="300"/>' for x in range(0,1001,50))}{"".join(f'<line x1="0" y1="{y}" x2="1000" y2="{y}"/>' for y in range(0,301,50))}</g>
<g style="animation:float 4s ease-in-out infinite"><image href="data:image/png;base64,{LOGO}" x="40" y="50" width="180" height="180" clip-path="url(#r)"/>
<rect x="40" y="50" width="180" height="180" rx="36" fill="none" stroke="#1a9ad6" stroke-width="2"/></g>
<text class="name" x="250" y="118" style="animation:rise .8s backwards">Md Abdullah All Mobin</text>
{tag}{chips}
</g></svg>'''
    (root / f"assets/banner-{name}.svg").write_text(svg)

for k, v in THEMES.items(): build(k, v)
print("ok")
