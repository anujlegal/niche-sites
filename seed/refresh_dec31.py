# Refreshes for 31 Dec 2026: weekly deals page, honey garlic chicken, New Year wishes.
import yaml, html, re
B="/home/claude/niche-sites/sites/"
def load(p):
    t=open(B+p).read(); _,fm,body=t.split("---",2); return yaml.safe_load(fm),body
def save(p,fm,body):
    t="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---"+body
    assert "—" not in t and "–" not in t, p
    open(B+p,"w").write(t)
def rep(body,a,b):
    assert a in body, a[:80]; return body.replace(a,b,1)

# ---------- 1. Fast food deals this week ----------
p="menuprices/content/fast-food-deals-this-week.md"; fm,body=load(p)
fm["title"]="Fast Food Deals This Week: Dec 31 to Jan 6, 2027 (Updated)"
fm["description"]="Fast food deals this week (Dec 31, 2026 to Jan 6, 2027): Wingstop 30 for $30, KFC BOGO bowls, McDonald's $5 meal, Popeyes 12 for $12 and New Year deals."
fm["answer"]="The best fast food deals this week (Dec 31, 2026 to Jan 6, 2027) are Wingstop's 30 wings for $30 on Dec 31 and Jan 3, KFC's buy one, get one free Famous Bowl Combo for Rewards members, Popeyes' 12 wings or tenders for $12 online, McDonald's $5 McChicken Meal Deal and the $3.98 Whopper on Wednesday, Jan 6. Hours may be shorter on January 1. Prices vary by location."
fm["updated"]="2026-12-31"
faq=fm["faq"]
for f in faq:
    if f["q"]=="What fast food deals end this week?":
        f["a"]="Wingstop's 30 wings for $30 ends January 3 and Popeyes' free Monday wings for Rewards members end January 4, 2027. Seasonal menus end too: Chick-fil-A's peppermint drinks on January 2, Dairy Queen's holiday Blizzards on January 3 and Krispy Kreme's holiday doughnuts on January 4, according to the chains' announcements as listed by MenuXP."
faq.insert(1,{"q":"What new fast food deals start in January 2027?","a":"Taco Bell's new Luxe Value Menu lineup starts on January 7, 2027, with items from $1.29 to $2.99, and Starbucks' winter menu is expected from January 4. McDonald's $2 breakfast sandwich and free fries app offers carry on to March 31, 2027."})
faq.insert(2,{"q":"What is KFC's best deal right now?","a":"For two people, the buy one, get one free Famous Bowl Combo for KFC Rewards members on kfc.com or the app. For one, the $7 Box Feast. KFC also lists a $2 Pot Pie with a digital order of $10 or more (kfc.com, December 27, 2026)."})
fm["sources"].append({"title":"MenuXP: Fast food holiday menu items 2026, dates from chain announcements (updated Dec 27, 2026)","url":"https://www.menuxp.com/blog/holiday-menu-items"})
for s in fm["sources"]:
    if s["url"]=="https://www.menuxp.com/blog/kfc-deals": s["title"]="MenuXP: KFC specials, digital offers checked on kfc.com (updated Dec 27, 2026)"
    if s["url"]=="https://www.menuxp.com/blog/burger-king-deals": s["title"]="MenuXP: Burger King specials, bk.com offers and BK press releases (updated Dec 27, 2026)"
