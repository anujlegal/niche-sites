# Refreshes and reverse links for 1 Jan 2027.
import yaml, html, re
R="/home/claude/niche-sites/sites/"
def load(p):
    t=open(R+p).read(); _,fm,body=t.split("---",2); return yaml.safe_load(fm),body
def save(p,f,body):
    t="---\n"+yaml.safe_dump(f,sort_keys=False,allow_unicode=True,width=10000)+"---"+body
    assert "—" not in t and "–" not in t, p
    open(R+p,"w").write(t)
def setup(f,**kw):
    # rebuild key order: put updated after date
    for k,v in kw.items(): f[k]=v
    return f

# 1. Burger King menu prices: re-checked with Burger King's online menu at 60 price groups, Dec 27, 2026
p="menuprices/content/burger-king-menu-prices.md"; f,b=load(p)
f["title"]="Burger King Menu Prices 2027: Whopper, Meals and $5 Duo"
f["description"]="Burger King menu prices from its own online menu: Whopper $5.29 to $8.19 (Dec 2026), Whopper meals, Whopper Jr., nuggets, the $5 Duo, $7 Trio and cheapest cities."
f["answer"]="A Whopper cost $5.29 to $8.19 on Burger King's own online menu at 60 US stores on December 27, 2026; in November a typical store charged $6.19 and $10.99 for a medium Whopper meal. The $5 Duo, $7 Trio and $3.98 Whopper on Wednesdays for Royal Perks members are the cheapest ways to order. Prices vary by location."
f["faq"]=[
 {"q":"How much is a Whopper at Burger King right now?","a":"$5.29 to $8.19 at the 60 stores checked on December 27, 2026, from Burger King's own online menu. In November the typical store charged $6.19, and San Jose, California was as high as $8.49."},
 {"q":"Where is a Whopper cheapest?","a":"In the November sample, Tulsa, Oklahoma ($5.29), then Shreveport, Louisiana and Raleigh, North Carolina ($5.59). San Jose, California was highest at $8.49."},
 {"q":"How much is a Whopper meal?","a":"Typically $9.99 small, $10.99 medium and $11.69 large. Across stores a medium runs $9.39 to $13.79."},
 {"q":"What is Whopper Wednesday?","a":"On Wednesdays, Royal Perks members can get a Whopper for $3.98 in the BK app at participating stores. It is not offered in Alaska, Hawaii or US territories."},
 {"q":"What is in Burger King's $5 Duo?","a":"Any 2 of: Whopper Jr., Bacon Cheeseburger, Original Chicken Sandwich, 8-piece Chicken Fries, medium fries, a medium soft drink or a large Freezee King. It was $5 at most stores checked in December 2026 and up to $6 at some; the $7 Trio gives you 3."},
 {"q":"How much are Burger King chicken nuggets?","a":"10 pieces were $3.99 to $4.99 at the 60 stores checked on December 27, 2026."}]
f["sources"]=[{"title":"MenuXP: Burger King specials, Burger King's online menu read for one store in each of 60 US price groups (updated Dec 27, 2026)","url":"https://www.menuxp.com/blog/burger-king-deals"}]+f["sources"]
f["updated"]="2027-01-01"
b=b.replace("Burger King stores set their own prices. These numbers come from Burger King's own online menu, read by MenuXP for one store in each of 60 US cities between August and November 16, 2026.",
"""Burger King stores set their own prices. These numbers come from Burger King's own online menu, read by MenuXP for one store in each of 60 US cities between August and November 16, 2026, and re-checked at 60 price groups on December 27, 2026 (latest prices in the first table).

## Latest prices (December 27, 2026)

| Item | Range at 60 stores |
| --- | --- |
| Whopper | $5.29 to $8.19 |
| Whopper Jr. | $2.89 to $4.79 |
| 10 pc Chicken Nuggets | $3.99 to $4.99 |
| Royal Crispy Wrap | $2.99 to $3.99 |
| $5 Duo (any 2 items) | $5 to $6 |
| $7 Trio (any 3 items) | $7 to $8 |
| Cinnamon Apple Pie | $0.99 to $2.79 |
| Chocolate Chip Cookie | $0.50 to $1.29 |

Holiday bundles were also on the menu: the Holiday Burger Bundle (2 Whopper Jr., 2 cheeseburgers, 2 medium fries) was $16.99 at all 55 stores that listed it. Every current offer: [Burger King deals](/burger-king-deals/).""",1)
assert "Latest prices (December 27" in b
b=b.rstrip()+"\n\nPizza instead? Compare [Pizza Hut vs Papa Johns prices](/pizza-hut-vs-papa-johns-prices/).\n"
save(p,f,b)

