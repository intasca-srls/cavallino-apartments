# Uso: python -E -P ottimizza.py <cartella-cavallino-apartments>
import sys, json, os
from PIL import Image, ImageOps, ImageStat
root = sys.argv[1]
MAP = {
 "blu": ("app1", {"hero":[1583],"soggiorno":[1561,1560,1580,1603],"cucina":[1582,1581,1676],
   "camera":[1570,1598,1595,1597,1568],"bagno":[1591,1593,1589,1587],"balcone":[1667,1675],"dettaglio":[1578,1585,1678]}),
 "verde": ("app2", {"hero":[1647],"soggiorno":[1606,1645,1644,1663,1609],"divano-letto":[1642],
   "seconda-stanza":[1612,1639,1654],"camera":[1614,1617,1650,1616],"bagno":[1621,1625,1628],
   "lavanderia":[1636],"dettaglio":[1659,1657]}),
}
def balance(im, strength=1.0):
    st = ImageStat.Stat(im.resize((200,200))).mean
    g = sum(st)/3
    gains = [max(0.93, min(1.07, 1+(g/m-1)*0.6*strength)) for m in st]
    r,gc,b = im.split()
    r=r.point(lambda v:min(255,v*gains[0])); gc=gc.point(lambda v:min(255,v*gains[1])); b=b.point(lambda v:min(255,v*gains[2]))
    return Image.merge("RGB",(r,gc,b))
meta = {}; total = 0
for apt,(folder,groups) in MAP.items():
    out = os.path.join(root,"sito","img",apt); os.makedirs(out,exist_ok=True)
    for name,ids in groups.items():
        for i,n in enumerate(ids,1):
            base = name if name in ("hero",) else f"{name}-{i}"
            im = ImageOps.exif_transpose(Image.open(os.path.join(root,"foto-originali",folder,f"IMG_{n}.jpg"))).convert("RGB")
            im = balance(im, 1.0 if apt=="verde" else 0.5)
            im = ImageOps.autocontrast(im, cutoff=0.2)
            ow,oh = im.size; sizes={}
            for w in (800,1800):
                if w>ow: w=ow
                h = round(oh*w/ow)
                p = os.path.join(out,f"{base}-{w}.webp")
                im.resize((w,h),Image.LANCZOS).save(p,"WEBP",quality=78,method=6,exif=b"")
                sizes[w]=[w,h]; total+=os.path.getsize(p)
            meta[f"{apt}/{base}"]={"orig":[ow,oh],"sizes":sizes}
json.dump(meta,open(os.path.join(root,"strumenti","img-meta.json"),"w"),indent=1)
print("MB",round(total/1e6,2),"files",len(meta))
