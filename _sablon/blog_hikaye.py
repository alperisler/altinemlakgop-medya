"""alperisler.com.tr — yeni blog yazısı Instagram hikâyesi (1080x1920).
Kullanım: python3 blog_hikaye.py <çıktı_klasörü> <veri.json>
veri.json: {"no": 65, "kategori": "Tapu ve Alım-Satım", "baslik_ust": "Tek Emlak Danışmanıyla Çalışın",
            "baslik_vurgu": "Bütün Mülkleriniz İçin Tek Muhatap", "maddeler": ["...", "...", "..."],
            "site": "alperisler.com.tr"}
Çıktı: blog-yazi-<no>_story-9x16.png ve aynı adla .jpg (Instagram için JPEG).
"""
import sys, json, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from build import page, logo, render
from grafik import CSS, HERO_CSS, sunburst, up

KIT = pathlib.Path(__file__).parent
D = json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf-8"))
OUT = pathlib.Path(sys.argv[1])
PHOTO = (KIT / "alper.png").as_uri()
NAME = f"blog-yazi-{D['no']}_story-9x16"

ust, vurgu = D["baslik_ust"].strip(), D["baslik_vurgu"].strip()
n = len(ust) + len(vurgu)
fs = 92 if n <= 45 else 80 if n <= 62 else 70 if n <= 80 else 62

CHECK = ('<svg viewBox="0 0 24 24" width="40" height="40" fill="none" stroke="#000" stroke-width="3.2" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>')
items = "".join(
    f'<div style="display:flex;gap:26px;align-items:flex-start">'
    f'<div style="flex:none;width:60px;height:60px;border-radius:50%;background:#F3BD48;display:flex;align-items:center;justify-content:center">{CHECK}</div>'
    f'<div style="font-weight:400;font-size:38px;line-height:1.25;padding-top:6px">{m}</div></div>'
    for m in D["maddeler"][:3])

# Canaro ağırlık kontrastı: üst satır ince (Light), sarı vurgu kalın (Black).
EX = CSS + HERO_CSS + """
.hero-title.mix{font-weight:300;letter-spacing:0}
.hero-title.mix span{font-weight:900;letter-spacing:-.01em}
"""
html = page(1080, 1920, "k", f"""
<div style="position:absolute;inset:0;background:radial-gradient(ellipse 85% 45% at 75% 92%, rgba(243,189,72,.33), rgba(0,0,0,0) 70%),#000"></div>
{sunburst(1080, 1920, 860, 1820, op=.06)}
<div style="position:absolute;right:-170px;bottom:-230px;width:720px;height:720px;border-radius:50%;background:#F3BD48"></div>
<img src="{PHOTO}" style="position:absolute;right:-60px;bottom:0;height:740px">
<div style="position:relative;padding:170px 80px 0;display:flex;align-items:center;justify-content:space-between">
  <img src="{logo('yatay_siyah-zemin')}" style="height:104px;margin-left:-12px">
</div>
<div style="position:relative;padding:0 80px;margin-top:64px">
  <div style="display:flex;gap:14px;flex-wrap:wrap">
    <span class="tag" style="background:#F3BD48;color:#000;font-size:28px">YENİ BLOG YAZISI</span>
    <span class="tag" style="border:3px solid #F3BD48;color:#F3BD48;font-size:26px;padding:9px 20px">{up(D['kategori'])}</span>
  </div>
  <div class="hero-title mix" style="font-size:{fs}px;line-height:1.04;margin-top:40px">{ust}<br><span>{vurgu}</span></div>
  <div style="width:110px;height:10px;background:#F3BD48;margin:56px 0 46px"></div>
  <div style="font-weight:800;font-size:30px;letter-spacing:.12em;color:#F3BD48;margin-bottom:30px">YAZIDA NELER VAR?</div>
  <div style="display:flex;flex-direction:column;gap:30px;max-width:640px">{items}</div>
</div>
<div style="position:absolute;left:80px;bottom:300px;display:flex;flex-direction:column;gap:8px">
  <div style="font-weight:800;font-size:40px">Alper İşler</div>
  <div style="font-weight:300;font-size:26px;opacity:.85">Gayrimenkul Danışmanı<br>Altın Emlak Gaziosmanpaşa</div>
</div>
<div style="position:absolute;left:-40px;right:-40px;bottom:150px;height:116px;background:#000;border-top:6px solid #F3BD48;border-bottom:6px solid #F3BD48;transform:rotate(-3deg);display:flex;align-items:center;justify-content:center;color:#F3BD48;font-weight:900;font-size:40px;letter-spacing:.05em"><span>{D.get('site','alperisler.com.tr').upper()}</span><span style="font-weight:300">'DE OKUYUN →</span></div>""", EX)

render({NAME: html}, OUT)
from PIL import Image
Image.open(OUT / f"{NAME}.png").convert("RGB").save(OUT / f"{NAME}.jpg", "JPEG", quality=90)
print("jpg", OUT / f"{NAME}.jpg")
