# Immagini derivate: hero ritagliato (senza il materasso in primo piano), OG 1200x630, icone. Uso: python -E -P extra.py <cartella-progetto>
# Va lanciato DOPO ottimizza.py (che riscrive img-meta.json).
import sys, os, json
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageOps, ImageDraw, ImageFont
root = sys.argv[1]
S = os.path.join(root, "sito"); I = os.path.join(S, "img")
metap = os.path.join(root, "strumenti", "img-meta.json"); meta = json.load(open(metap))

def load(apt, folder, n):
    im = ImageOps.exif_transpose(Image.open(os.path.join(root, "foto-originali", folder, "IMG_%d.jpg" % n))).convert("RGB")
    return ImageOps.autocontrast(im, cutoff=0.2)

# hero Trilocale: taglia il 24% inferiore (materasso imballato in primo piano)
im = load("verde", "app2", 1647); w, h = im.size
crop = im.crop((0, 0, w, int(h * 0.76)))
for tw in (800, 1800):
    th = round(crop.size[1] * tw / crop.size[0])
    crop.resize((tw, th), Image.LANCZOS).save(os.path.join(I, "verde", "hero-crop-%d.webp" % tw), "WEBP", quality=78, method=6, exif=b"")
    meta.setdefault("verde/hero-crop", {"sizes": {}})["sizes"][str(tw)] = [tw, th]

def og(src, name, box=None):
    im = src if not isinstance(src, str) else Image.open(src).convert("RGB")
    im = ImageOps.fit(im, (1200, 630), Image.LANCZOS, centering=(0.5, 0.45))
    im.save(os.path.join(I, name), "JPEG", quality=82, optimize=True, progressive=True)
og(crop, "og-home.jpg"); og(crop, "og-trilocale.jpg")
og(os.path.join(I, "blu", "hero-1800.webp"), "og-bilocale.jpg")

# icone
FONT = next((f for f in ("C:/Windows/Fonts/georgiab.ttf", "C:/Windows/Fonts/georgia.ttf") if os.path.exists(f)), None)
def icon(sz, pad_round=True):
    s = 4; N = sz * s
    img = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, N - 1, N - 1], radius=int(N * .22) if pad_round else 0, fill=(29, 74, 115, 255))
    f = ImageFont.truetype(FONT, int(N * .44)) if FONT else ImageFont.load_default()
    d.text((N / 2, N * .52), "CA", font=f, fill=(246, 239, 227, 255), anchor="mm")
    d.rectangle([N * .3, N * .76, N * .7, N * .79], fill=(201, 150, 46, 255))
    return img.resize((sz, sz), Image.LANCZOS)
for sz, nm, rnd in ((32, "favicon-32.png", True), (192, "icon-192.png", True), (512, "icon-512.png", True), (180, "apple-touch-icon.png", False)):
    icon(sz, rnd).save(os.path.join(S, nm), optimize=True)
open(os.path.join(S, "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#1d4a73"/><text x="32" y="38" font-family="Georgia,serif" font-weight="700" font-size="26" text-anchor="middle" fill="#f6efe3">CA</text><rect x="19" y="47" width="26" height="2" fill="#c9962e"/></svg>')
json.dump(meta, open(metap, "w"), indent=1)
print("ok")
