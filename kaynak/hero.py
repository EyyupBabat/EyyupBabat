"""Profil açılış animasyonu: python hero.py <çıktı.svg>
İsim yalnız kod karakterlerinden oluşur (çizgi, dolgu, kırpma yok); arkası selamlarla tamamen dolar ve hiç boşalmadan döner."""
import random, sys, io
from ortak import yol
from diller import DILLER
from PIL import Image
import cairosvg
W, H = 1200, 500
R = random.Random(7)
KOD = "&/(%+{}[]<>=;:#$@!?*01xfA7E9_|~^)"
SIK = "&%#$@A7E9018{}[]"              # dolu görünen karakterler: harf gövdesi
RENK = ["#ff7b72", "#ffa657", "#f2cc60", "#7ee787", "#56d4dd", "#79c0ff", "#d2a8ff", "#ff9bce"]
KOD = "".join(dict.fromkeys(KOD + SIK))
css, govde, defs = [], [], []

# --- isim maskesi
KALIN = int(sys.argv[2]) if len(sys.argv) > 2 else 500
BOY = 150
satirlar = [yol("Eyyüp Babat", boy=BOY, x=W/2, y=H/2+38, wght=KALIN, orta=True, aralik=5)]
ad = "".join(q[0] for q in satirlar)
bx0, by0, bx1, by1 = (f(q[2][z] for q in satirlar) for z, f in enumerate((min, min, max, max)))
def raster(d, k=1):
    return Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*k}" height="{H*k}"><path d="{d}"/></svg>'.encode()))).split()[3]
maske = raster(ad, 4)
CW, CH, KB = 4.6, 6.2, 8.2            # hücre ve karakter boyu
for i, c in enumerate(KOD): defs.append(f'<path id="k{i}" d="{yol(c, "JetBrainsMono", KB, 0, 5.9, 800)[0]}"/>')
hucre = []
y = by0
while y < by1:
    x = bx0
    while x < bx1:
        k = maske.crop((int(x*4), int(y*4), int((x+CW)*4), int((y+CH)*4)))
        o = sum(k.get_flattened_data()) / 255 / (k.width*k.height)
        if o > .42: hucre.append((x, y, o))
        x += CW
    y += CH

# --- arka plan: yuvalar tuvali örtene kadar yerleşir, her yuvada 3 dil sırayla döner
bic = []                                # (kimlik, x0, y0, en, boy)
for i, (_, m, f) in enumerate(DILLER):
    d, _, (x0, y0, x1, y1) = yol(m, f, 30)
    defs.append(f'<path id="w{i}" d="{d}"/>'); bic.append((i, x0, y0, x1-x0, y1-y0))
G = 4; gw, gh = W//G, H//G
dolu = [[0]*gw for _ in range(gh)]
yuva, sira = [], bic[:]; R.shuffle(sira); n = 0
def alan(x, y, w, h):
    return range(max(0, int(y/G)), min(gh, int((y+h)/G)+1)), range(max(0, int(x/G)), min(gw, int((x+w)/G)+1))
while True:
    bos = [(a, b) for a in range(gh) for b in range(gw) if not dolu[a][b]]
    if len(bos) < gw*gh*.035 or n > 620: break
    i, x0, y0, w, h = sira[n % len(sira)]; n += 1
    s = R.choice([1.1, .95, .85, .75]) if n < 130 else R.choice([.8, .7, .6, .52])
    w, h = w*s, h*s; en = None
    for _ in range(45):
        a, b = R.choice(bos)
        x, yy = b*G - R.random()*w, a*G - R.random()*h
        x = min(max(x, -w*.25), W-w*.75); yy = min(max(yy, 3), H-h-3)
        ys, xs = alan(x, yy, w, h)
        ust = sum(dolu[q][p] for q in ys for p in xs); top = len(ys)*len(xs)
        puan = (top - 2.6*ust)/top
        if en is None or puan > en[0]: en = (puan, x, yy, ys, xs)
    puan, x, yy, ys, xs = en
    if puan < -1.1: continue
    for q in ys:
        for p in xs: dolu[q][p] += 1
    yuva.append((x, yy, w, h, s, i))
T, N = 24, 40
fade = .45/T*100
for j in (0, 1, 2):
    a, b = j*100/3, (j+1)*100/3
    if j == 0: k = f"0%{{opacity:0}}{fade:.2f}%,{b:.2f}%{{opacity:1}}{b+fade:.2f}%,to{{opacity:0}}"
    elif j == 1: k = f"0%,{a:.2f}%{{opacity:0}}{a+fade:.2f}%,{b:.2f}%{{opacity:1}}{b+fade:.2f}%,to{{opacity:0}}"
    else: k = f"0%{{opacity:1}}{fade:.2f}%,{a:.2f}%{{opacity:0}}{a+fade:.2f}%,to{{opacity:1}}"
    css.append(f"@keyframes d{j}{{{k}}}.d{j}{{opacity:0;animation:d{j} {T}s linear infinite}}")
