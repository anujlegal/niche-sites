import yaml,re,html,glob,os
B="/home/claude/niche-sites/sites/"
def edit(path,fm_fn,body_fn,upd=True):
    s=open(path).read(); m=re.match(r'^---\n(.*?)\n---\n(.*)$',s,re.S)
    fm=yaml.safe_load(m.group(1)); body=m.group(2)
    fm_fn(fm); body=body_fn(body)
    if upd: fm["updated"]="2026-12-27"
    out="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n"+body
    assert "\u2014" not in out and "\u2013" not in out
    open(path,"w").write(out); print(path.split("/")[-1],len(fm["title"]),len(fm["description"]),len(str(fm.get("answer","")).split()))
def rep(b,old,new):
    assert old in b,old[:80]; return b.replace(old,new,1)

# ===== 1. In-N-Out =====
def f1(fm):
    fm["title"]="In-N-Out Prices 2026: Double-Double Cost, Combos and Fries"
    fm["description"]="How much is In-N-Out? Double-Double about $6 to $6.50, cheeseburger $4.40, fries $2.40 and shakes $3.20 in 2026, with combos, calories and Protein Style."
    fm["answer"]="In 2026 an In-N-Out Double-Double costs about $6 to $6.50 depending on the location, a cheeseburger about $4.40, a hamburger about $3.85, fries about $2.40 and a shake about $3.20, based on reported menu checks. A Double-Double combo with fries and a drink is usually just over $10 in California, where prices are highest."
    fm["faq"]+= [
     {"q":"Does In-N-Out post its prices online?","a":"No. In-N-Out's website lists the menu and nutrition but no prices, and each restaurant's menu board can differ, so the prices here come from reported menu checks in 2026 and are a guide only."},
     {"q":"What are the In-N-Out combos?","a":"Combo #1 is the Double-Double, Combo #2 the Cheeseburger and Combo #3 the Hamburger, each with fries and a drink. A combo usually costs a few dollars more than the burger alone."},
     {"q":"Is In-N-Out cheaper than Five Guys?","a":"Yes, by a wide margin. An In-N-Out Double-Double is about $6 to $6.50, while a Five Guys hamburger costs about $10.99 and a Little Cheeseburger about $9.39 (November 2026 Drive Thru Index). See our Five Guys menu prices for the details."}]
    fm["sources"].append({"title":"MenuXP: In-N-Out Burger menu, items and calories (Dec 2026; no prices listed)","url":"https://www.menuxp.com/in-n-out-burger-menu"})
def b1(b):
    b=rep(b,"$6.00–6.50","$6.00 to $6.50"); b=rep(b,"590–610","590 to 610")
    b=rep(b,"Prices are from a restaurant menu photographed in April 2026 and a 2026 Tasting Table price check. California restaurants usually charge more.",
      "Prices are from a restaurant menu photographed in April 2026 and a 2026 Tasting Table price check. We looked again on December 27, 2026: In-N-Out still posts no prices online, so these remain the latest reported figures. California restaurants usually charge more.\n\n## In-N-Out combos\n\n| Combo | What you get |\n| --- | --- |\n| Combo #1 | Double-Double, fries and a drink |\n| Combo #2 | Cheeseburger, fries and a drink |\n| Combo #3 | Hamburger, fries and a drink |\n\nOrder the burger, fries and drink separately and you pay about the same, so a combo is mainly a quicker way to order.")
    b=b.rstrip()+"\n\n## How In-N-Out compares\n\nIn-N-Out is one of the cheapest burger chains for what you get. Compare [Five Guys menu prices](/five-guys-menu-prices/), [Whataburger menu prices](/whataburger-menu-prices/) and [Shake Shack menu prices](/shake-shack-menu-prices/), or see the national giants in [Burger King vs McDonald's prices](/burger-king-vs-mcdonalds-prices/).\n"
    return b
edit(B+"menuprices/content/in-n-out-menu-prices.md",f1,b1)