# 2. Birthday wishes for dad
p="sendwishes/content/birthday-wishes-for-dad.md"; f,b=load(p)
existing=set()
import glob,os
for fn in glob.glob(R+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(fn).read()): existing.add(html.unescape(m).strip().lower())
new=["Happy birthday, Dad. You fixed my bike, my homework and my heart more times than I can count. Thank you.",
"Happy birthday to the man who still calls to check I got home safe. I love you, Dad.",
"Dad, you make getting older look like an upgrade. Happy birthday!",
"Happy birthday from far away, Dad. I'm raising a cup of coffee to you and saving you a hug for next time.",
"Happy birthday to my dad and my favourite person to call for advice I'll pretend I didn't need.",
"Wishing you a year of good health, lazy weekends and your team winning. Happy birthday, Dad."]
for m in new: assert m.lower() not in existing, m
block="## More birthday wishes for dad\n\n"+"\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in new)+"\n\n"
b=b.replace("## Tips for writing a birthday message for dad",block+"## Tips for writing a birthday message for dad",1)
n=len(re.findall(r'class="copy"',b)); assert n==56,n
f["title"]=f"Birthday Wishes for Dad: {n} Heartfelt and Funny Messages"
f["description"]=f"{n} birthday wishes for dad: short card lines, funny dad jokes, heartfelt thank-yous, wishes from a son or daughter, from far away and for a 60th or 70th."
f["faq"].append({"q":"How do I wish my dad happy birthday if I live far away?","a":"Call or video call on the day, and post a card a week ahead so it arrives in time. A short voice note or a photo from the grandkids makes a long-distance message feel closer."})
f["faq"].append({"q":"What can I write in a birthday card for my stepdad?","a":"Thank him for choosing to be there: Happy birthday to the man who didn't have to be my dad but chose to be anyway. Keep it warm and specific to what he does for you."})
f["updated"]="2027-01-01"
b=b.rstrip()+"\n\nFor other days of the year: [Valentine's Day messages for dad](/valentines-day-messages-for-dad/) and [birthday wishes for grandma](/birthday-wishes-for-grandma/). Celebrating your parents together? Try [anniversary wishes for parents](/anniversary-wishes-for-parents/).\n"
save(p,f,b)

# 3. Air fryer chicken drumsticks
p="dinnerideas/content/air-fryer-chicken-drumsticks.md"; f,b=load(p)
f["title"]="Air Fryer Chicken Drumsticks: 400°F for 22 to 26 Minutes"
f["description"]="Air fryer chicken drumsticks at 400°F (200°C) for 22 to 26 minutes, turned once: crispy skin, a garlic paprika rub, times by size, frozen drumsticks and a honey glaze."
f["faq"]+= [
 {"q":"Do I need to preheat the air fryer for drumsticks?","a":"It helps but isn't essential. Preheating for 3 to 5 minutes starts the skin crisping straight away; if you skip it, add 2 to 3 minutes to the cook time and check the temperature."},
 {"q":"Can I cook potatoes with drumsticks in the air fryer?","a":"Yes. Give halved baby potatoes a 10 minute head start at 400°F (200°C), then lay the drumsticks on top for 22 to 26 minutes, the same method as our chicken thighs and potatoes recipe."},
 {"q":"Why aren't my air fryer drumsticks crispy?","a":"Usually the skin was wet or the basket was crowded. Pat them very dry, leave space between pieces, and try a teaspoon of cornstarch in the rub."}]
f["updated"]="2027-01-01"
b=b.rstrip()+"\n\nMake it a one-basket dinner with [air fryer chicken thighs and potatoes](/air-fryer-chicken-thighs-and-potatoes/), or try the sticky [air fryer honey garlic chicken bites](/air-fryer-honey-garlic-chicken-bites/).\n"
save(p,f,b)

