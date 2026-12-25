import yaml,re,html,glob,datetime
assert datetime.date(2027,1,1).strftime("%A")=="Friday"
B="/home/claude/niche-sites/sites/"
def edit(path,fm_fn,body_fn,upd=True):
    s=open(path).read(); m=re.match(r'^---\n(.*?)\n---\n(.*)$',s,re.S)
    fm=yaml.safe_load(m.group(1)); body=m.group(2)
    fm_fn(fm); body=body_fn(body)
    if upd: fm["updated"]="2026-12-26"
    out="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n"+body
    assert "\u2014" not in out and "\u2013" not in out
    open(path,"w").write(out); print(path.split("/")[-1],len(fm["title"]),len(fm["description"]),len(str(fm.get("answer","")).split()))
def rep(b,old,new):
    assert old in b,old[:80]; return b.replace(old,new,1)
noop=lambda x:x

# ===== 1. fast food deals this week =====
def f1(fm):
    fm["title"]="Fast Food Deals This Week: Dec 26 to Jan 1, 2027 (Updated)"
    fm["description"]="Fast food deals this week (Dec 26, 2026 to Jan 1, 2027): Popeyes 12 for $12, Taco Bell $5 Luxe Box, Wendy's $7.99 combo, KFC $10 buckets and more."
    fm["answer"]="The best fast food deals this week (Dec 26, 2026 to Jan 1, 2027) are Popeyes' 12 wings or tenders for $12 online, McDonald's $5 McChicken Meal Deal, Wendy's $7.99 Dave's Single Combo, Taco Bell's $5 Classic Luxe Box, KFC's weekday $10 Bucket of the Day and Pizza Hut's $7 Deal Lover's Menu. Hours may be shorter on January 1. Prices vary by location."
    faq=[x for x in fm["faq"] if not x["q"].startswith("Are fast food restaurants open on Christmas")]
    faq.insert(3,{"q":"Are fast food restaurants open on New Year's Day?","a":"Most big chains open on January 1, 2027, but each restaurant sets its own holiday hours and some open late or close early. Check your store's hours in the chain's app before you go."})
    faq.insert(4,{"q":"What fast food deals end this week?","a":"Church's Texas 3 pc Feast and Shake Shack's Sunday Chicken Shack offer were reported to end on December 27, and Pizza Hut's Triple Treat Box on December 28. Popeyes' free Monday wings for Rewards members run through January 4, 2027, and Wendy's $2 off Biggie Bag delivery through January 3."})
    fm["faq"]=faq
    fm["sources"]=[s for s in fm["sources"] if "qz.com" not in s["url"]]
    fm["sources"]+=[{"title":"MenuXP: Popeyes deals, offers checked on popeyes.com (updated Dec 19, 2026)","url":"https://www.menuxp.com/blog/popeyes-deals"},
                    {"title":"Taco Bell newsroom: Luxe Value Menu changes from January 7, 2027 (Dec 21, 2026)","url":"https://www.tacobell.com/newsroom/luxe-value-menu-experiences"}]
