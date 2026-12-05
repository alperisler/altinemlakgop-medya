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
def hero(k, h, p, fs=92, extra=""):
    return f"""<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>{k}</b></div>
  <h1 style="font-size:{fs}px;margin-top:40px">{h}</h1>
  <p class="l" style="margin-top:46px;max-width:840px">{p}</p>{extra}
</div>"""

# 1 — Kanca
T["01-bolgenizde-musterim-var"] = page(photo() + hero("MESLEKTAŞIMA",
  "Bölgenizde ev arayan bir <em>müşterim</em> var.",
  "Sizi arayıp tanıştırmamı ister misiniz? Ağa katılın, bölgenizden talep geldiğinde ilk aradığım kişi siz olun."), cta="Ağa katılın")

# 2 — Müşteri + portföy
cards = "".join(f'<div class="card" style="margin-top:22px"><div class="num" style="font-size:28px;letter-spacing:.14em;font-weight:600">{a}</div>'
                f'<div style="font-weight:600;font-size:46px;letter-spacing:-.02em;margin-top:12px">{b}</div>'
                f'<div style="font-weight:400;font-size:31px;line-height:1.35;margin-top:10px;opacity:.75">{c}</div></div>'
                for a, b, c in [("MÜŞTERİ", "Alıcı ve kiracı", "Sizin bölgenizde ev, arsa ya da işyeri arayanları size yönlendiriyorum."),
                                ("PORTFÖY", "Satıcı ve ev sahibi", "Sizin bölgenizde mülkünü satmak ya da kiralamak isteyenleri size yönlendiriyorum.")])
T["02-musteri-ve-portfoy"] = page(f"""<div style="position:absolute;left:80px;right:80px;top:350px">
  <div class="k"><b>NE YÖNLENDİRİYORUM?</b></div>
  <h1 style="font-size:88px;margin:40px 0 30px">Size hem müşteri hem <em>portföy</em> gelir.</h1>{cards}</div>""")

# 3 — Portföy yönlendirme
T["03-portfoy"] = page(photo() + hero("PORTFÖY YÖNLENDİRME",
  "Satmak istediği ev sizin bölgenizde mi? Portföy <em>sizin.</em>",
  "Müşterimin mülkü benim bölgemin dışındaysa, o bölgeyi en iyi bilen meslektaşa yönlendiriyorum: size."))

# 4 — Gaziosmanpaşa'dan taşınan
T["04-tasinan-musteri"] = page(hero("MÜŞTERİ YÖNLENDİRME",
  "Gaziosmanpaşa'dan taşınan müşteri, sizin bölgenizde <em>sizi</em> bulsun.",
  "Müşterim başka bir ilçeye ya da şehre taşınacaksa onu geri çevirmiyorum; o bölgedeki meslektaşımla tanıştırıyorum.", fs=86), t="koyu")

# 5 — Nasıl işler (emlakçının gözünden)
steps = [("Başvurun", "Ofisinizi, ilçenizi ve çalıştığınız mahalleleri yazın."),
         ("Tanışalım", "Sizi arıyorum; bölgenizi, uzmanlığınızı ve çalışma şeklinizi konuşuyoruz."),
         ("Talep gelsin", "Bölgenizden müşteri ya da portföy geldiğinde sizi arıyorum."),
         ("Tanıştırayım", "Telefonla ya da WhatsApp'tan sizi müşteriyle tanıştırıyorum.")]
rows = "".join(f'<div style="display:flex;gap:34px;padding:32px 0;border-top:1.5px solid rgba(14,13,12,.16)"><div class="num" style="font-size:34px;width:60px;flex:none">0{i}</div>'
               f'<div><div style="font-weight:600;font-size:44px;letter-spacing:-.02em">{a}</div><div style="font-weight:400;font-size:32px;line-height:1.35;margin-top:8px;opacity:.75">{b}</div></div></div>'
               for i, (a, b) in enumerate(steps, 1))
T["05-nasil-isler"] = page(f"""<div style="position:absolute;left:80px;right:80px;top:340px">
  <div class="k"><b>NASIL İŞLER?</b></div>
  <h1 style="font-size:82px;margin:36px 0 46px">Talep bende, <em>iş</em> sizde.</h1>{rows}</div>""")

# 6 — Komisyon
T["06-komisyon"] = page(hero("KOMİSYON",
  "Paylaşımı işin <em>başında</em> konuşuruz.",
  "Her yönlendirmede komisyon paylaşımını müşteriyle tanıştırmadan önce, açıkça ve karşılıklı netleştiriyoruz. Sürpriz yok.", fs=94), t="koyu")

# 7 — Başka şehir
T["07-baska-sehir"] = page(photo() + hero("BAŞKA ŞEHİRDE Mİ ÇALIŞIYORSUNUZ?",
  "Müşterim sizin <em>şehrinizde</em> ev ararsa, aradığım siz olun.",
  "İstanbul dışından da katılabilirsiniz. Ağ bugün 57 ile yayılıyor."))

# 8 — Uzmanlık
uz = ["Satılık konut", "Kiralık konut", "Ticari", "Arsa / tarla", "Proje / yeni yapı", "Yazlık / turistik"]
chips = "".join(f'<span class="chip">{x}</span>' for x in uz)
T["08-uzmanlik"] = page(photo() + hero("UZMANLIĞINIZ",
  "Arsa talebi arsa <em>uzmanına</em> gider.",
  "Başvururken uzmanlık alanınızı seçin; talebi doğru meslektaşa yönlendireyim.",
  extra=f'<div style="display:flex;flex-wrap:wrap;gap:18px;margin-top:46px;max-width:920px">{chips}</div>'), cta="Başvurun")

# 9 — Gizlilik / güven
T["09-gizlilik"] = page(photo() + hero("GÜVEN",
  "Bilgileriniz ilanda değil, <em>rehberimde.</em>",
  "Adınız, ofisiniz ve telefonunuz sitede yayınlanmaz. Yalnızca size müşteri ve portföy yönlendirmek için kullanılır."))

# 10 — Meslektaşlar zaten ağda
T["10-meslektaslar"] = page("""<div style="position:absolute;left:80px;right:80px;top:380px">
  <div class="k"><b>AĞDA</b> · AKTİF EMLAKÇI</div>
  <div style="font-weight:500;font-size:280px;letter-spacing:-.06em;line-height:.95;margin-top:40px">1.819</div>
  <div class="line" style="margin:56px 0"></div>
  <h1 style="font-size:76px">Bölgenizden gelen talebi bir <em>meslektaşınız</em> almasın; siz alın.</h1>
</div>""")

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    for name, html in T.items():
        f = OUT / "_t.html"; f.write_text(html, encoding="utf-8")
        pg.goto(f.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready")
        pg.query_selector(".c").screenshot(path=str(OUT / f"emlakci-agi_{name}.png")); print("ok", name)
    b.close(); (OUT / "_t.html").unlink()
