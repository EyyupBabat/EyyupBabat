"""Profil fotoğrafı: kod karakterlerinden EB, çevresinde halka halka selamlar. python avatar.py çıktı.png"""
import sys, io, random, math
from ortak import yol
from diller import DILLER
from PIL import Image, ImageFilter, ImageDraw
import cairosvg
R = random.Random(11); N = 1000; K = 2
SIK = "&%#$@A7E9018{}[]"
RENK = ["#ff7b72", "#ffa657", "#f2cc60", "#7ee787", "#56d4dd", "#79c0ff", "#d2a8ff", "#ff9bce"]
def ciz(ic):
    return Image.open(io.BytesIO(cairosvg.svg2png(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {N} {N}" width="{N*K}" height="{N*K}">{ic}</svg>'.encode()))).convert("RGBA")
def karis(t):                                   # camgöbeği → mavi → mor → pembe
    d = [(86, 225, 220), (121, 192, 255), (196, 160, 255), (255, 150, 205)]
    t = max(0, min(.9999, t))*3; i = int(t); f = t-i
    return tuple(round(a+(b-a)*f) for a, b in zip(d[i], d[i+1]))
# --- harfler
BOY = 520
_, _, k = yol("EB", boy=BOY, wght=600, aralik=16)
e, _, kk = yol("EB", boy=BOY, x=N/2-(k[0]+k[2])/2, y=N/2-(k[1]+k[3])/2, wght=600, aralik=16)
m = ciz(f'<path d="{e}"/>').split()[3]
CW, CH, KB = 12.2, 16.6, 21.5
harf = []
y = kk[1]
while y < kk[3]:
    x = kk[0]
    while x < kk[2]:
        q = m.crop([int(v*K) for v in (x, y, x+CW, y+CH)])
        if sum(q.get_flattened_data())/255/(q.width*q.height) > .45:
            r, g, b = karis(((x-kk[0])/(kk[2]-kk[0]) + (y-kk[1])/(kk[3]-kk[1])*.5)/1.5)
            a = R.choice([.12, .25, .4, .55])          # beyaza doğru açılır
            r, g, b = (round(c+(255-c)*a) for c in (r, g, b))
            harf.append(f'<path fill="rgb({r},{g},{b})" d="{yol(R.choice(SIK), "JetBrainsMono", KB, x, y+15.6, 800)[0]}"/>')
        x += CW
    y += CH
# --- selam halkaları
halka = []; dil = [z for z in DILLER if yol(z[1], z[2], 32)[1] < 190]; R.shuffle(dil); n = 0
for yc, boy, op in ((459, 32, .9), (417, 29, .75), (377, 26, .58), (340, 23, .42), (306, 20, .28)):
    a = R.random()*360; son = a+360; parca = []
    while True:
        _, metin, f = dil[n % len(dil)]; n += 1
        _, _, q = yol(metin, f, boy); w = q[2]-q[0]
        aci = math.degrees((w+13)/yc)
        if a+aci > son: break
        parca.append((metin, f, q, aci)); a += aci
    bosluk = (son-a)/len(parca); a = son-360
    for metin, f, q, aci in parca:
        orta = a+aci/2
        d = yol(metin, f, boy, -(q[0]+q[2])/2, -(q[1]+q[3])/2)[0]
        halka.append(f'<path opacity="{op}" fill="{R.choice(RENK)}" transform="translate({N/2} {N/2}) rotate({orta:.2f}) translate(0 {-yc})" d="{d}"/>')
        a += aci+bosluk
zemin = Image.new("RGBA", (N*K, N*K), "#05070b"); zemin.alpha_composite(ciz("".join(halka)))
golge = Image.new("L", m.size, 0); golge.paste(m); golge = golge.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(44))
zemin.paste(Image.new("RGBA", m.size, "#05070b"), mask=golge.point(lambda v: min(255, int(v*1.25))))
h = ciz("".join(harf))
isik = h.filter(ImageFilter.GaussianBlur(34)); isik.putalpha(isik.split()[3].point(lambda v: int(v*.55))); zemin.alpha_composite(isik)
ince = h.filter(ImageFilter.GaussianBlur(7)); ince.putalpha(ince.split()[3].point(lambda v: int(v*.75))); zemin.alpha_composite(ince)
zemin.alpha_composite(h)
zemin.convert("RGB").resize((N, N), Image.LANCZOS).save(sys.argv[1], optimize=True)