# ===== 2. Lemon pepper chicken =====
def f2(fm):
    fm["title"]="Lemon Pepper Chicken: Juicy 25-Minute Skillet Recipe"
    fm["description"]="Easy lemon pepper chicken in 25 minutes: thin chicken cutlets seared with lemon zest and cracked pepper in a butter pan sauce, plus air fryer and oven versions."
    fm["faq"].insert(3,{"q":"Can I make lemon pepper chicken in the air fryer?","a":"Yes. Season the cutlets the same way, spray lightly with oil and air fry at 380°F (195°C) for 10 to 12 minutes, flipping halfway, until they reach 165°F (74°C). Make the butter and lemon sauce in a small pan while they cook."})
    fm["faq"].insert(4,{"q":"How do I bake lemon pepper chicken?","a":"Bake the seasoned cutlets on an oiled sheet pan at 425°F (220°C) for 15 to 18 minutes, until they reach 165°F (74°C), then spoon over the warm butter, lemon juice and broth."})
    fm["faq"].insert(5,{"q":"What goes well with lemon pepper chicken?","a":"Rice, buttered pasta or roasted potatoes soak up the sauce. Add green beans, asparagus or a simple salad to finish the plate."})
def b2(b):
    return b.rstrip()+"\n\nMore 30-minute chicken: [chicken stir fry](/chicken-stir-fry/) with vegetables, or the oven-free [air fryer whole chicken](/air-fryer-whole-chicken/) for a Sunday roast.\n"
edit(B+"dinnerideas/content/lemon-pepper-chicken.md",f2,b2)