# Reverse links to the new pages (each new page gets links from 2+ related pages)
LINKS={
"menuprices/content/papa-johns-menu-prices.md":"Papa Johns or Pizza Hut? See [Pizza Hut vs Papa Johns prices](/pizza-hut-vs-papa-johns-prices/). West Coast option: [Round Table Pizza menu prices](/round-table-pizza-menu-prices/).",
"menuprices/content/pizza-hut-menu-prices.md":"Compare with Papa Johns in [Pizza Hut vs Papa Johns prices](/pizza-hut-vs-papa-johns-prices/).",
"menuprices/content/dominos-vs-pizza-hut-prices.md":"Third option: [Pizza Hut vs Papa Johns prices](/pizza-hut-vs-papa-johns-prices/).",
"menuprices/content/cheapest-pizza-deals.md":"On the West Coast? Round Table's $29.99 large 1-topping bundle is in [Round Table Pizza menu prices](/round-table-pizza-menu-prices/).",
"menuprices/content/mod-pizza-menu-prices.md":"Another West Coast pizza chain: [Round Table Pizza menu prices](/round-table-pizza-menu-prices/).",
"menuprices/content/burger-king-vs-mcdonalds-prices.md":"This week's Burger King offers, from the $5 Duo to Whopper Wednesday: [Burger King deals](/burger-king-deals/).",
"menuprices/content/wendys-vs-burger-king-prices.md":"Every current Burger King offer: [Burger King deals](/burger-king-deals/).",
"menuprices/content/fast-food-deals-this-week.md":"More detail on each chain: [Burger King deals](/burger-king-deals/).",
"menuprices/content/kfc-menu-prices.md":"Comparing Southern chicken chains? See [KFC vs Bojangles prices](/kfc-vs-bojangles-prices/).",
"menuprices/content/bojangles-menu-prices.md":"How Bojangles stacks up against KFC: [KFC vs Bojangles prices](/kfc-vs-bojangles-prices/).",
"menuprices/content/popeyes-vs-bojangles-prices.md":"Bojangles against KFC: [KFC vs Bojangles prices](/kfc-vs-bojangles-prices/).",
"menuprices/content/kfc-deals.md":"KFC or Bojangles? Compare in [KFC vs Bojangles prices](/kfc-vs-bojangles-prices/).",
"sendwishes/content/valentines-day-messages-for-mom.md":"Writing one for your father too? See [Valentine's Day messages for dad](/valentines-day-messages-for-dad/).",
"sendwishes/content/valentines-day-messages-for-kids.md":"Cards from the kids to their father: [Valentine's Day messages for dad](/valentines-day-messages-for-dad/).",
"sendwishes/content/valentines-day-messages.md":"For a father: [Valentine's Day messages for dad](/valentines-day-messages-for-dad/).",
"sendwishes/content/birthday-wishes-for-mom.md":"For the grandmother of the family: [birthday wishes for grandma](/birthday-wishes-for-grandma/).",
"sendwishes/content/anniversary-wishes-for-parents.md":"For a grandparent's big day: [birthday wishes for grandma](/birthday-wishes-for-grandma/).",
"dinnerideas/content/honey-garlic-chicken.md":"Bite-size and air fried: [air fryer honey garlic chicken bites](/air-fryer-honey-garlic-chicken-bites/).",
"dinnerideas/content/honey-garlic-chicken-breast.md":"Prefer bites? Try [air fryer honey garlic chicken bites](/air-fryer-honey-garlic-chicken-bites/).",
"dinnerideas/content/garlic-butter-chicken-bites.md":"Sweet and sticky version: [air fryer honey garlic chicken bites](/air-fryer-honey-garlic-chicken-bites/).",
"dinnerideas/content/air-fryer-chicken-thighs.md":"Whole dinner in one basket: [air fryer chicken thighs and potatoes](/air-fryer-chicken-thighs-and-potatoes/).",
"dinnerideas/content/air-fryer-boneless-chicken-thighs.md":"Add potatoes for a full meal: [air fryer chicken thighs and potatoes](/air-fryer-chicken-thighs-and-potatoes/). Or glaze them: [air fryer honey garlic chicken bites](/air-fryer-honey-garlic-chicken-bites/).",
"dinnerideas/content/air-fryer-chicken-legs.md":"One-basket dinner: [air fryer chicken thighs and potatoes](/air-fryer-chicken-thighs-and-potatoes/).",
}
for p,line in LINKS.items():
    t=open(R+p).read()
    href=re.findall(r"\]\((/[^)]+)\)",line)
    if all(h in t for h in href): continue
    open(R+p,"w").write(t.rstrip()+"\n\n"+line+"\n"); print("linked",p)