def b1(b):
    b=rep(b,"These are the fast food deals running in the week of December 24 to 30, 2026, refreshed on Christmas Eve. Many restaurants close or shorten hours on December 25, so check your store's hours in its app.",
      "These are the fast food deals running in the week of December 26, 2026 to January 1, 2027, refreshed on December 26. Some restaurants keep shorter hours on New Year's Eve and New Year's Day, so check your store's hours in its app.")
    b=rep(b,"| Wendy's | Dave's Double Combo | $9.99 | Confirmed, from Dec 17 |",
      "| Popeyes | 12 wings or 12 tenders, online and app | $12 | Confirmed on popeyes.com Dec 19 |\n| Wendy's | Dave's Single Combo | $7.99 | Confirmed on wendys.com Dec 19 |\n| Wendy's | Dave's Double Combo | $9.99 | Confirmed, from Dec 17 |")
    b=rep(b,"| Taco Bell | Luxe Value Menu | $1.19 to $2.99 | Confirmed |","| Taco Bell | Luxe Value Menu (new lineup Jan 7, $1.29 to $2.99) | $1.19 to $2.99 | Confirmed |")
    b=rep(b,"| Church's | Texas 3 pc Feast | $4.49 | Reported, through Dec 27 |","| Church's | Texas 3 pc Feast | $4.49 | Reported, last day Dec 27 |")
    b=rep(b,"- **$7.99 Dave's Single Combo:** launched October 19, 2026. Wendy's mentioned it again in its December release, so ask at your restaurant if it is still on.",
      "- **$7.99 Dave's Single Combo:** a Dave's Single, small fries and a small soft drink, still on Wendy's home page on December 19, 2026.\n- **Biggie deals:** Biggie Bites 2 for $4, the 4 for $6 Biggie Bag and the $8 Biggie Bundle, up to $2 more in pricier areas. The app takes $2 off a Biggie Bag on delivery through January 3, 2027.")
    b=rep(b,"See every Wendy's price on our [Wendy's menu prices](/wendys-menu-prices/) page.","All offers and store prices: [Wendy's deals](/wendys-deals/). Regular prices: [Wendy's menu prices](/wendys-menu-prices/).")
    b=rep(b,"- **7 Days of Deals ends today (Dec 24):** Royal Perks members can get two cookies for $1 in the BK app or on bk.com.\n","")
    b=rep(b,"- **$5 Faves:** Honey Chicken Biscuit, 3-piece tenders, 2-piece chicken with a biscuit, or 2 regular sides (listed on popeyes.com in December 2026).\n- **Wing Mondays (reported):** Popeyes Rewards members get 6 free wings with a $10+ order on Mondays through January 4, 2027.",
      "- **12 for $12 (confirmed):** 12 wings or 12 tenders in Classic, Spicy or Blackened, online and in the app, for a limited time.\n- **$5 Faves:** 3-piece tenders, 2-piece chicken with a biscuit, or 2 regular sides (popeyes.com, December 19, 2026).\n- **Wing Mondays (confirmed):** Popeyes Rewards members get 6 free wings with a $10+ app or website order on Mondays, December 28 and January 4 are the last two.\n\nEvery offer and tender price: [Popeyes deals](/popeyes-deals/) and [Popeyes tenders price](/popeyes-tenders-price/).")
    b=rep(b,"- **Luxe Value Menu (confirmed):** ten items at $3 or less, from the Cheesy Roll Up at $1.19 to the Avocado Ranch Chicken Stacker at $2.99, at participating locations.",
      "- **Luxe Value Menu (confirmed):** ten items at $3 or less at participating locations. Taco Bell announced a new lineup from January 7, 2027, from the $1.29 Cheesy Roll-Up to $2.99, with a new $1.79 Crunchwrap Dipper, $1.99 Chicken Crunchadilla and $2.29 Crispy Chicken Rollup.\n- **Nacho Fries are permanent** from December 10, 2026, per Taco Bell. All Taco Bell offers and store price ranges: [Taco Bell deals](/taco-bell-deals/).")
    b=rep(b,"- **Panda Express:** a $10 bonus card with $50 or more in gift cards through December 26, 2026 (last chance), valid January 1 to 31, 2027.\n","")
    return b
edit(B+"menuprices/content/fast-food-deals-this-week.md",f1,b1)

