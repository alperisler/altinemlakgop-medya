"""Portföy YouTube videosu (16:9, 1920x1080, 30 fps) — @altinemlakgop
Kullanım: python3 portfoy_video.py <çıktı_klasörü> <ilan.json> [--kare]   (--kare: video yerine kontrol kareleri)
Fotoğraf yolları KIT'e göredir. Fotoğraf 4:3 ise kırpılmadan solda durur; dik fotoğraf bulanık zemine oturur.
ilan.json: {no, durum:"Satılık|Kiralık", baslik_ust, baslik_vurgu, mahalle, ilce, fiyat:int, eids:bool,
  danisman, danisman_foto, ozellik:[[etiket,değer],...en çok 6], cevre:[[yer,mesafe],...en çok 4],
  sahneler:[{foto, etiket}...], kapak_foto}
"""
import sys, json, pathlib, subprocess, wave, html
import numpy as np, cv2
from playwright.sync_api import sync_playwright

args = [a for a in sys.argv[1:] if a != "--kare"]
KARE = "--kare" in sys.argv
OUT = pathlib.Path(args[0]); OUT.mkdir(parents=True, exist_ok=True)
D = json.loads(pathlib.Path(args[1]).read_text())
sys.argv = sys.argv[:1] + [str(OUT)]          # build.py çıktı klasörünü argv'den okur
from build import page, logo, PHONE, PH, IGI, PIN, KIT

W, H, FPS = 1920, 1080, 30
PW = 1440                                      # fotoğraf alanı (4:3 tam oturur)
GIRIS, SAHNE, BILGI, KAPANIS, GECIS = 4.5, 4.2, 6.0, 7.0, 0.6
e = html.escape
fiyat = f"{D['fiyat']:,}".replace(",", ".") + " ₺" + (" / ay" if D["durum"] == "Kiralık" else "")

CSS = """
body{background:transparent}.c{background:transparent!important}
.lab{font-weight:500;font-size:24px;opacity:.62}.val{font-weight:800;font-size:38px;line-height:1.1;margin-top:4px}
.pill{display:inline-block;background:var(--y);color:#000;font-weight:800;font-size:30px;padding:13px 26px;border-radius:8px}
svg{stroke:var(--y)}
"""
# siyah zeminli logonun zemini saydamlaştırılır (fotoğraf üstünde kutu görünmesin)
_l = cv2.imread(str(KIT/"logo"/"yatay_siyah-zemin.png"))[:, :, :3].astype(np.float32); _a = _l.max(2, keepdims=True)
cv2.imwrite(str(OUT/"_logo.png"), np.dstack([_l/np.maximum(_a, 1)*255, _a]).clip(0, 255).astype(np.uint8))
LOGO = (OUT/"_logo.png").resolve().as_uri()

def ozet(n):
    return "".join(f'<div><div class="lab">{e(a)}</div><div class="val">{e(b)}</div></div>' for a, b in D["ozellik"][:n])

def yan(etiket, sira, n):
    bar = "".join(f'<i style="flex:1;height:6px;border-radius:3px;background:{"var(--y)" if j<=sira else "#3a3a3a"}"></i>' for j in range(n))
    return page(W, H, "", f"""
<div style="position:absolute;left:{PW}px;top:0;width:{W-PW}px;height:{H}px;background:#000;color:#fff;padding:54px 44px;display:flex;flex-direction:column">
  <img src="{LOGO}" style="width:360px;margin-left:-8px">
  <div style="margin-top:52px"><span class="pill">{e(D['durum'])}</span></div>
  <div style="font-weight:900;font-size:{54 if D['durum']=='Kiralık' else 56}px;color:var(--y);margin-top:26px;white-space:nowrap">{fiyat}</div>
  <div style="font-weight:500;font-size:27px;line-height:1.3;margin-top:14px">{e(D['mahalle'])}, {e(D['ilce'])}</div>
  <div style="display:grid;grid-template-columns:1fr 1fr;gap:34px 20px;margin-top:46px;border-top:2px solid #333;padding-top:38px">{ozet(6)}</div>
  <div style="margin-top:auto">
    <div style="display:flex;align-items:center;gap:14px;font-weight:800;font-size:36px;white-space:nowrap"><span style="width:36px;height:36px">{PH}</span>{PHONE}</div>
    <div style="display:flex;gap:6px;margin-top:30px">{bar}</div></div>
</div>
<div style="position:absolute;left:48px;bottom:48px;background:rgba(0,0,0,.82);color:#fff;font-weight:700;font-size:40px;padding:18px 32px;border-radius:10px;border-left:10px solid var(--y)">{e(etiket)}</div>""", CSS)

