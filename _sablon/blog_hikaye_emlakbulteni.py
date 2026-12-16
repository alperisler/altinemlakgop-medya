"""@emlakbulteniyt — yeni blog yazısı Instagram hikâyesi (1080x1920), Emlak Bülteni tasarım sistemi.
Kullanım: python3 blog_hikaye_emlakbulteni.py <çıktı_klasörü> <veri.json>
veri.json: @altinemlakgop ile AYNI dosya (no, kategori, baslik_ust, baslik_vurgu, maddeler).
Başlık otomatik büyük harfe çevrilir ve alana sığana kadar küçültülür.
"""
import sys, json, pathlib, html as H
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
D = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
EB = pathlib.Path(__file__).resolve().parent / "emlakbulteni"
NAME = f"blog-yazi-{D['no']}_emlakbulteni_story-9x16"

def u(n): return (EB / n).as_uri()
def up(s): return H.escape(s.strip().replace("i", "İ").replace("ı", "I").upper())

FONTS = "".join(
    f"@font-face{{font-family:'{a}';font-weight:{w};src:url('{u(f)}')}}" for a, w, f in (
        ("Inter", 500, "Inter-Medium.otf"), ("Inter", 600, "Inter-SemiBold.otf"),
        ("Inter Display", 700, "InterDisplay-Bold.otf"), ("Inter Display", 800, "InterDisplay-ExtraBold.otf")))
rows = "".join(f'<div class="row"><i></i><span>{H.escape(m)}</span></div>' for m in D["maddeler"][:3])

page = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1920px;overflow:hidden;color:#ecf1f7;background:linear-gradient(180deg,#030812 0%,#0a1d3a 55%,#030812 100%)}}
.sehir{{position:absolute;left:0;right:0;bottom:0;height:1000px;background:url('{u("istanbul-tel-cerceve.jpg")}') 66% 0/auto 1000px no-repeat;
  -webkit-mask-image:linear-gradient(180deg,transparent 0,#000 34%,#000 48%,rgba(0,0,0,.28) 66%,rgba(0,0,0,.2) 100%)}}
.izgara{{position:absolute;inset:0;opacity:.4;background-image:linear-gradient(rgba(150,182,218,.22) 1px,transparent 1px),linear-gradient(90deg,rgba(150,182,218,.22) 1px,transparent 1px);background-size:80px 80px;background-position:-10px 0;
  -webkit-mask-image:linear-gradient(180deg,#000 45%,transparent 65%)}}
.kicker{{font-weight:600;font-size:24px;letter-spacing:8px;color:#f3bd46;white-space:nowrap}}
h1{{font-family:'Inter Display';font-weight:800;line-height:1.06;letter-spacing:1px;font-size:88px;text-wrap:balance}}
h1 b{{display:block;text-wrap:balance;font-weight:800;color:#f3bd46}}
.kart{{background:linear-gradient(160deg,#0b1d3a,#122a52);border-radius:26px;padding:20px 44px;box-shadow:0 0 0 1px rgba(150,182,218,.22)}}
.row{{display:flex;align-items:center;gap:28px;padding:26px 0;font-weight:500;font-size:38px;line-height:1.25}}
.row+.row{{border-top:1px solid rgba(150,182,218,.22)}}
.row i{{flex:none;width:28px;height:4px;background:#f3bd46}}
.bant{{display:inline-block;background:#f3bd46;color:#071a33;font-family:'Inter Display';font-weight:800;font-size:38px;border-radius:999px;padding:24px 48px}}
</style></head><body><div class="c">
<div class="sehir"></div><div class="izgara"></div>
<img src="{u("logo-sari.png")}" style="position:absolute;left:90px;top:190px;width:270px">
<div style="position:absolute;left:90px;right:90px;top:385px">
  <div class="kicker">YENİ YAZI · {up(D['kategori'])}</div>
  <div style="width:70px;height:3px;background:#f3bd46;margin:26px 0 28px"></div>
  <div id="kutu" style="max-height:400px"><h1>{up(D['baslik_ust'])}<b>{up(D['baslik_vurgu'])}</b></h1></div>
  <div class="kart" style="margin-top:52px">{rows}</div>
</div>
<div style="position:absolute;left:0;right:0;bottom:250px;text-align:center">
  <span class="bant">Yazının tamamı alperisler.com.tr'de</span>
  <div style="font-family:'Inter Display';font-weight:800;font-size:40px;letter-spacing:4px;margin-top:44px">HER SALI <span style="color:#96b6da;font-weight:500">|</span> <span style="color:#f3bd46">21.00</span></div>
  <div style="font-weight:600;font-size:22px;letter-spacing:8px;color:#96b6da;margin-top:14px">ALPER İŞLER YOUTUBE KANALINDA</div>
</div>
</div></body></html>"""

tmp = OUT / "_tmp_eb.html"; tmp.write_text(page, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
    px = pg.evaluate("""() => {const h=document.querySelector('h1'); let s=88;
      while(s>48 && (h.offsetHeight>400 || h.scrollWidth>900)){s-=2; h.style.fontSize=s+'px'} return s}""")
    sigmayan = pg.evaluate("""() => {const h=document.querySelector('h1'),k=document.querySelector('.kart').getBoundingClientRect(),
      t=document.querySelector('.bant').getBoundingClientRect(), c=document.querySelector('.kicker');
      return h.offsetHeight>400||h.scrollWidth>900||k.bottom>t.top-40||c.scrollWidth>900}""")
    pg.query_selector(".c").screenshot(path=str(OUT / f"{NAME}.png")); b.close()
tmp.unlink()
Image.open(OUT / f"{NAME}.png").convert("RGB").save(OUT / f"{NAME}.jpg", "JPEG", quality=90)
print("ok", OUT / f"{NAME}.jpg", f"başlık {px}px")
if sigmayan: sys.exit("UYARI: metin alana sığmıyor, başlığı/maddeleri kısalt")
