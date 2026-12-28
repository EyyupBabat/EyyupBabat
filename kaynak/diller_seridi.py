"""Okulda görülen diller şeridi: python diller_seridi.py çıktı_klasörü"""
import re, sys, os
from ortak import yol, KOK
def oku(f): return open(f"{KOK}/simgeler/{f}.svg").read()
def ic(s, on):   # dış <svg> kalır, kimlikler çakışmasın diye önek alır
    s = re.sub(r'\bid="([^"]+)"', rf'id="{on}\1"', s); s = re.sub(r'url\(#([^)]+)\)', rf'url(#{on}\1)', s)
    return re.sub(r'(xlink:href|href)="#([^"]+)"', rf'\1="#{on}\2"', s)
for tema, yazi in (("dark", "#c9d1d9"), ("light", "#424a53")):
    p = re.split(r'<g transform="translate\(\d+, 0\)">', oku("eski-"+tema))[1:]
    eski = lambda i: p[i][:p[i].rindex("</g>")]
    a, _, k = yol("A", "NotoSans", 150, 0, 0, 800)
    cizgi = 'fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round"'
    access = ('<rect width="256" height="256" rx="60" fill="#A4373A"/>'
        f'<g {cizgi} opacity=".95"><ellipse cx="172" cy="78" rx="46" ry="19"/><path d="M218 78v96c0 11-21 19-46 19M218 126c0 9-14 16-33 18"/></g>'
        f'<path fill="#fff" d="{yol("A", "NotoSans", 170, 34-k[0], 192, 800)[0]}"/>')
    sql = f'<rect width="256" height="256" rx="60" fill="#242938"/>' + ic(oku("sql"), "sq").replace("<svg ", '<svg x="38" y="38" width="180" height="180" ', 1)
    liste = [("Access", access), ("SQL Server", sql), ("React", eski(4)), ("Python", eski(0)), ("C", ic(oku("C"), "c")), ("C++", ic(oku("CPP"), "cp")),
             ("C#", ic(oku("CS"), "cs")), ("HTML", eski(8)), ("CSS", eski(9)), ("JavaScript", eski(2))]
    g = "".join(f'<g transform="translate({i*310+12} 0)">{s}<path fill="{yazi}" d="{yol(ad, "NotoSans", 48, 128, 322, 500, orta=True)[0]}"/></g>' for i, (ad, s) in enumerate(liste))
    ad = ", ".join(q[0] for q in liste)
    open(f"{sys.argv[1]}/diller-{tema}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 3070 345" width="800" height="90" fill="none" role="img" aria-label="{ad}"><title>{ad}</title>{g}</svg>')
