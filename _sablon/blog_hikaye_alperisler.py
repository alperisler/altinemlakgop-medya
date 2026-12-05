"""@alperisler — yeni blog yazısı Instagram hikâyesi (1080x1920), alperisler marka sistemi.
Kullanım: python3 blog_hikaye_alperisler.py <çıktı_klasörü> <veri.json> <fonts_klasörü>
fonts_klasörü: @fontsource/inter-tight ve @fontsource/instrument-serif paketlerinin bulunduğu node_modules/@fontsource
veri.json: aynı veri + "vurgu_kelime": başlıkta altın italik yazılacak TEK kelime (başlıkta birebir geçmeli),
           "tema": "koyu" | "acik" (boşsa id tek→koyu, çift→krem)
"""
import sys, json, pathlib, html as H
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
D = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
FS = pathlib.Path(sys.argv[3])
KIT = pathlib.Path(__file__).parent
PHOTO = (KIT / "alper.png").as_uri()
NAME = f"blog-yazi-{D['no']}_alperisler_story-9x16"

tema = D.get("tema") or "acik"  # kullanıcının tercihi (5 Ara 2026): krem/beyaz konsept
if tema == "koyu":
    C = dict(zemin="#0E0D0C", metin="#F3EFE7", ikincil="#A39C8F", altin="#E2B547", cizgi="rgba(243,239,231,.18)")
else:
    C = dict(zemin="#F2EEE6", metin="#0E0D0C", ikincil="#5A544A", altin="#7A5A0F", cizgi="rgba(14,13,12,.16)")
BLOK = "#E2B547"
LOGO = (KIT / "logo" / ("alperisler-com-tr-logo-koyu-zemin.svg" if tema == "koyu" else "alperisler-com-tr-logo-acik-zemin.svg")).as_uri()

def f(p): return (FS / p).as_uri()
FONTS = "".join(
    f"@font-face{{font-family:'Inter Tight';font-weight:{w};src:url('{f(f'inter-tight/files/inter-tight-{s}-{w}-normal.woff2')}')}}"
    for w in (400, 500, 600) for s in ("latin-ext", "latin"))
FONTS += "".join(
    f"@font-face{{font-family:'Instrument Serif';font-style:italic;src:url('{f(f'instrument-serif/files/instrument-serif-{s}-400-italic.woff2')}')}}"
    for s in ("latin-ext", "latin"))

baslik = H.escape(D["baslik"].strip())
vk = H.escape(D.get("vurgu_kelime", "").strip())
if vk and vk in baslik:
    baslik = baslik.replace(vk, f'<em>{vk}</em>', 1)
n = len(D["baslik"])
fs = 96 if n <= 40 else 84 if n <= 58 else 74 if n <= 76 else 66

def up(s): return s.replace("i", "İ").replace("ı", "I").upper()
rows = "".join(
    f'<div class="row"><span class="no">0{i}</span><span>{H.escape(m)}</span></div>'
    for i, m in enumerate(D["maddeler"][:3], 1))

page = f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{C['zemin']};color:{C['metin']}}}
.kicker{{font-weight:500;font-size:26px;letter-spacing:.16em;color:{C['ikincil']}}}
.kicker b{{font-weight:600;color:{C['altin']}}}
h1{{font-weight:600;font-size:{fs}px;line-height:1.06;letter-spacing:-.03em}}
h1 em{{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;color:{C['altin']};letter-spacing:0;font-size:1.12em;line-height:.9}}
.row{{display:flex;gap:30px;align-items:baseline;padding:30px 0;border-top:1.5px solid {C['cizgi']};font-weight:500;font-size:38px;line-height:1.25;letter-spacing:-.015em}}
.row:last-child{{border-bottom:1.5px solid {C['cizgi']}}}
.no{{flex:none;width:52px;font-weight:500;font-size:26px;color:{C['altin']};letter-spacing:.04em}}
.btn{{display:inline-flex;align-items:center;gap:16px;border-radius:999px;background:{BLOK};color:#0E0D0C;font-weight:600;font-size:34px;letter-spacing:-.01em;padding:24px 40px}}
</style></head><body><div class="c">
<div style="position:absolute;left:80px;right:80px;top:170px;display:flex;align-items:center;gap:30px">
  <img src="{LOGO}" style="height:96px;margin-left:-8px">
  <div style="width:1.5px;height:62px;background:{C['metin']};opacity:.35"></div>
  <div style="font-weight:500;font-size:50px;letter-spacing:-.02em;margin-top:6px">Blog</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:330px;display:flex;align-items:center;gap:24px">
  <div class="kicker"><b>YENİ YAZI</b> &nbsp;·&nbsp; {H.escape(up(D['kategori']))}</div>
  <div style="flex:1;height:1.5px;background:{C['cizgi']}"></div>
</div>
<div style="position:absolute;left:80px;right:80px;top:410px">
  <h1>{baslik}</h1>
  <div class="kicker" style="margin:60px 0 10px">YAZIDA</div>
  <div style="max-width:920px">{rows}</div>
</div>
<div style="position:absolute;right:0;bottom:0;width:520px;height:640px;background:{BLOK}"></div>
<img src="{PHOTO}" style="position:absolute;right:-30px;bottom:0;height:760px">
<div style="position:absolute;left:80px;bottom:420px">
  <div style="font-weight:600;font-size:40px;letter-spacing:-.02em">Alper İşler</div>
  <div style="font-weight:400;font-size:27px;color:{C['ikincil']};margin-top:8px">Profesyonel Emlak Danışmanınız</div>
</div>
<div style="position:absolute;left:80px;bottom:250px"><span class="btn">Yazının tamamı →</span></div>
<div style="position:absolute;left:80px;bottom:170px;font-weight:500;font-size:30px;letter-spacing:-.01em">www.alperisler.com.tr</div>
</div></body></html>"""

tmp = OUT / "_tmp_alperisler.html"; tmp.write_text(page, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    pg.query_selector(".c").screenshot(path=str(OUT / f"{NAME}.png")); b.close()
tmp.unlink()
from PIL import Image
Image.open(OUT / f"{NAME}.png").convert("RGB").save(OUT / f"{NAME}.jpg", "JPEG", quality=90)
print("ok", OUT / f"{NAME}.jpg")
