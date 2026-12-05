"""@alperisler — "Emlakçı ağıma katıl" hikâye serisi (10 adet, 1080x1920), alperisler marka sistemi.
Kullanım: python3 emlakci_agi_hikaye.py <çıktı> <fontsource_klasörü>
Rakamlar alperisler.com.tr/emlakci-agi sayfasından (5 Aralık 2026).
"""
import sys, pathlib
from playwright.sync_api import sync_playwright

OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FS = pathlib.Path(sys.argv[2]); KIT = pathlib.Path(__file__).parent
U = lambda p: p.as_uri()
PHOTO = U(KIT / "alper.png")
LOGO_A = U(KIT / "logo/alperisler-com-tr-logo-acik-zemin.svg")
LOGO_K = U(KIT / "logo/alperisler-com-tr-logo-koyu-zemin.svg")
FONTS = "".join(f"@font-face{{font-family:'Inter Tight';font-weight:{w};src:url('{U(FS/f'inter-tight/files/inter-tight-{s}-{w}-normal.woff2')}')}}"
                for w in (400, 500, 600) for s in ("latin-ext", "latin"))
FONTS += "".join(f"@font-face{{font-family:'Instrument Serif';font-style:italic;src:url('{U(FS/f'instrument-serif/files/instrument-serif-{s}-400-italic.woff2')}')}}"
                 for s in ("latin-ext", "latin"))
TH = {"acik": dict(z="#F2EEE6", m="#0E0D0C", i="#5A544A", a="#7A5A0F", c="rgba(14,13,12,.16)", kart="#FFFFFF", logo=LOGO_A),
      "koyu": dict(z="#0E0D0C", m="#F3EFE7", i="#A39C8F", a="#E2B547", c="rgba(243,239,231,.18)", kart="#1A1816", logo=LOGO_K)}
G = "#E2B547"
URL = "alperisler.com.tr/emlakci-agi"

