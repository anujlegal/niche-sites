# Refreshes and reverse links for 2 Jan 2027.
import yaml, html
R="/home/claude/niche-sites/sites/"
def load(p):
    t=open(R+p).read(); _,fm,body=t.split("---",2); return yaml.safe_load(fm),body
def save(p,f,body):
    t="---\n"+yaml.safe_dump(f,sort_keys=False,allow_unicode=True,width=10000)+"---"+body
    assert "—" not in t and "–" not in t, p
    open(R+p,"w").write(t)
def rep(b,a,c):
    assert a in b, a[:60]; return b.replace(a,c)
def cp(m): return f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>'

# 1. Pizza Hut deals (menuprices). MenuXP deals post could not be re-fetched today, so deals stay as last checked (Dec 19, 2026);
# the holiday Triple Treat Box, reported through Dec 28, moves to an ended section.
p="menuprices/content/pizza-hut-deals.md"; f,b=load(p)
f["title"]="Pizza Hut Deals: $7 Deal Lover's Menu, $6.99 Box, Big Dinner Box"
f["description"]="Pizza Hut deals: the $7 Deal Lover's Menu, My Hut Box from $6.99 and Big Dinner Box from $19.99, which deal saves most, and which holiday deals have ended."
f["answer"]="Pizza Hut's main deals are the $7 Deal Lover's Menu (pick 2 or more items at $7 each), the My Hut Box from $6.99 and the Big Dinner Box from $19.99 (2 medium 1-topping pizzas, 5 breadsticks, 8 boneless wings), as listed on pizzahut.com when last checked on December 19, 2026. The holiday Triple Treat Box was reported through December 28. Prices vary by location."
f["faq"]=[q for q in f["faq"] if "Triple Treat" not in q["q"]]+[
 {"q":"Is the Pizza Hut Triple Treat Box still available?","a":"It was a holiday deal reported to run through December 28, 2026, so most stores no longer offer it. The Big Dinner Box, from $19.99, is the closest everyday deal: 2 medium 1-topping pizzas, 5 breadsticks and 8 boneless wings."},
 {"q":"Which Pizza Hut deal saves the most?","a":"It depends on the order. For one or two people, the pastas on the $7 Deal Lover's Menu save the most, up to $6.85 each compared with regular prices. For a family, the Big Dinner Box from $19.99 bundles 2 medium pizzas, breadsticks and wings in one price."},
 {"q":"Is Pizza Hut cheaper than Domino's?","a":"On deals they are close: both have a $6.99 to $7.99 entry deal. See our Domino's vs Pizza Hut and Pizza Hut vs Papa Johns comparisons for item-by-item prices."}]
f["updated"]="2027-01-02"
b=rep(b,"| Triple Treat Box (holiday) | 2 medium 1-topping pizzas, 5 breadsticks with marinara, 10 cinnamon sticks | from $21.99, reported through Dec 28, 2026 |\n","")
b=rep(b,"## Pizza Hut deals this month","## Pizza Hut deals right now")
b=rep(b,"## How much does the $7 Deal Lover's Menu save?","""## Deals that have ended

| Deal | What it was | Status |
| --- | --- | --- |
| Triple Treat Box (holiday) | 2 medium 1-topping pizzas, 5 breadsticks with marinara, 10 cinnamon sticks, from $21.99 | Reported through December 28, 2026 |

Pizza Hut often brings back the Triple Treat Box for the holidays, so look for it again late in 2027.

## How much does the $7 Deal Lover's Menu save?""")
b=b.rstrip()+"""

## Compare Pizza Hut with other pizza deals

Pizza Hut's deals sit close to its rivals. See [Domino's deals](/dominos-deals/), [Pizza Hut vs Papa Johns prices](/pizza-hut-vs-papa-johns-prices/) and [the cheapest pizza deals](/cheapest-pizza-deals/), or try [Cicis](/cicis-menu-prices/), where a large 1-topping pizza was $8.99 on the chain's own menu.
"""
save(p,f,b)

# 2. Galentine's Day messages (sendwishes): 8 new original messages (48 to 56), title, description, 2 FAQs, links.
p="sendwishes/content/galentines-day-messages.md"; f,b=load(p)
f["title"]="Galentine's Day Messages 2027: 56 Texts and Card Notes for Friends"
f["description"]="56 Galentine's Day messages for Saturday, Feb 13, 2027: short texts, funny lines, best friend notes, group chat messages and brunch or party invites."
f["faq"]=f["faq"]+[
 {"q":"What should I write in a Galentine's card?","a":"Start with Happy Galentine's Day, then name one reason you're grateful for her, such as always answering the phone or making you laugh on bad days. End with a plan to meet up."},
 {"q":"What can I send the girls' group chat on Galentine's Day?","a":"Something short and inclusive, like Happy Galentine's Day to the best group chat on earth, brunch Saturday? Since February 13, 2027 is a Saturday, it's easy to turn the message into a plan."}]
f["updated"]="2027-01-02"
new_short=["Happy Galentine's Day! Thanks for being my person.","You make ordinary days feel like a party. Happy Galentine's Day!","Cheers to us: still best friends, still terrible at replying on time.","Happy Galentine's Day to the friend who knows all my stories and loves me anyway."]
new_group=["Saturday is Galentine's Day. Who's in for pancakes and gossip?","Happy Galentine's Day, ladies! Thank you for every voice note, meme and pep talk this year.","Reminder: February 13 is for us. Snacks, a film and zero phone calls from anyone else.","To the group chat that keeps me sane: happy Galentine's Day. Love you all."]
b=rep(b,"<div class=\"copy\"><p>Sending you a hug, a heart and half my dessert.</p><button type=\"button\">Copy</button></div>\n",
      "<div class=\"copy\"><p>Sending you a hug, a heart and half my dessert.</p><button type=\"button\">Copy</button></div>\n"+"\n".join(cp(m) for m in new_short)+"\n")