body=rep(body,"These are the fast food deals running in the week of December 28, 2026 to January 3, 2027, refreshed on December 28.","These are the fast food deals running in the week of December 31, 2026 to January 6, 2027, refreshed on December 31. Happy New Year!")
body=rep(body,"| Wingstop | 30 classic or boneless wings, up to 3 flavors, Dec 31 and Jan 3 | $30 ($36 in AK and HI) | Reported by QSR, Dec 16 |",
"| Wingstop | 30 classic or boneless wings, up to 3 flavors, Dec 31 and Jan 3 | $30 ($36 in AK and HI) | Reported by QSR, Dec 16 |\n| KFC | Buy one Famous Bowl Combo, get one free (Rewards, kfc.com or app) | BOGO | Confirmed on kfc.com Dec 27 |\n| KFC | Pot Pie with a digital order of $10 or more | $2 | Confirmed on kfc.com Dec 27 |\n| Burger King | Whopper Wednesday for Royal Perks members, Jan 6 | $3.98 | Confirmed on bk.com |")
body=rep(body,"- **Whopper Wednesday:** a $3.98 Whopper for Royal Perks members on Wednesdays (Dec 30) at participating stores.","- **Whopper Wednesday:** a $3.98 Whopper for Royal Perks members on Wednesdays (next on January 6) at participating stores, before tax, not in Alaska, Hawaii or US territories.\n- **Holiday bundles:** the Holiday Burger Bundle (2 Whopper Jr., 2 cheeseburgers, 2 medium fries) was $16.99 at every store that listed it on December 27, and the Festive Trio Bundle $29.99. BK gave no end date.")
body=rep(body,"- **KFC Go Buckets:** $3.49, and $7, $9 and $11 Box Feasts, listed on kfc.com in December 2026.","- **KFC Go Buckets:** $3.49, and $7, $9 and $11 Box Feasts, listed on kfc.com in December 2026.\n- **KFC digital offers (kfc.com, December 27):** buy one Famous Bowl Combo, get one free for KFC Rewards members; a $2 Pot Pie with a digital order of $10 or more; and 25% off a 12-piece Chicken Meal online. All KFC offers: [KFC deals](/kfc-deals/).")
body=rep(body,"Wingstop's **30 wings for $30** runs every Thursday and Sunday through January 3, 2027, so the last two days are December 31 and January 3.","Wingstop's **30 wings for $30** runs every Thursday and Sunday through January 3, 2027, so today, December 31, and Sunday, January 3 are the last two days.")
body=rep(body,"## Gift card bonuses (reported)\n\n- **Subway:** a free Footlong with every $50 gift card bought on its website through December 31, 2026.\n- **Panera:** a $10 bonus card with $50 in gift cards bought online through December 31, 2026, redeemable January 1 to 31, 2027.",
"## Holiday menus ending this week\n\n| Chain | Item | Ends |\n| --- | --- | --- |\n| Chick-fil-A | Peppermint Cream Cold Brew and Peppermint Chip Milkshake | January 2, 2027, while supplies last |\n| Dairy Queen | Cookie Swap holiday Blizzards | January 3, 2027 |\n| Krispy Kreme | Holiday doughnuts | January 4, 2027 |\n| Cold Stone Creamery | Holiday ice cream and cakes | January 5, 2027 |\n\nDates are from the chains' own announcements as collected by MenuXP on December 27, 2026.\n\n## Gift card bonuses ending today (reported)\n\n- **Subway:** a free Footlong with every $50 gift card bought on its website through December 31, 2026.\n- **Panera:** a $10 bonus card with $50 in gift cards bought online through December 31, 2026, redeemable January 1 to 31, 2027.")
body=rep(body,"Price comparisons: [KFC vs Popeyes](/kfc-vs-popeyes-prices/),","Wings this week: [fast food wings prices](/fast-food-wings-prices/). Feeding kids: [fast food kids meal prices](/fast-food-kids-meal-prices/).\n\nPrice comparisons: [Popeyes vs Bojangles](/popeyes-vs-bojangles-prices/), [KFC vs Popeyes](/kfc-vs-popeyes-prices/),")
save(p,fm,body); print("deals ok")

