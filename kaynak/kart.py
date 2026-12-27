"""Proje kartı: python kart.py ekran.png simge.svg çıktı.svg [multitool|olayani]"""
import sys, io, base64, re
from ortak import yol
from PIL import Image
PROJE = {
    "multitool": dict(ad="MultiTool", ozet="indirme yöneticisi ve çevrimdışı transkripsiyon",
        baslik=("İndirme yöneticisi ve", "çevrimdışı transkripsiyon."),
        metin=("16 bağlantıya kadar bölerek indirir, kaldığı yerden", "sürdürür. Ders kayıtlarını internete göndermeden", "yazıya döker."),
        etiket=("Python", "FastAPI", "JavaScript", "Whisper")),
    "olayani": dict(ad="Olay Anı", ozet="Kick chat'inin patladığı anı yakalayıp Short'a dönüştürür",
        baslik=("Chat'in patladığı anı", "yakalar, Short'a dönüştürür."),
        metin=("Kick yayınlarında chat hızını ölçer, anın kesitini alır,", "bilgisayardaki yapay zekâyla puanlar, düzenler ve", "YouTube'a gizli yükler."),
        etiket=("Python", "Qt", "FFmpeg", "Whisper")),
}
ekran, simge, cikti = sys.argv[1:4]
P = PROJE[sys.argv[4] if len(sys.argv) > 4 else "multitool"]
W, H = 1200, 430
im = Image.open(ekran).convert("RGB"); im = im.resize((1180, round(1180*im.height/im.width)), Image.LANCZOS)
b = io.BytesIO(); im.save(b, "JPEG", quality=88); b64 = base64.b64encode(b.getvalue()).decode()
ic = re.sub(r"<title>.*?</title>|<!--.*?-->", "", re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", open(simge).read(), flags=re.S), flags=re.S)
olcek = f"{.28*256/float(re.search(r'viewBox="0 0 ([0-9.]+)', open(simge).read())[1]):g}".lstrip("0")
def y(m, boy, x, yy, renk, w=400, f="NotoSans"): return f'<path fill="{renk}" d="{yol(m, f, boy, x, yy, w)[0]}"/>'
p = [f'<g transform="translate(48 48) scale({olcek})">{ic}</g>', y(P["ad"], 44, 138, 100, "#fff", 700),
     *(y(m, 28, 48, 178 + 38*i, "#e6edf3") for i, m in enumerate(P["baslik"])),
     *(y(m, 20, 48, 266 + 28*i, "#9198a1") for i, m in enumerate(P["metin"]))]
x = 48
for ad, r in zip(P["etiket"], ("#79c0ff", "#7ee787", "#f2cc60", "#d2a8ff")):
    d, g, _ = yol(ad, "JetBrainsMono", 17, x+14, 379, 600)
    p.append(f'<rect x="{x}" y="356" width="{g+28:.0f}" height="34" rx="8" fill="{r}" fill-opacity=".1"/><path fill="{r}" d="{d}"/>'); x += g+38
ew = 740; eh = ew*im.height/im.width
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{P["ad"]}: {P["ozet"]}">
<title>{P["ad"]}: {P["ozet"]}</title>
<defs><clipPath id="d"><rect width="{W}" height="{H}" rx="16"/></clipPath><clipPath id="r"><rect x="600" y="56" width="{ew}" height="{eh:.0f}" rx="12"/></clipPath></defs>
<g clip-path="url(#d)"><rect width="{W}" height="{H}" fill="#07090d"/>
<image x="600" y="56" width="{ew}" height="{eh:.0f}" clip-path="url(#r)" xlink:href="data:image/jpeg;base64,{b64}"/>
<rect x="600" y="56" width="{ew}" height="{eh:.0f}" rx="12" fill="none" stroke="#3d444d" stroke-width="1.5"/>{"".join(p)}</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="15.5" fill="none" stroke="#30363d" stroke-width="1.5"/></svg>'''
open(cikti, "w").write(svg); print(len(svg)//1024, "KB")
