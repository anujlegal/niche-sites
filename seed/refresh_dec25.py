import yaml,re
def edit(path,fm_fn,body_fn):
    s=open(path).read(); m=re.match(r'^---\n(.*?)\n---\n(.*)$',s,re.S)
    fm=yaml.safe_load(m.group(1)); body=m.group(2)
    fm_fn(fm); body=body_fn(body); fm["updated"]="2026-12-25"
    out="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n"+body
    assert "—" not in out and "–" not in out
    open(path,"w").write(out); print(path,len(fm["title"]),len(fm["description"]))
B="/home/claude/niche-sites/sites/"

# Domino's menu prices
def f1(fm):
    fm["title"]="Domino's Menu Prices 2026: Pizza by Size, Wings and December Deals"
    fm["description"]="Domino's menu prices by size from its own store menus, plus December 2026 deals: $6.99 Mix and Match, $7.99 carryout and $9.99 medium specialty pizzas."
    fm["answer"]="A large hand-tossed cheese pizza at Domino's cost $15.99 to $16.99 and a large specialty pizza $19.99 to $25.99 at stores in New York, Houston and Los Angeles in October 2026. Most people pay less with deals: in December 2026 dominos.com listed $7.99 carryout large 1-topping pizzas and $9.99 medium specialty pizzas (2 or more). Prices vary by store."
    fm["faq"]+= [{"q":"What are Domino's deals right now?","a":"On December 19, 2026 dominos.com/deals listed the $6.99 Mix and Match (2 or more items), $7.99 Weeklong Carryout, $9.99 medium specialty pizzas (2 or more), the $19.99 Perfect Combo and a $5.99 Domino intro offer. Some stores charge more."},
     {"q":"What is the Domino?","a":"A personal Detroit-style pizza with a Parmesan crust that Domino's launched nationwide on August 31, 2026. A build-your-own Domino was $7.99 at every store that sold it, and it is part of the $6.99 Mix and Match and $7.99 carryout deals."},
     {"q":"Is carryout cheaper than delivery at Domino's?","a":"Usually. The $7.99 Weeklong Carryout deal is carryout only, and carryout avoids the delivery fee and driver tip."}]
    fm["sources"]+= [{"title":"MenuXP: Domino's deals today, read from dominos.com/deals (Dec 19, 2026) with prices from 59 stores","url":"https://www.menuxp.com/blog/dominos-deals"},{"title":"Domino's investor relations: Domino launch (Aug 2026)","url":"https://ir.dominos.com/node/24841"}]
def b1(b):
    old="Coupons change often and each has its own conditions, so check your store's coupon page before ordering."
    assert old in b
    new=old+"""

## Domino's deals in December 2026

These national deals were on dominos.com/deals on December 19, 2026. Some stores charge more.

| Deal | Price |
| --- | --- |
| Mix and Match, 2 or more eligible items | $6.99 each |
| Weeklong Carryout: large 1-topping pizza, 8-pc wings or boneless chicken, or a 3-topping Domino | $7.99 each, carryout only |
| Medium specialty pizzas, 2 or more | $9.99 each |
| Perfect Combo: 2 medium 1-topping pizzas and 2 orders of 16-pc Bread Bites | $19.99 |
| Domino personal pizza with one topping (intro offer, ask for it) | $5.99 |

Full details, savings and which items cost the same at every store are on our [Domino's deals](/dominos-deals/) page."""
    b=b.replace(old,new)
    b=b.replace("Related: [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/), [Pizza Hut menu prices](/pizza-hut-menu-prices/) and [fast food deals this week](/fast-food-deals-this-week/).",
      "Related: [Domino's deals](/dominos-deals/), [Domino's vs Pizza Hut prices](/dominos-vs-pizza-hut-prices/), [Pizza Hut deals](/pizza-hut-deals/), [Little Caesars menu prices](/little-caesars-menu-prices/) and [fast food deals this week](/fast-food-deals-this-week/).")
    assert "/dominos-deals/" in b
    return b
edit(B+"menuprices/content/dominos-menu-prices.md",f1,b1)

# Valentine's Day messages
def f2(fm):
    fm["title"]="Valentine's Day Messages 2027: 48 Short, Sweet and Funny Lines"
    fm["description"]="48 Valentine's Day messages for 2027 (Sunday, Feb 14): short card lines, romantic notes for him or her, funny texts, long distance, friends and coworkers."
    fm["faq"]+= [{"q":"What day is Valentine's Day 2027?","a":"Sunday, February 14, 2027. With a weekend date, offices and schools will mostly swap cards on Friday, February 12, and restaurants get busy on Saturday the 13th as well."},
     {"q":"What do you write in a Valentine's card for a friend or coworker?","a":"Keep it warm and clearly platonic: thank them for something and wish them a lovely day. Our pages of Galentine's Day messages and Valentine's messages for coworkers have lines that won't be misread."}]
def b2(b):
    b=b.rstrip()+"""

## Find the right Valentine's message

- For your partner: [husband](/valentines-day-messages-for-husband/), [wife](/valentines-day-messages-for-wife/), [boyfriend](/valentines-day-messages-for-boyfriend/) or [girlfriend](/valentines-day-messages-for-girlfriend/).
- For friends: [Galentine's Day messages](/galentines-day-messages/).
- For work: [Valentine's Day messages for coworkers](/valentines-day-messages-for-coworkers/), friendly and work-safe.
- Planning the evening too? See [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/) on our sister site.
"""
    return b
edit(B+"sendwishes/content/valentines-day-messages.md",f2,b2)

# Air fryer pork chops
def f3(fm):
    fm["title"]="Air Fryer Pork Chops: Juicy in 12 Minutes at 400°F (No Breading)"
    fm["description"]="Juicy air fryer pork chops with no breading: 1-inch boneless chops at 400°F for 10 to 12 minutes, a time chart by thickness, glaze ideas and the safe temp."
    fm["faq"]+= [{"q":"Can I glaze air fryer pork chops?","a":"Yes, but add sticky glazes like honey garlic only at the end, after the chops reach 145°F (63°C), or the sugar burns in the air fryer. Our honey garlic pork chops recipe has a 2-minute glaze you can spoon over."},
     {"q":"Why are my air fryer pork chops dry?","a":"Usually they were thin or cooked past 145°F. Choose chops about 1 inch thick, start checking 2 minutes early and rest them for 3 minutes before cutting."}]
def b3(b):
    old="Try [air fryer chicken breast](/air-fryer-chicken-breast/), [air fryer chicken thighs](/air-fryer-chicken-thighs/) or [air fryer salmon bites](/air-fryer-salmon-bites/)."
    assert old in b
    return b.replace(old,"Want a sticky glaze? Make [honey garlic pork chops](/honey-garlic-pork-chops/), ready in 25 minutes.\n\nTry [air fryer chicken breast](/air-fryer-chicken-breast/), [air fryer frozen chicken breast](/air-fryer-frozen-chicken-breast/), [air fryer meatballs](/air-fryer-meatballs/), [air fryer chicken thighs](/air-fryer-chicken-thighs/) or [air fryer salmon bites](/air-fryer-salmon-bites/).")
edit(B+"dinnerideas/content/air-fryer-pork-chops.md",f3,b3)