def giris(thumb=False):
    eids = f'<img src="{logo("eids")}" style="height:84px;background:#fff;border-radius:10px;padding:10px 16px">' if D.get("eids") else ""
    return page(W, H, "", f"""
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.93) 0%,rgba(0,0,0,.86) 40%,rgba(0,0,0,0) 72%)"></div>
<div style="position:absolute;left:100px;top:84px;right:100px;display:flex;justify-content:space-between;align-items:center"><img src="{LOGO}" style="height:120px">{eids}</div>
<div style="position:absolute;left:100px;bottom:96px;width:1060px;color:#fff">
  <span class="pill" style="font-size:{52 if thumb else 38}px">{e(D['durum'])}</span>
  <div class="h1" style="font-weight:300;font-size:{100 if thumb else 88}px;line-height:1.05;margin-top:32px">{e(D['baslik_ust'])}<br><b>{e(D['baslik_vurgu'])}</b></div>
  <div style="font-weight:900;font-size:{116 if thumb else 88}px;color:var(--y);margin-top:26px;white-space:nowrap">{fiyat}</div>
  <div style="display:flex;align-items:center;gap:14px;font-weight:500;font-size:38px;margin-top:20px"><span style="width:38px;height:38px">{PIN}</span>{e(D['mahalle'])}, {e(D['ilce'])}</div>
</div>""", CSS)

def cevre():
    sat = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid #333;padding:30px 0;font-size:46px"><span style="font-weight:500">{e(a)}</span><b style="font-weight:900;color:var(--y);white-space:nowrap;margin-left:40px">{e(b)}</b></div>' for a, b in D["cevre"][:4])
    return page(W, H, "", f"""
<div style="position:absolute;inset:0;background:rgba(0,0,0,.84);color:#fff;padding:84px 160px 90px;display:flex;flex-direction:column">
  <img src="{LOGO}" style="height:110px;align-self:flex-start;margin-left:-10px">
  <div style="margin:auto 0"><div class="h1" style="font-weight:300;font-size:88px">Yakınında <b>neler var?</b></div><div style="margin-top:40px">{sat}</div></div>
</div>""", CSS)

def kapanis():
    f = KIT / "danisman" / (D.get("danisman_foto") or "yok")
    av = f'<img src="{f.as_uri()}" style="width:250px;height:250px;border-radius:50%;object-fit:cover;border:8px solid #000">' if f.is_file() else ""
    eids = f'<img src="{logo("eids")}" style="height:100px;background:#fff;border-radius:10px;padding:12px 18px">' if D.get("eids") else ""
    return page(W, H, "", f"""
<div style="position:absolute;inset:0;background:var(--y);color:#000;padding:84px 120px 90px;display:flex;flex-direction:column">
  <div style="display:flex;justify-content:space-between;align-items:center"><img src="{logo('yatay_sari-zemin')}" style="height:140px;margin-left:-14px">{eids}</div>
  <div class="h1" style="font-weight:300;font-size:112px;line-height:1.04;margin-top:auto">Yerinde görmek için <b>bizi arayın</b></div>
  <div style="display:flex;align-items:center;gap:44px;margin-top:60px">{av}
    <div><div style="font-weight:800;font-size:50px">{e(D['danisman'])}</div><div style="font-weight:500;font-size:34px;margin-top:6px">Gayrimenkul danışmanı</div>
    <div style="font-weight:900;font-size:96px;line-height:1;margin-top:20px;white-space:nowrap">{PHONE}</div></div></div>
  <div style="display:flex;justify-content:space-between;margin-top:auto;font-weight:700;font-size:36px"><span>altinemlakgop.com</span><span>İlan no: {e(str(D['no']))}</span></div>
</div>""", CSS)

# --- sabit katmanlar (bir kez çizilir)
S = D["sahneler"]; n = len(S)
sayfa = [giris()] + [yan(s["etiket"], i, n) for i, s in enumerate(S)] + ([cevre()] if D.get("cevre") else []) + [kapanis(), giris(True)]
kat = []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
    for i, h in enumerate(sayfa):
        t = OUT / f"_k{i}.html"; t.write_text(h); pg.goto(t.as_uri()); pg.evaluate("document.fonts.ready")
        im = cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True), np.uint8), cv2.IMREAD_UNCHANGED)
        im = cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA); t.unlink()
        a = cv2.merge([im[:, :, 3]] * 3)
        kat.append((cv2.multiply(im[:, :, :3], a, scale=1/255), cv2.bitwise_not(a)))
    b.close()
(OUT/"_logo.png").unlink()