# ---------- 2. Honey garlic chicken ----------
p="dinnerideas/content/honey-garlic-chicken.md"; fm,body=load(p)
fm["title"]="Honey Garlic Chicken: Easy 30-Minute Recipe (Skillet or Air Fryer)"
fm["description"]="Easy honey garlic chicken in 30 minutes: juicy boneless thighs in a sticky honey, soy and garlic sauce. Skillet method plus air fryer and oven times."
fm["updated"]="2026-12-31"
fm["faq"].insert(1,{"q":"Can I bake honey garlic chicken in the oven?","a":"Yes. Bake seasoned boneless thighs on a lined tray at 400°F (200°C) for 20 to 25 minutes until they reach 165°F (74°C), simmer the sauce in a small pan for 3 to 4 minutes until syrupy, then toss the chicken in it."})
fm["faq"].insert(3,{"q":"Can I use frozen chicken thighs?","a":"Thaw them first in the fridge overnight for the skillet method, because frozen thighs release water and won't brown. Pat them dry before cooking."})
fm["sources"]=fm.get("sources") or []
body=rep(body,"## More easy chicken dinners","## Honey garlic chicken three ways\n\n| Method | Temperature | Time |\n| --- | --- | --- |\n| Skillet (this recipe) | Medium high heat | 5 to 6 minutes per side, then 4 to 5 minutes in the sauce |\n| Air fryer | 400°F (200°C) | 12 to 14 minutes, turned halfway, then toss in the simmered sauce |\n| Oven | 400°F (200°C) | 20 to 25 minutes, then toss in the simmered sauce |\n\nWhichever way you cook it, the chicken is done at 165°F (74°C) in the thickest part. For the air fryer timings in detail see [air fryer boneless chicken thighs](/air-fryer-boneless-chicken-thighs/).\n\n## More easy chicken dinners")
body=body.rstrip()+"\n\nLike a sticky glaze? Try [chicken teriyaki](/chicken-teriyaki/), which uses the same quick pan method with soy, honey, mirin and ginger.\n"
save(p,fm,body); print("hgc ok")

# ---------- 3. New Year wishes ----------
p="sendwishes/content/new-year-wishes.md"; fm,body=load(p)
existing=set()
import glob
for f in glob.glob(B+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
def block(msgs):
    out=[]
    for m in msgs:
        assert m.lower() not in existing, m; existing.add(m.lower())
        out.append(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>')
    return "\n".join(out)
day=["Happy New Year's Day! Wishing you a slow morning, a good breakfast and a year that starts gently.",
"First day of 2027 and I'm already glad you're in it. Happy New Year!",
"New Year's Day plan: rest, snacks and good intentions. Hope yours is just as lovely.",
"Happy New Year! May today be the first page of your best chapter yet.",
"Wishing you a calm New Year's Day and a 2027 that keeps surprising you in good ways.",
"Day one of 365. Make it a kind one. Happy New Year!",
"Hope you're waking up to sunshine, leftovers and a great year ahead. Happy New Year's Day!"]
late=["Sorry this is late, but my wish isn't any smaller: happy New Year and a wonderful 2027 to you.",
"A belated Happy New Year! I hope 2027 has started well and only gets better.",
"Better late than never: wishing you health, happiness and plenty of good news this year.",
"I missed midnight, but I didn't forget you. Happy New Year, and here's to catching up soon.",
"Still sending New Year wishes in January because you deserve them. Have a brilliant 2027."]
n=45+len(day)+len(late)
fm["title"]=f"Happy New Year Wishes 2027: {n} Messages for Midnight and Jan 1"
fm["description"]=f"{n} Happy New Year 2027 wishes to copy: midnight texts, New Year's Day messages, belated wishes, lines for friends, family and your partner, funny and blessings."
fm["updated"]="2026-12-31"
fm["faq"].append({"q":"Is it too late to say Happy New Year?","a":"Most people are happy to hear it through the first week or two of January, and many say it until they first see someone in the new year. After mid-January, a short belated wish such as 'Happy (belated) New Year, hope 2027 is treating you well' still works."})
fm["faq"].append({"q":"What do you say on New Year's Day?","a":"Keep it relaxed and forward looking: wish the person a gentle start, a good first day and a great year ahead, for example: Happy New Year's Day, hope 2027 starts as nicely as you deserve."})
body=rep(body,"## How to make your New Year message personal",
"## Happy New Year's Day messages for January 1\n\n"+block(day)+"\n\n## Belated New Year wishes\n\n"+block(late)+"\n\n## How to make your New Year message personal")
body=body.rstrip()+"\n\nFor the first morning of the year, see our [good morning messages](/good-morning-messages/), and if someone shares big news over the holidays, try our [congratulations messages](/congratulations-messages/).\n"
assert len(re.findall('class="copy"',body))==n
save(p,fm,body); print("ny ok",n,len(fm["description"]),len(fm["title"]))
