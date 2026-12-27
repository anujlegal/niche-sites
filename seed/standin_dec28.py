import yaml,shutil,re
M={"menuprices":[("hungry-howies-menu-prices","marcos-pizza-menu-prices","Hungry Howie's menu prices"),("mcdonalds-deals","mcdonalds-menu-prices","McDonald's deals"),("fast-food-open-new-years-day","fast-food-deals-this-week","Fast food open on New Year's Day"),("cheapest-pizza-deals","dominos-vs-pizza-hut-prices","Cheapest pizza deals")],
"sendwishes":[("valentines-day-messages-for-friends","galentines-day-messages","Valentine's Day messages for friends"),("work-anniversary-messages","congratulations-messages","Work anniversary messages")],
"dinnerideas":[("air-fryer-steak-bites","beef-stir-fry","Air fryer steak bites"),("air-fryer-pork-tenderloin","air-fryer-pork-chops","Air fryer pork tenderloin")]}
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