def foto(yol, w, h):
    """w x h alana hazırlar; oran çok farklıysa bulanık zemin üstüne tamamını koyar."""
    im = cv2.cvtColor(cv2.imread(str(KIT / yol)), cv2.COLOR_BGR2RGB); ih, iw = im.shape[:2]
    k = max(w/iw, h/ih); kap = min(w/iw, h/ih)
    def olc(o):
        r = cv2.resize(im, (round(iw*o), round(ih*o)), interpolation=cv2.INTER_LANCZOS4 if o > 1 else cv2.INTER_AREA)
        return r
    r = olc(k); y, x = (r.shape[0]-h)//2, (r.shape[1]-w)//2; dolu = r[y:y+h, x:x+w].copy()
    if k/kap < 1.45: return dolu
    z = cv2.GaussianBlur(cv2.resize(dolu, (w//4, h//4)), (0, 0), 12); z = cv2.convertScaleAbs(cv2.resize(z, (w, h)), alpha=.55)
    r = olc(kap); y, x = (h-r.shape[0])//2, (w-r.shape[1])//2; z[y:y+r.shape[0], x:x+r.shape[1]] = r
    return z

def yakin(im, t, i):
    h, w = im.shape[:2]; z = 1 + .05 * (t if i % 2 == 0 else 1 - t); cx = w * (.5 + (.12 if i % 4 < 2 else -.12))
    M = np.float32([[z, 0, cx*(1-z)], [0, z, h*.5*(1-z)]])
    return cv2.warpAffine(im, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

kapak = foto(D.get("kapak_foto") or S[0]["foto"], W, H)
bolum = [("tam", kapak, GIRIS, 0)] + [("yan", foto(s["foto"], PW, H), SAHNE, i+1) for i, s in enumerate(S)]
if D.get("cevre"): bolum.append(("tam", kapak, BILGI, n+1))
bolum.append(("tam", kapak, KAPANIS, len(sayfa)-2))

def ciz(bi, t):
    tur, im, sure, k = bolum[bi]; z = yakin(im, min(1, t/(sure+GECIS)), bi)
    if tur == "yan":
        f = np.zeros((H, W, 3), np.uint8); f[:, :PW] = z
    else: f = z
    rgb, inv = kat[k]
    return cv2.add(cv2.multiply(f, inv, scale=1/255), rgb)

def jpg(ad, f): cv2.imwrite(str(OUT/ad), cv2.cvtColor(f, cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
ad = f"portfoy-{D['no']}"
rgb, inv = kat[-1]; jpg(f"{ad}_kapak.jpg", cv2.add(cv2.multiply(kapak, inv, scale=1/255), rgb))
if KARE:
    for i in range(len(bolum)): jpg(f"kare-{i:02d}.jpg", ciz(i, 2))
    sys.exit()

toplam = sum(x[2] for x in bolum)
# --- müzik: kendi ürettiğimiz sakin ses yatağı (telif yok)
sr = 44100; N = int(toplam*sr); ses = np.zeros((N + sr*6, 2), np.float32); bpm = 80; vur = 60/bpm
akor = [[57, 60, 64, 71], [53, 57, 60, 67], [48, 55, 64, 71], [55, 59, 62, 69]]
def nota(m, sure, tip):
    t = np.arange(int(sure*sr))/sr; f = 440*2**((m-69)/12)
    if tip == "yastik":
        s = sum(np.sin(2*np.pi*f*d*t)*g for d, g in ((1, .5), (1.003, .4), (.5, .35), (2, .08)))
        return s*np.minimum(1, t/1.2)*np.minimum(1, (sure-t)/1.4)
    return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*5)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*9))*np.exp(-t*2.4)*np.minimum(1, t/.006)
def koy(s, an, g, pan):
    i = int(an*sr)
    if i >= N: return
    s = s[:len(ses)-i]*g; ses[i:i+len(s), 0] += s*(1-pan); ses[i:i+len(s), 1] += s*pan
an, k = 0.0, 0
while an < toplam:
    A = akor[k % 4]
    for j, m in enumerate(A): koy(nota(m, vur*4+1.4, "yastik"), an, .055, .35+.1*j)
    koy(nota(A[0]-24, vur*3.6, "tel"), an, .16, .5)
    for j, q in enumerate([0, 2, 1, 3, 2, 1, 3, 2]):
        if k > 0: koy(nota(A[q]+12, 1.6, "tel"), an+j*vur/2, .075 if j % 2 else .1, .3+.4*(j % 2))
    an += vur*4; k += 1
ses = ses[:N]; t = np.arange(N)/sr
ses *= (np.minimum(1, t/1.0)*np.clip((toplam-t)/2.5, 0, 1))[:, None]; ses *= .5/np.abs(ses).max()
with wave.open(str(OUT/"_ses.wav"), "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(sr); wf.writeframes((ses*32767).astype("<i2").tobytes())

gec = OUT/f"_{ad}.mp4"
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", str(OUT/"_ses.wav"), "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(gec)], stdin=subprocess.PIPE)
for i, (_, _, sure, _) in enumerate(bolum):
    for q in range(round(sure*FPS)):
        t = q/FPS; f = ciz(i, t)
        if i and t < GECIS:                     # önceki bölümden yumuşak geçiş
            a = t/GECIS; a = a*a*(3-2*a); f = cv2.addWeighted(f, a, ciz(i-1, bolum[i-1][2]+t), 1-a, 0)
        if not i and t < .4: f = cv2.convertScaleAbs(f, alpha=t/.4)
        ff.stdin.write(f.tobytes())
ff.stdin.close()
if ff.wait(): sys.exit("ffmpeg hatası")
gec.rename(OUT/f"{ad}.mp4"); (OUT/"_ses.wav").unlink()
print(OUT/f"{ad}.mp4", f"{toplam:.1f} sn")