# ilk turda 3. kelime 0. saniyede görünmesin
css.append(f"@keyframes ilk{{0%{{visibility:hidden}}to{{visibility:visible}}}}.d2 g{{animation:ilk 1s step-end backwards}}")
kul = [0]*len(DILLER)
KENDI = [i for i, z in enumerate(DILLER) if z[0] in ("Türkçe", "Kürtçe", "Soranî Kürtçesi")]*2   # büyük yuvalarda da görünsün
kat = [[[] for _ in range(3)] for _ in range(N)]
for q, (x, yy, w, h, s, i) in enumerate(yuva):
    g = R.randrange(N); renk = R.randrange(8); secilen = [i]; kul[i] += 1; kendi = KENDI.pop() if s > 1 and KENDI and .1*W < x < .75*W and (yy < 40 or yy > H-120 or q % 2) else None
    if kendi is not None: secilen[0] = kendi
    for _ in (1, 2):                    # yuvanın en/boyuna uyan, az kullanılmış diller
        aday = [b for b in bic if b[0] not in secilen and DILLER[b[0]][1] not in [DILLER[z][1] for z in secilen]]
        b = min(aday, key=lambda b: abs((b[3]/b[4])/(w/h)-1) + .55*kul[b[0]] + R.random()*.2)
        secilen.append(b[0]); kul[b[0]] += 1
    for j, z in enumerate(secilen):
        _, x0, y0, bw, bh = bic[z]; o = min(w/bw, h/bh)*1.04
        op = .66 if s > .9 else .54 if s > .7 else .42
        kat[g][j].append(f'<use href="#w{z}" transform="translate({x+w/2-(x0+bw/2)*o:.0f} {yy+h/2-(y0+bh/2)*o:.0f}) scale({o:.2f})" fill="{RENK[(renk+j*3)%8]}" opacity="{op}"/>')
for g in range(N):
    dl = .5 + 7.2*(g/N)**.8
    for j in range(3):
        if kat[g][j]: govde.append(f'<g class="d{j}" style="animation-delay:{dl:.2f}s"><g{f' style="animation-delay:{dl:.2f}s"' if j==2 else ""}>{"".join(kat[g][j])}</g></g>')

# --- ismin arkasında yumuşak koyuluk (kenarı görünmez)
hale = "".join(f'<path d="{ad}" stroke-width="{w}" opacity="{o}"/>' for w, o in ((104, .1), (90, .11), (77, .13), (64, .16), (52, .2), (41, .25), (30, .32), (20, .42), (11, .55)))
govde.append(f'<g fill="#05070b" stroke="#05070b" stroke-linejoin="round">{hale}<path d="{ad}" opacity=".85"/></g>')

# --- isim: her hücre 3 karakter arasında döner, soldan sağa yazılarak gelir
M = 18
for v in range(3):
    css.append(f"@keyframes v{v}{{0%{{opacity:{int(v==0)}}}33.33%{{opacity:{int(v==1)}}}66.66%{{opacity:{int(v==2)}}}}}.v{v}{{{'' if v==0 else 'opacity:0;'}animation:v{v} 5.4s step-end infinite}}")
css.append("@keyframes gel{0%{opacity:0}30%{opacity:.8}45%{opacity:0}60%{opacity:1}78%{opacity:.25}to{opacity:1}}.gel{animation:gel .8s step-end backwards}")
ic = [[[] for _ in range(3)] for _ in range(M)]
for x, y, o in hucre:
    g = max(0, min(M-1, int((x-bx0)/(bx1-bx0)*M*.75 + R.random()*M*.25)))
    ton = "abc"[0 if o > .8 else R.choices([0, 1, 2], [6, 3, 1])[0]] if R.random() > .1 else "c"
    for v in range(3):
        c = KOD.index(R.choice(SIK if o > .75 or R.random() < .5 else KOD))
        ic[g][v].append((ton, f'<use href="#k{c}" x="{x:.1f}" y="{y:.1f}"/>'))
TON = {"a": "#ffffff", "b": "#ffffff", "c": "#cfe3ff"}
for g in range(M):
    t = "".join(f'<g class="v{v}" style="animation-delay:{-g*1.73%5.4:.2f}s">' + "".join(
        f'<g fill="{r}">{"".join(u for q, u in ic[g][v] if q == k)}</g>' for k, r in TON.items()) + "</g>" for v in range(3))
    govde.append(f'<g class="gel" style="animation-delay:{.15+g*.09:.2f}s">{t}</g>')

AD = f"Eyyüp Babat, {len(DILLER)} dilde merhaba"
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{AD}">
<title>{AD}</title>
<style>{"".join(css)}@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}.d0{{opacity:1}}}}</style>
<defs>{"".join(defs)}<clipPath id="e"><rect width="{W}" height="{H}" rx="16"/></clipPath></defs>
<g clip-path="url(#e)"><rect width="{W}" height="{H}" fill="#05070b"/>{"".join(govde)}</g>
</svg>'''
open(sys.argv[1], "w").write(svg)
print(len(svg)//1024, "KB", len(hucre), "hücre", len(yuva), "yuva", "kullanılmayan dil:", kul.count(0), "dil", len(DILLER))