# ===== 2. New Year wishes for friends =====
existing=set()
for f in glob.glob(B+"sendwishes/content/*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>',open(f).read()): existing.add(html.unescape(m).strip().lower())
NEW={"New Year wishes for friends after a hard year":[
"This year asked a lot of you, and you showed up anyway. I hope 2027 is kinder. Happy New Year, my friend.",
"Here's to closing a tough chapter and starting a gentler one. I'm proud of you. Happy New Year.",
"You made it through, and I got to watch how strong you are. Wishing you an easier, brighter 2027.",
"New year, fresh start, same friend in your corner. Happy New Year.",
"May 2027 bring you rest, good news and a reason to smile every single day.",
"I can't promise next year will be easy, but I promise you won't face it alone. Happy New Year."],
"Happy New Year 2027 texts to send at midnight":[
"It's 2027! First text of the year goes to you. Happy New Year!",
"Midnight check-in: still my favourite person to celebrate with. Happy New Year!",
"Happy New Year! Same plan as last year: more trips, more laughs, fewer early nights.",
"New Year, who dis? Just kidding. Happy 2027, my friend!",
"Twelve new months, and I already know you'll be in the best stories. Happy New Year!",
"Happy New Year from the couch to wherever you're partying. Call me tomorrow!"]}
def f2(fm):
    n=43+sum(len(v) for v in NEW.values())
    fm["title"]=f"New Year Wishes for Friends 2027: {n} Messages to Send"
    fm["description"]=f"{n} New Year wishes for friends for 2027: heartfelt lines for your best friend, midnight texts, funny wishes, words after a hard year and friends far away."
    fm["faq"]+=[{"q":"When is New Year's Day 2027?","a":"Friday, January 1, 2027, so New Year's Eve falls on a Thursday night. Midnight messages to friends abroad can go out hours earlier or later depending on their time zone."},
                {"q":"What do I write to a friend who had a hard year?","a":"Acknowledge it gently, tell them you noticed how they handled it, and wish them something kind for 2027, such as rest or good news. Offer a plan, like coffee in January, so it feels real."}]
def b2(b):
    add=""
    for h,msgs in NEW.items():
        add+=f"## {h}\n\n"
        for m in msgs:
            k=m.lower(); assert k not in existing,m; existing.add(k)
            add+=f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>\n'
        add+="\n"
    b=rep(b,"## How to make a New Year message feel personal",add+"## How to make a New Year message feel personal")
    b=rep(b,"Need more? See our general [New Year wishes](/new-year-wishes/), [Christmas wishes for family](/christmas-wishes-for-family/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).",
      "Need more? See our general [New Year wishes](/new-year-wishes/), [New Year wishes for family](/new-year-wishes-for-family/), [New Year wishes for coworkers](/new-year-wishes-for-coworkers/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/). Next on the calendar: [Galentine's Day messages](/galentines-day-messages/) and [Ramadan wishes for friends](/ramadan-wishes-for-friends/).")
    return b
edit(B+"sendwishes/content/new-year-wishes-for-friends.md",f2,b2)

# ===== 3. New Year's Day dinner ideas =====
def f3(fm):
    fm["title"]="New Year's Day Dinner Ideas 2027: Lucky Hoppin' John and 8 Menus"
    fm["description"]="New Year's Day dinner ideas for Friday, Jan 1, 2027: one-pot Hoppin' John with black-eyed peas, lucky foods and what they mean, plus 8 easy dinners to cook."
    fm["faq"]+=[{"q":"Can I make Hoppin' John ahead for New Year's Day?","a":"Yes. Cook it on December 31, cool it quickly in shallow containers and refrigerate. Reheat on January 1 with a splash of stock until it reaches 165°F (74°C); the rice firms up overnight, so stir gently."},
                {"q":"What is an easy New Year's Day dinner if I'm tired from the night before?","a":"Choose something hands-off: a slow cooker chili or pot roast started in the morning, or a 30-minute skillet dish such as honey mustard chicken. Air fryer chicken legs need only 5 minutes of prep."}]
def b3(b):
    b=rep(b,"## Six New Year's Day dinner ideas","## Eight New Year's Day dinner ideas")
    b=rep(b,"| No meat | [Black bean burgers](/black-bean-burgers/) | 30 minutes |",
      "| No meat | [Black bean burgers](/black-bean-burgers/) | 30 minutes |\n| Quick after a late night | [Honey mustard chicken](/honey-mustard-chicken/) | 30 minutes |\n| Cheap and almost no prep | [Air fryer chicken legs](/air-fryer-chicken-legs/) | 40 minutes |")
    b=rep(b,"Planning the night before too? See [New Year's Eve dinner ideas](/new-years-eve-dinner-ideas/).",
      "New Year's Day 2027 falls on a Friday, so many people have a long weekend: make the Hoppin' John on Friday and the leftovers will carry you into Saturday lunch.\n\nPlanning the night before too? See [New Year's Eve dinner ideas](/new-years-eve-dinner-ideas/). Already thinking about February? See [Super Bowl dinner ideas](/super-bowl-dinner-ideas/).")
    return b
edit(B+"dinnerideas/content/new-years-day-dinner-ideas.md",f3,b3)

# ===== reverse links (no updated: change) =====
def app(path,line):
    s=open(path).read().rstrip()+"\n\n"+line+"\n"; assert "\u2014" not in s; open(path,"w").write(s); print("link",path.split("/")[-1])
M=B+"menuprices/content/"; S=B+"sendwishes/content/"; D=B+"dinnerideas/content/"
app(M+"popeyes-menu-prices.md","Current offers: [Popeyes deals](/popeyes-deals/), and every tender size in [Popeyes tenders price](/popeyes-tenders-price/).")
app(M+"kfc-vs-popeyes-prices.md","Popeyes tender prices by size and deal: [Popeyes tenders price](/popeyes-tenders-price/). This month's offers: [Popeyes deals](/popeyes-deals/).")
app(M+"chick-fil-a-vs-popeyes-prices.md","See the latest [Popeyes deals](/popeyes-deals/), including 12 tenders for $12 online.")
app(M+"taco-bell-menu-prices.md","Deals, group meals and the new January 2027 value menu: [Taco Bell deals](/taco-bell-deals/).")
app(M+"taco-bell-luxe-box-prices.md","All current offers, group packs and the value menu changes on January 7, 2027: [Taco Bell deals](/taco-bell-deals/).")
app(M+"taco-bell-vs-chipotle-prices.md","Taco Bell's current offers: [Taco Bell deals](/taco-bell-deals/).")
app(M+"wendys-menu-prices.md","Biggie Bag, Dave's combos and app offers: [Wendy's deals](/wendys-deals/).")
app(M+"wendys-vs-mcdonalds-prices.md","Wendy's current offers, from the $4 Biggie Bites to app rewards: [Wendy's deals](/wendys-deals/).")
app(S+"ramadan-mubarak-wishes.md","Writing to a friend? See [Ramadan wishes for friends](/ramadan-wishes-for-friends/), including iftar invites and messages from non-Muslim friends.")
app(S+"eid-mubarak-wishes.md","Before Eid comes Ramadan: [Ramadan wishes for friends](/ramadan-wishes-for-friends/).")
app(S+"birthday-wishes-for-husband.md","Writing for her? See [birthday wishes for wife](/birthday-wishes-for-wife/).")
app(S+"anniversary-wishes-for-wife.md","Her birthday coming up? See [birthday wishes for wife](/birthday-wishes-for-wife/).")
app(S+"valentines-day-messages-for-wife.md","More for her: [birthday wishes for wife](/birthday-wishes-for-wife/).")
app(D+"air-fryer-chicken-drumsticks.md","Cooking whole legs? See [air fryer chicken legs](/air-fryer-chicken-legs/) for leg quarter times.")
app(D+"air-fryer-chicken-thighs.md","Whole leg quarters take a little longer: [air fryer chicken legs](/air-fryer-chicken-legs/). Want a saucy skillet version? Try [honey mustard chicken](/honey-mustard-chicken/).")
app(D+"honey-garlic-chicken.md","Prefer a tangier sauce? Try [honey mustard chicken](/honey-mustard-chicken/), ready in 30 minutes.")
app(D+"lemon-pepper-chicken.md","Another quick skillet dinner: [honey mustard chicken](/honey-mustard-chicken/).")
