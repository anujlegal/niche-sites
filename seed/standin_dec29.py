import yaml,shutil,re
M={"menuprices":[("wendys-vs-burger-king-prices","wendys-vs-mcdonalds-prices","Wendy's vs Burger King prices"),("fast-food-chicken-sandwich-prices","chick-fil-a-vs-popeyes-prices","Fast food chicken sandwich prices"),("fast-food-nugget-prices","chick-fil-a-menu-prices","Fast food nugget prices"),("popeyes-vs-churchs-prices","churchs-texas-chicken-menu-prices","Popeyes vs Church's prices")],
"sendwishes":[("valentines-day-messages-for-mom","mothers-day-messages","Valentine's Day messages for mom"),("thank-you-messages-for-coworkers","congratulations-messages","Thank you messages for coworkers")],
"dinnerideas":[("honey-garlic-chicken-breast","honey-garlic-chicken","Honey garlic chicken breast"),("air-fryer-turkey-breast","leftover-turkey-recipes","Air fryer turkey breast")]}
for site,L in M.items():
  for new,src,kw in L:
    d=f"sites/{site}/"
    sfm=yaml.safe_load(open(d+f"content/{src}.md").read().split("---")[1])
    shutil.copy(d+f"static/images/{src}.webp",d+f"static/images/{new}.webp")
    desc=sfm["imageAlt"].split(":",1)[-1].strip()
    desc=re.sub(r"\s*\((illustrative|stand-in) photo\)","",desc)
    alt=f"{kw}: stand-in photo showing {desc}"
    t=open(d+f"content/{new}.md").read(); h,fm,body=t.split("---",2)
    f=yaml.safe_load(fm); f["imageAlt"]=alt; f["imageW"]=sfm.get("imageW",1200); f["imageH"]=sfm.get("imageH",675)
    open(d+f"content/{new}.md","w").write("---\n"+yaml.safe_dump(f,sort_keys=False,allow_unicode=True,width=10000)+"---"+body)
    print(new,"<-",src,"|",alt)
# nugget page later switched to the raising-canes-menu-prices photo with a brand-free alt (done by hand on 29 Dec 2026)