# ===== 3. Funny birthday wishes for friends =====
existing=set()
for f in glob.glob(B+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
NEW=["Happy birthday! I checked, and you're still younger than your playlist.",
"Happy birthday to the friend who says 'five minutes away' while still in the shower.",
"Another year older, and you still can't fold a fitted sheet. Some things never change. Happy birthday!",
"Happy birthday! Your gift is in the mail. The mail is me. I'm bringing snacks.",
"Happy birthday. I'd say act your age, but I don't want you to start being boring now.",
"Happy birthday to the group chat's chief photo critic. Yes, we'll retake it.",
"Happy birthday! May your phone stay at 100 percent and your inbox stay at zero.",
"Happy birthday. Science says people who have more birthdays live longer. Keep it up.",
"Happy birthday to someone who still claps when the plane lands. Never change.",
"Happy birthday! Let's eat cake and pretend it counts as a vegetable because of the strawberries.",
"Happy birthday. I'm not saying you're old, but your candles just set off my smoke alarm from across town.",
"Happy birthday to the friend who's always 'just looking' and somehow leaves with three bags."]
for m in NEW: assert m.lower() not in existing,m
assert len(set(NEW))==len(NEW)
def f3(fm):
    fm["title"]="Funny Birthday Wishes for Friends: 52 Messages That Actually Land"
    fm["description"]="52 funny birthday wishes for friends: short jokes, sarcastic texts, best friend roasts and lines for turning 21, 30, 40 and 50. Copy, paste and make them laugh."
    fm["answer"]="The best funny birthday wish teases your friend gently and then says something kind, for example: Happy birthday to someone who is aging like fine wine, mostly by getting more expensive to take out. Love you, friend. Joke only about things they already laugh at, keep it short, and add their name or an inside joke to make it personal."
    fm["faq"]+= [
     {"q":"What is a short funny birthday text?","a":"Try: Happy birthday! This message is your gift. You are welcome. Or: Happy birthday, I checked, and you're still younger than your playlist."},
     {"q":"Can I send a funny birthday message to a friend I don't know well?","a":"Yes, but keep it light and universal, such as cake, candles or getting older. Save roasts and inside jokes for close friends who know you are teasing."},
     {"q":"Should I add a gift or card to a funny message?","a":"A funny card or a small treat goes well with a joke. Write the funny line first and a short warm sentence underneath so it reads as a real birthday wish."}]
def b3(b):
    sec="\n## More funny birthday wishes for friends\n\n"+"\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in NEW)+"\n\nWant something softer for your closest friend? See [birthday wishes for best friend](/birthday-wishes-for-best-friend/). More for family: [birthday wishes for sister](/birthday-wishes-for-sister/) and [birthday wishes for brother](/birthday-wishes-for-brother/). After the party, send one of our [good night messages](/good-night-messages/).\n\n"
    return rep(b,'<script src="/copy.js" defer></script>',sec+'<script src="/copy.js" defer></script>')
edit(B+"sendwishes/content/funny-birthday-wishes-for-friends.md",f3,b3)

# ===== reverse links (no updated: change) =====
def app(path,line):
    s=open(path).read()
    if '<script src="/copy.js" defer></script>' in s:
        s=s.replace('<script src="/copy.js" defer></script>',line+'\n\n<script src="/copy.js" defer></script>',1)
    else: s=s.rstrip()+"\n\n"+line+"\n"
    assert "\u2014" not in s; open(path,"w").write(s); print("link",path.split("/")[-1])
M=B+"menuprices/content/"; S=B+"sendwishes/content/"; D=B+"dinnerideas/content/"
app(M+"raising-canes-menu-prices.md","Another tenders chain: [Slim Chickens menu prices](/slim-chickens-menu-prices/), with 3 tenders for $5.99 at its Arkansas home store.")
app(M+"wingstop-menu-prices.md","Wings and tenders elsewhere: [Slim Chickens menu prices](/slim-chickens-menu-prices/).")
app(M+"taco-bell-menu-prices.md","Taco Bell against a regional rival: [Taco John's vs Taco Bell prices](/taco-johns-vs-taco-bell-prices/) and [Taco John's menu prices](/taco-johns-menu-prices/).")
app(M+"del-taco-menu-prices.md","Another taco chain: [Taco John's menu prices](/taco-johns-menu-prices/), famous for Potato Oles.")
app(M+"taco-bell-vs-chipotle-prices.md","Comparing with a cheaper rival instead? See [Taco John's vs Taco Bell prices](/taco-johns-vs-taco-bell-prices/).")
app(M+"taco-bell-deals.md","How Taco Bell's prices compare with Taco John's Taco Tuesday and six-packs: [Taco John's vs Taco Bell prices](/taco-johns-vs-taco-bell-prices/).")
app(M+"kfc-menu-prices.md","Every current offer in one place, from $3.49 Go Buckets to the 20% off Rewards deal: [KFC deals](/kfc-deals/).")
app(M+"kfc-bucket-of-the-day.md","More KFC offers, including Box Feasts and the $5 tenders combo: [KFC deals](/kfc-deals/).")
app(M+"fast-food-deals-this-week.md","Chain by chain: [KFC deals](/kfc-deals/), [Popeyes deals](/popeyes-deals/), [Taco Bell deals](/taco-bell-deals/) and [Wendy's deals](/wendys-deals/).")
app(M+"kfc-vs-popeyes-prices.md","This month's KFC offers: [KFC deals](/kfc-deals/).")
app(S+"good-morning-messages.md","End the day with one of our [good night messages](/good-night-messages/).")
app(S+"valentines-day-messages-for-girlfriend.md","For every other night of the year: [good night messages](/good-night-messages/).")
app(S+"birthday-wishes-for-sister.md","For the friend who feels like a sister: [birthday wishes for best friend](/birthday-wishes-for-best-friend/).")
app(D+"air-fryer-chicken-legs.md","Cooking for more people? Roast a [whole chicken in the air fryer](/air-fryer-whole-chicken/) in about an hour.")
app(D+"air-fryer-chicken-thighs.md","Feeding a family? Try an [air fryer whole chicken](/air-fryer-whole-chicken/).")
app(D+"beef-stir-fry.md","Prefer chicken? Make our [chicken stir fry](/chicken-stir-fry/) in 30 minutes.")
app(D+"chicken-fried-rice.md","Another quick wok dinner: [chicken stir fry](/chicken-stir-fry/) with broccoli, peppers and snap peas.")
