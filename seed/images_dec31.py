# Download Higgsfield z_image results, convert to WebP q78 max 1200w, fix imageW/H and alt in front matter.
import sys,subprocess,io,yaml,re
from PIL import Image
urls={l.split()[0]:l.split()[2] for l in open(sys.argv[2]) if l.split()[1]=="completed"}
for line in open(sys.argv[1]):
    if not line.strip(): continue
    site,slug,job=line.split()[:3]
    if job not in urls: print("MISSING",slug); continue
    data=subprocess.run(["curl","-sL",urls[job]],capture_output=True).stdout
    im=Image.open(io.BytesIO(data)).convert("RGB")
    if im.width>1200: im=im.resize((1200,round(im.height*1200/im.width)),Image.LANCZOS)
    out=f"sites/{site}/static/images/{slug}.webp"; im.save(out,"WEBP",quality=78)
    p=f"sites/{site}/content/{slug}.md"; t=open(p).read(); h,fm,body=t.split("---",2)
    f=yaml.safe_load(fm); f["imageW"],f["imageH"]=im.width,im.height
    alt=f.get("imageAlt","")
    if "stand-in photo showing" in alt:
        kw=alt.split(":")[0]; desc=sys.argv[3] if len(sys.argv)>3 else ""
    open(p,"w").write("---\n"+yaml.safe_dump(f,sort_keys=False,allow_unicode=True,width=10000)+"---"+body)
    print(slug,im.size,"|",f.get("imageAlt","")[:70])