i=b.index("## Galentine's Day group chat messages"); j=b.index("\n## ",i+5)
b=b[:j].rstrip()+"\n"+"\n".join(cp(m) for m in new_group)+"\n"+b[j:]
b=b.replace("48 Galentine","56 Galentine")
b=b.rstrip()+"\n\nPlanning the day? See [Valentine's Day dinner ideas](https://dinnerideas.click/valentines-day-dinner-ideas/) for an easy menu, [birthday wishes for best friend](/birthday-wishes-for-best-friend/) for her next big day, and [Valentine's Day messages for teachers](/valentines-day-messages-for-teachers/) if the kids need cards too.\n"
save(p,f,b)

# 3. Air fryer chicken parmesan (dinnerideas): title, description, 2 FAQs, links to new pages.
p="dinnerideas/content/air-fryer-chicken-parmesan.md"; f,b=load(p)
f["title"]="Air Fryer Chicken Parmesan: Crispy at 400°F in 30 Minutes"
f["description"]="Air fryer chicken parmesan: thin panko cutlets air fried at 400°F for 10 to 12 minutes, topped with marinara and mozzarella for 2 to 3 more. Crispy, not soggy."
f["faq"]=f["faq"]+[
 {"q":"Do you need to flip chicken parmesan in the air fryer?","a":"Yes, flip the cutlets once halfway through the first 10 to 12 minutes so both sides crisp, and spray any dry crumbs with oil. Don't flip after the sauce and cheese go on."},
 {"q":"How thick should the chicken be for air fryer chicken parmesan?","a":"About 1/2 inch (1.25 cm). Slice each breast in half horizontally or pound it evenly; thick breasts brown outside before the center reaches 165°F (74°C)."}]
f["updated"]="2027-01-02"
b=b.rstrip()+"\n\nWant a crust without the sauce? Try [garlic parmesan chicken](/garlic-parmesan-chicken/). Cooking for kids? The same crumb makes great [air fryer chicken nuggets](/air-fryer-chicken-nuggets/).\n"
save(p,f,b)

# Reverse links to the new pages (2 to 4 per new page)
def addlink(p,text):
    f,b=load(p)
    if text.split("](")[1].split(")")[0] in b: return
    b=b.rstrip()+"\n\n"+text+"\n"; save(p,f,b)
M="menuprices/content/"; W="sendwishes/content/"; D="dinnerideas/content/"
addlink(M+"jersey-mikes-menu-prices.md","Comparing sub shops? See [Primo Hoagies prices](/primo-hoagies-menu-prices/), where an Italian hoagie is $13.59 for the regular Primo size on the chain's own menu.")
addlink(M+"subway-menu-prices.md","For a bigger Italian-style hoagie, see [Primo Hoagies menu prices](/primo-hoagies-menu-prices/).")
addlink(M+"firehouse-subs-menu-prices.md","More sub shops: [Primo Hoagies menu prices](/primo-hoagies-menu-prices/).")
addlink(M+"little-caesars-menu-prices.md","Another budget pizza chain: [Cicis Pizza prices](/cicis-menu-prices/), with a large Create Your Own pizza at $8.99 on cicis.com.")
addlink(M+"cheapest-pizza-deals.md","New on the site: [Cicis Pizza menu prices](/cicis-menu-prices/), including value packs from $17.99.")
addlink(M+"mcdonalds-menu-prices.md","Choosing between chicken chains? See [McDonald's vs Chick-fil-A prices](/mcdonalds-vs-chick-fil-a-prices/).")
addlink(M+"chick-fil-a-menu-prices.md","Compare Chick-fil-A with [McDonald's](/mcdonalds-vs-chick-fil-a-prices/) and [KFC](/chick-fil-a-vs-kfc-prices/) item by item.")
addlink(M+"chick-fil-a-vs-popeyes-prices.md","More Chick-fil-A comparisons: [Chick-fil-A vs KFC prices](/chick-fil-a-vs-kfc-prices/) and [McDonald's vs Chick-fil-A prices](/mcdonalds-vs-chick-fil-a-prices/).")
addlink(M+"kfc-menu-prices.md","How does KFC compare with Chick-fil-A? See [Chick-fil-A vs KFC prices](/chick-fil-a-vs-kfc-prices/).")
addlink(M+"kfc-vs-popeyes-prices.md","Also compare [Chick-fil-A vs KFC prices](/chick-fil-a-vs-kfc-prices/).")
addlink(W+"valentines-day-messages-for-kids.md","Cards for the classroom: [Valentine's Day messages for teachers](/valentines-day-messages-for-teachers/).")
addlink(W+"thank-you-messages-for-teachers.md","For February 14, see [Valentine's Day messages for teachers](/valentines-day-messages-for-teachers/).")
addlink(W+"get-well-soon-messages.md","Writing to someone from work? See [get well soon messages for a coworker](/get-well-soon-messages-for-coworker/).")
addlink(W+"thank-you-messages-for-coworkers.md","Colleague off sick? Send one of these [get well soon messages for a coworker](/get-well-soon-messages-for-coworker/).")
addlink(D+"air-fryer-chicken-breast.md","For a cheesy crust, try [garlic parmesan chicken](/garlic-parmesan-chicken/) or kid-friendly [air fryer chicken nuggets](/air-fryer-chicken-nuggets/).")
addlink(D+"air-fryer-chicken-tenders.md","Prefer bite-size? Make [air fryer chicken nuggets](/air-fryer-chicken-nuggets/).")
addlink(D+"garlic-butter-chicken-bites.md","More quick chicken: [garlic parmesan chicken](/garlic-parmesan-chicken/).")
print("done")