def page(inner, t="acik", cta="Ağa katılın"):
    C = TH[t]
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Inter Tight',sans-serif;-webkit-font-smoothing:antialiased}}
.c{{position:relative;width:1080px;height:1920px;overflow:hidden;background:{C['z']};color:{C['m']}}}
.k{{font-weight:500;font-size:26px;letter-spacing:.16em;color:{C['i']}}} .k b{{font-weight:600;color:{C['a']}}}
h1{{font-weight:600;letter-spacing:-.03em;line-height:1.05}}
em{{font-family:'Instrument Serif',serif;font-style:italic;font-weight:400;color:{C['a']};letter-spacing:0;font-size:1.12em;line-height:.9}}
p.l{{font-weight:400;font-size:38px;line-height:1.35;color:{C['i']};letter-spacing:-.01em}}
.line{{height:1.5px;background:{C['c']}}}
.btn{{display:inline-flex;align-items:center;gap:16px;border-radius:999px;background:{G};color:#0E0D0C;font-weight:600;font-size:36px;padding:26px 44px;letter-spacing:-.01em}}
.card{{background:{C['kart']};border-radius:6px;padding:34px 38px}}
.num{{font-weight:500;color:{C['a']}}}
.chip{{display:inline-block;border:1.5px solid {C['c']};border-radius:999px;padding:16px 28px;font-weight:500;font-size:32px}}
</style></head><body><div class="c">
<div style="position:absolute;left:80px;right:80px;top:170px;display:flex;align-items:center;gap:28px">
  <img src="{C['logo']}" style="height:84px;margin-left:-6px">
  <div style="width:1.5px;height:56px;background:{C['m']};opacity:.35"></div>
  <div style="font-weight:500;font-size:42px;letter-spacing:-.02em;margin-top:4px">Emlakçı Ağı</div>
</div>
{inner}
<div style="position:absolute;left:80px;bottom:270px"><span class="btn">{cta} →</span></div>
<div style="position:absolute;left:80px;bottom:190px;font-weight:500;font-size:30px;letter-spacing:-.01em">{URL}</div>
</div></body></html>"""

def photo(h=760, block=(500, 620), t="acik"):
    return (f'<div style="position:absolute;right:0;bottom:0;width:{block[0]}px;height:{block[1]}px;background:{G}"></div>'
            f'<img src="{PHOTO}" style="position:absolute;right:-30px;bottom:0;height:{h}px">')

T = {}

# 1 — Kanca: müşteri başka ilçede
T["01-kanca"] = page(photo() + """
<div style="position:absolute;left:80px;right:80px;top:340px">
  <div class="k"><b>EMLAKÇIYA SORU</b></div>
  <h1 style="font-size:92px;margin-top:40px">Müşteriniz <em>başka</em> bir ilçede ev arıyorsa ne yapıyorsunuz?</h1>
  <p class="l" style="margin-top:50px;max-width:820px">Geri çevirmeyin. O bölgeyi bilen bir meslektaşa yönlendirin, müşteriniz de işiniz de kaybolmasın.</p>
</div>""")

# 2 — Büyük rakam
T["02-aktif-emlakci"] = page("""
<div style="position:absolute;left:80px;right:80px;top:380px">
  <div class="k"><b>AĞIMIZDA</b> · AKTİF EMLAKÇI</div>
  <div style="font-weight:500;font-size:300px;letter-spacing:-.06em;line-height:.95;margin-top:40px">1.819</div>
  <div class="line" style="margin:56px 0"></div>
  <h1 style="font-size:76px">Türkiye'nin dört bir yanından <em>meslektaş</em>, tek bir ağda.</h1>
  <p class="l" style="margin-top:40px">Sıradaki siz olun.</p>
</div>""")

# 3 — Kapsama: il / ilçe
T["03-kapsama"] = page("""
<div style="position:absolute;left:80px;right:80px;top:360px">
  <div class="k"><b>KAPSAMA</b></div>
  <h1 style="font-size:84px;margin-top:40px">Müşteriniz nereye taşınırsa taşınsın, orada <em>tanıdık</em> bir emlakçı var.</h1>
  <div style="display:flex;gap:28px;margin-top:80px">
    <div class="card" style="flex:1"><div class="num" style="font-size:150px;letter-spacing:-.05em;line-height:1">57</div><div style="font-weight:500;font-size:36px;margin-top:14px">il</div></div>
    <div class="card" style="flex:1"><div class="num" style="font-size:150px;letter-spacing:-.05em;line-height:1">160</div><div style="font-weight:500;font-size:36px;margin-top:14px">ilçe</div></div>
  </div>
</div>""")

# 4 — Nasıl işler: 4 adım
steps = [("Başvuru", "Ofisinizi, ilçenizi ve mahallelerinizi yazın."),
         ("Tanışma", "Sizi arayıp bölgenizi ve çalışma şeklinizi konuşalım."),
         ("Yönlendirme", "Bölgenizde müşteri olunca sizi müşteriyle tanıştırayım."),
         ("Karşılıklı", "Gaziosmanpaşa ve çevresindeki müşterinizi de bana yönlendirin.")]
rows = "".join(f'<div style="display:flex;gap:34px;padding:34px 0;border-top:1.5px solid var(--c)"><div class="num" style="font-size:34px;width:60px;flex:none">0{i}</div>'
               f'<div><div style="font-weight:600;font-size:44px;letter-spacing:-.02em">{a}</div><div style="font-weight:400;font-size:32px;line-height:1.35;margin-top:8px;opacity:.75">{b}</div></div></div>'
               for i, (a, b) in enumerate(steps, 1))
T["04-nasil-isler"] = page(f"""
<div style="position:absolute;left:80px;right:80px;top:340px;--c:rgba(14,13,12,.16)">
  <div class="k"><b>NASIL İŞLER?</b></div>
  <h1 style="font-size:84px;margin:36px 0 50px"><em>4</em> adımda ağdasınız.</h1>
  {rows}
</div>""")

# 5 — Karşılıklı (koyu)
T["05-karsilikli"] = page("""
<div style="position:absolute;left:80px;right:80px;top:360px">
  <div class="k"><b>KARŞILIKLI</b></div>
  <h1 style="font-size:104px;margin-top:40px">Siz bana,<br>ben <em>size.</em></h1>
  <div style="display:flex;align-items:center;gap:30px;margin-top:90px">
    <div class="card" style="flex:1;text-align:center;font-weight:600;font-size:40px">Sizin<br>bölgeniz</div>
    <div style="font-size:70px;color:#E2B547">⇄</div>
    <div class="card" style="flex:1;text-align:center;font-weight:600;font-size:40px">Gaziosmanpaşa<br>ve çevresi</div>
  </div>
  <p class="l" style="margin-top:70px">Komisyon paylaşımı her yönlendirmede, işin başında karşılıklı konuşularak netleşir.</p>
</div>""", t="koyu")

# 6 — Gizlilik
T["06-gizlilik"] = page(photo() + """
<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>GİZLİLİK</b></div>
  <h1 style="font-size:90px;margin-top:40px">Adınız, ofisiniz, telefonunuz sitede <em>yayınlanmaz.</em></h1>
  <p class="l" style="margin-top:50px;max-width:780px">Bilgileriniz yalnızca size müşteri yönlendirmek için kullanılır.</p>
</div>""")

# 7 — SSS: başka şehir
T["07-baska-sehir"] = page("""
<div style="position:absolute;left:80px;right:80px;top:360px">
  <div class="k"><b>SIK SORULAN</b></div>
  <h1 style="font-size:88px;margin-top:40px">"Başka şehirden katılabilir miyim?"</h1>
  <div style="font-family:'Instrument Serif',serif;font-style:italic;font-size:360px;line-height:1;color:#7A5A0F;margin-top:40px">Evet.</div>
  <p class="l" style="margin-top:30px">Ağ bugün 57 ile yayılıyor. Sizin şehriniz de içinde olsun.</p>
</div>""")

# 8 — İstanbul ilçeleri
ist = [("Kadıköy", 72), ("Maltepe", 27), ("Başakşehir", 24), ("Beşiktaş", 21), ("Ataşehir", 18), ("Çekmeköy", 15)]
bars = "".join(f'<div style="display:flex;align-items:center;gap:24px;margin-top:26px"><div style="width:250px;font-weight:500;font-size:34px">{a}</div>'
               f'<div style="height:44px;width:{int(n/72*480)}px;background:#E2B547"></div><div class="num" style="font-size:34px">{n}</div></div>' for a, n in ist)
T["08-istanbul"] = page(f"""
<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>İSTANBUL</b> · İLÇEYE GÖRE EMLAKÇI</div>
  <h1 style="font-size:80px;margin:36px 0 40px">İstanbul'da ağ en çok <em>nerede?</em></h1>
  {bars}
  <p class="l" style="margin-top:44px">+ 29 ilçe daha. Sizin ilçeniz eksikse yeriniz hazır.</p>
</div>""")

# 9 — İstanbul dışı (koyu)
il = [("Muğla", 56), ("İzmir", 47), ("Çanakkale", 38), ("Bursa", 35), ("Antalya", 33), ("Ankara", 30)]
grid = "".join(f'<div class="card"><div class="num" style="font-size:96px;letter-spacing:-.04em;line-height:1">{n}</div><div style="font-weight:500;font-size:34px;margin-top:10px">{a}</div></div>' for a, n in il)
T["09-anadolu"] = page(f"""
<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>İSTANBUL DIŞINDA</b> · İLE GÖRE EMLAKÇI</div>
  <h1 style="font-size:80px;margin:36px 0 50px">Müşteriniz yazlık mı arıyor? <em>Tanıdık</em> hazır.</h1>
  <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px">{grid}</div>
  <p class="l" style="margin-top:44px">+ 50 il daha.</p>
</div>""", t="koyu")

# 10 — Uzmanlık
uz = ["Satılık konut", "Kiralık konut", "Ticari", "Arsa / tarla", "Proje / yeni yapı", "Yazlık / turistik"]
chips = "".join(f'<span class="chip">{x}</span>' for x in uz)
T["10-uzmanlik"] = page(photo() + f"""
<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>UZMANLIĞINIZ</b></div>
  <h1 style="font-size:90px;margin-top:40px">Hangi alanda <em>güçlüsünüz?</em></h1>
  <p class="l" style="margin-top:36px;max-width:820px">Başvururken seçin; müşteriyi doğru uzmana yönlendirelim.</p>
  <div style="display:flex;flex-wrap:wrap;gap:18px;margin-top:50px;max-width:920px">{chips}</div>
</div>""", cta="Başvurun")

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for name, html in T.items():
        f = OUT / "_t.html"; f.write_text(html, encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.query_selector(".c").screenshot(path=str(OUT / f"emlakci-agi_{name}.png")); print("ok", name)
    b.close(); (OUT / "_t.html").unlink()
