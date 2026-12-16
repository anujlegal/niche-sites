import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
D="2026-12-16"
def page(slug,alt,title,lt,desc,cat,answer,faq,sources,body):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":cat,"answer":answer,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":[{"title":t,"url":u} for t,u in sources],"date":D}
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,len(desc),len(answer.split()),len(title),len(body.split()))
def table(head,rows):
    return '<table class="menu"><tr>'+"".join(f"<th>{h}</th>" for h in head)+"</tr>\n"+"\n".join("<tr>"+"".join(f"<td>{c}</td>" for c in r)+"</tr>" for r in rows)+"\n</table>"

page("hardees-menu-prices","Hardee's menu prices: a crispy chicken biscuit sandwich beside a cheeseburger and fries on a wooden table",
"Hardee's Menu Prices 2026: Biscuits, Burgers and Deals","Hardee's",
"Hardee's menu prices for 2026: the $5.99 Original Bag, 2 for $5 breakfast, chicken tenders from $5.49, burger prices on delivery and December app deals.",
"Burger chains",
"Hardee's Original Bag was listed from $5.99 in December 2026, with $6.99 and $7.99 versions, and the breakfast Mix and Match was 2 for $5. Hand-Breaded Chicken Tenders started at $5.49 in the first half of 2026. On DoorDash, a Double Cheeseburger showed from $4.82 and a Super Star from $10.03. Prices vary by location.",
[("How much is the Hardee's Original Bag?","EatDrinkDeals listed it from $5.99 in December 2026, with $6.99 and $7.99 versions too. What goes in the bag depends on the version and the store, so check the app before you order."),
("Does Hardee's have a 2 for $5 breakfast deal?","Yes, a 2 for $5 Mix and Match was listed in December 2026 with the Sausage and Egg Biscuit, the Cinnamon 'N' Raisin Biscuit and the Biscuit 'N' Gravy."),
("Are Hardee's prices higher on DoorDash?","DoorDash says its Hardee's prices are estimates based on your location and can vary by store. Compare the total, including fees, with the price in the Hardee's app before you order."),
("Is Hardee's the same as Carl's Jr.?","They are sister brands owned by CKE Restaurants, but they run separate menus and deals, so a Carl's Jr. price does not always apply at Hardee's.")],
[("EatDrinkDeals: Hardee's specials and daily deals (updated 14 Dec 2026)","https://www.eatdrinkdeals.com/hardees-specials-deals/"),
("DoorDash: Hardee's menu, estimated prices (checked Dec 2026)","https://www.doordash.com/en/business/hardee's-13060/menu/"),
("Hardee's: Hot Honey platform (Jun 2026)","https://www.hardees.com/hardees-introduces-hot-honey-platform"),
("Hardee's: Prime Rib platform (Apr 2026)","https://www.hardees.com/hardees-introduces-prime-rib-platform-designed-to-fuel-hardworking-appetites"),
("Hardee's: new Frisco lineup (Feb 2026)","https://www.hardees.com/hardee-s®-goes-big-on-protein-with-new-frisco-lineup"),
("NRN via Yahoo: Tender Bender Tuesday (2026)","https://www.yahoo.com/news/articles/hardee-launches-bogo-tender-bender-191350868.html"),
("StudentRecipes via Yahoo: four new steak items at Hardee's (Nov 2026)","https://www.yahoo.com/lifestyle/articles/hardee-offers-25-off-shakes-150000596.html")],
f"""
Hardee's does not publish one national price list, and prices differ from store to store. These are the prices we could trace to Hardee's own announcements, a December 2026 deals page and the DoorDash menu.

## How much is Hardee's right now?

{table(["Deal","Price","Source and date"],[
["<b>Original Bag</b>","from $5.99, also $6.99 and $7.99 versions","EatDrinkDeals, Dec 2026"],
["<b>Breakfast Mix and Match</b>","2 for $5","EatDrinkDeals, Dec 2026"],
["<b>Chicken Tender Wraps</b>, participating stores","2 for $5","EatDrinkDeals, Dec 2026"],
["<b>Hand-Breaded Chicken Tenders</b>","from $5.49","NRN, first half of 2026"],
["Any core Frisco Breakfast Sandwich","from $3.99","Hardee's, Feb 2026"]])}

The $5.99 Original Bag was described with two sandwiches, a chicken tender wrap, fries and a drink. The Mix and Match covers the Sausage and Egg Biscuit, Cinnamon 'N' Raisin Biscuit and Biscuit 'N' Gravy.

## How much are Hardee's burgers and biscuits?

These are DoorDash estimates seen in December 2026. DoorDash shows each one as a starting price and says it may vary by store, so treat them as a guide to delivery prices, not the price at the counter.

{table(["Item","DoorDash price from"],[
["<b>Double Cheeseburger</b>","$4.82"],["<b>Hardee's Frisco</b>","$8.67"],["<b>Bacon Cheeseburger</b>","$9.16"],["<b>Super Star</b>","$10.03"],
["Sausage and Egg Biscuit","$4.82"],["Super Sausage Biscuit","$6.31"],["Hand-Breaded Chicken Biscuit","$6.31"],["Hand-Breaded Chicken Sandwich","$6.81"],
["3-piece Chicken Tenders","$6.93"],["5-piece Chicken Tenders","$9.41"],["Chili Cheese Fries","$4.20"]])}

## How much is a Hardee's combo?

{table(["Combo","DoorDash price from"],[["3-piece Tenders Combo","$11.77"],["Hardee's Frisco Combo","$13.50"],["5-piece Tenders Combo","$14.25"],["Super Star Combo","$14.87"]])}

On these figures a combo adds about $4.83 or $4.84 to the price of the main item.

## What Hardee's deals are running in December 2026?

- **Daily rewards, December 13 to 24:** the series includes a free Sausage Biscuit with any purchase of $1 or more, one per member.
- **Steak menu offer, through December 31:** one steak item for $2 or $3, good for seven days after you pick it.
- **Goodness Pass, through December 31:** $5 off an order of $10 or more, refreshed weekly.
- **Philly Cheesesteak combo:** $2 off any size for app members.

The steak and Goodness Pass offers are for app or online orders only. They do not work in the restaurant, on delivery or within combos.

## What is new on the Hardee's menu?

Four steak items arrived in November 2026: a biscuit, a burrito, a bowl and a Frisco. The report we read gave no regular prices for them. The s'mores lineup runs through January 27.

## Which 2026 Hardee's prices have ended?

| Offer | Price | When |
| --- | --- | --- |
| Any Hand-Breaded Chicken Biscuit | $3.99 | Through Sep 8, 2026 |
| Hot Honey tenders, app members | $3.99 | Announced Jun 2026 |
| Prime Rib Burger, app members | $5.99 | Announced Apr 2026, limited time |
| Tender Bender Tuesday, 3-piece tenders | Buy one, get one | Tuesdays to Jun 30, 2026 |

Hardee's gave no end date for the Hot Honey tenders and Prime Rib Burger app prices, so check the app in case one is still live.

## How does Hardee's compare?

See [Carl's Jr. menu prices](/carls-jr-menu-prices/) for the sister brand, or compare value menus at [Wendy's](/wendys-menu-prices/) and [Burger King](/burger-king-menu-prices/).
""")

page("del-taco-menu-prices","Del Taco menu prices: two soft tacos with shredded beef, cheddar and lettuce served with crinkle-cut fries",
"Del Taco Menu Prices 2026: $1 Value Menu, Tacos and Packs","Del Taco",
"Del Taco menu prices for 2026: the $1 Value Bean & Cheese Burrito, the $8.99 Get A Lot Pack, the $6.99 app-only Fresh Deal and taco deals, with dates.",
"Mexican chains",
"Del Taco's value menu, launched in May 2026, has over 10 items starting at $1, including the $1 Value Bean & Cheese Burrito. The Get A Lot Pack is $8.99 and the Fresh Deal, ordered online or in the app, is $6.99. Both include a 16 oz drink. Prices can vary by location, so check your store.",
[("What can I get for $1 at Del Taco?","The Value Bean & Cheese Burrito, with red or green sauce. It is the only item Del Taco named at exactly $1 in its May 2026 announcement; the rest of the value menu starts at that price."),
("Is the Del Taco Fresh Deal available in the drive-thru?","Del Taco says the $6.99 Fresh Deal is available only through its digital channels, so order it online or in the app."),
("How much are fish tacos at Del Taco?","Beer Battered Fish Tacos were 3 for $7 in the seafood menu announced in February 2026, which ran through April 14. We have not seen a newer official price."),
("Does Del Taco still have the $5, $7 and $9 boxes?","Those El Big Boxes were reported in April 2025. Del Taco's 2026 value announcement features the $6.99 Fresh Deal and $8.99 Get A Lot Pack instead, so do not count on the older boxes.")],
[("Del Taco via GlobeNewswire: Del Taco brings back value starting at just $1 (May 2026)","https://www.globenewswire.com/news-release/2026/05/28/3303151/0/en/Del-Taco-Brings-Back-Value-Starting-at-Just-1.html"),
("Tasting Table: one of the best new fast food combo meals of 2026 (Aug 2026)","https://www.tastingtable.com/2228955/best-new-fast-food-combo-meals-2026-del-taco/"),
("Del Taco: Big Fat Tacos and Del Flipz (Apr 2026)","https://deltaco.com/news&item_id=261.html"),
("Del Taco: seafood menu, shrimp and fish tacos (Feb 2026)","https://deltaco.com/news&item_id=260.html"),
("Del Taco via Finviz: two for $3 Grilled Chicken Tacos (Dec 2025)","https://finviz.com/news/264190/del-taco-kicks-off-the-new-year-with-two-for-3-grilled-chicken-tacos-and-real-strawberry-drinks"),
("Del Taco: Shredded Beef Birria Loaded Fries (Nov 2026)","https://deltaco.com/news&item_id=267.html"),
("Del Taco: Marinela Gansito Shake (Nov 2026)","https://deltaco.com/news&item_id=266.html"),
("Restaurant Dive: Del Taco's $5, $7 and $9 box meals (Apr 2025)","https://www.restaurantdive.com/news/del-taco-5-7-9-dollar-box-value-meals/746115/")],
f"""
Del Taco's online value menu says price and participation may vary and shows no prices in the version we could read. The figures below come from Del Taco's own 2026 announcements and dated reports.

## How much is Del Taco?

{table(["Item","Price","Source and date"],[
["<b>Value Bean &amp; Cheese Burrito</b>","$1","Del Taco, May 2026"],
["<b>Value menu</b>, over 10 items","from $1","Del Taco, May 2026"],
["<b>Fresh Deal</b>, digital orders only","$6.99","Del Taco, May 2026"],
["<b>Get A Lot Pack</b>","$8.99","Del Taco, May 2026; Tasting Table, Aug 2026"],
["<b>Big Fat Tacos</b>, Grilled Chicken and Breakfast","2 for $6, limited time","Del Taco, Apr 2026"]])}

Del Taco gave no end date for the value menu, the Fresh Deal or the Get A Lot Pack.

## What is on the Del Taco value menu?

Alongside the $1 burrito, Del Taco named these items. It did not publish a price for each one, so check the app for your store.

- Snack Taco
- Ranch Crispy Chicken Taco
- Grilled Chicken Street Taco
- Grilled Chicken Snacker
- Chicken Cheddar Rollers, Ranch or Chipotle
- Mini Cheddar Quesadilla
- 3-Layer Queso Nachos
- Bean & Cheese Cup
- Two-piece Mini Cinnamon Churros
- Mini Shakes in chocolate, vanilla or strawberry

## What comes in the $8.99 Get A Lot Pack?

- Two Snack Tacos
- Two Grilled Chicken Snackers
- Two Value Bean & Cheese Burritos
- One 16 oz fountain drink

That is six food items and a drink, enough for two light eaters.

## What comes in the $6.99 Fresh Deal?

- One Value Bean & Cheese Burrito
- One Grilled Chicken Snacker
- One Chicken Cheddar Roller
- One Crispy Chicken Taco
- One 16 oz fountain drink

The Get A Lot Pack costs $2 more and has two extra food items.

## What is new at Del Taco in December 2026?

Two limited items are at participating restaurants through December 28, while supplies last. Del Taco did not announce a price for either.

- **Shredded Beef Birria Loaded Fries:** crinkle-cut fries with shredded beef birria, spicy jack cheese, diced onions and cilantro.
- **Marinela Gansito Shake:** a vanilla shake blended with a whole Gansito snack cake.

## Which Del Taco deals have ended?

| Deal | Price | Dates |
| --- | --- | --- |
| Two Grilled Chicken Tacos | $3 | Announced Dec 30, 2025, through Feb 9 |
| Two Jumbo Shrimp Tacos | $6 | Feb 3 to Apr 14, 2026 |
| Three Beer Battered Fish Tacos | $7 | Feb 3 to Apr 14, 2026 |

Prices and participation varied by store for the seafood deals.

## How does Del Taco compare?

For other Mexican-style menus, see [Taco Bell menu prices](/taco-bell-menu-prices/) and [Chipotle menu prices](/chipotle-menu-prices/). For another chain with tacos and burgers, see [Jack in the Box menu prices](/jack-in-the-box-menu-prices/).
""")

page("white-castle-menu-prices","White Castle menu prices: small square slider burgers with melted cheese, onions and pickles on a wooden board with fries",
"White Castle Menu Prices 2026: Sliders, Sacks and Deals","White Castle",
"White Castle menu prices for 2026: 2 Double Cheese Sliders for $4, the $5 Crave & Save Meal, the $8.99 sack of 10 sliders and holiday deals with end dates.",
"Burger chains",
"White Castle is selling two Double Cheese Sliders for $4 through January 3, and rewards members can get a $5 Crave & Save Meal in restaurants through December 2026. A sack of 10 Original Sliders was $8.99 in August 2026, about 90 cents each. White Castle does not publish one national price list, so prices vary by location.",
[("How much is one White Castle slider?","There is no single national price. In the August 2026 sack deal, 10 Original Sliders for $8.99 worked out at about 90 cents each, which is a promotional price and not the regular one."),
("How do I get the White Castle $5 Crave & Save Meal?","Join the free Craver Nation Rewards program and order it in the restaurant. NerdWallet lists it as an in-store offer for members through December 2026."),
("How many sliders are in a Crave Case?","A Crave Case holds 30 sliders and a Crave Clutch holds 20. White Castle lets you choose any sliders for the Crave Case."),
("Did White Castle have 10 sliders for $8.99 all year?","No. The $8.99 sack of 10 Original Sliders ran from August 3 to August 23, 2026 at participating restaurants.")],
[("QSR Magazine: White Castle all-day deals and gifts for the holiday season (Nov 2026)","https://www.qsrmagazine.com/news/white-castle-announces-all-day-deals-and-special-gifts-for-holiday-season/"),
("NerdWallet: December restaurant deals (Dec 2026)","https://www.nerdwallet.com/finance/news/december-restaurant-deals"),
("White Castle via Business Wire: $8.99 10-Sack of Original Sliders (Aug 2026)","https://www.businesswire.com/news/home/20260806615134/en/"),
("White Castle via Business Wire: early 2026 deals (Jan 2026)","https://www.businesswire.com/news/home/20260116062382/en/"),
("White Castle via Business Wire: two Breakfast Sliders for $4 (Jan 2026)","https://www.businesswire.com/news/home/20260108614356/en/"),
("Nation's Restaurant News: six Original Sliders for $4 (May 2025)","https://www.nrn.com/quick-service/white-castle-offers-six-pack-of-original-sliders-for-4")],
f"""
White Castle sells sliders by the piece, the sack and the case, and the price depends on your restaurant. We found no official national list, so this page sticks to prices White Castle has announced or that were reported with a date.

## How much is White Castle right now?

{table(["Item","Price","Runs until"],[
["<b>2 Double Cheese Sliders</b>","$4","January 3"],
["<b>Crave &amp; Save Meal</b>, rewards members, in restaurant","$5","December 31, 2026"],
["<b>Sack of fries or 40 oz soft drink</b> added to a 20-slider Crave Clutch","$2 more","January 3"]])}

The slider and Clutch offers come from White Castle's holiday announcement in November 2026, and the $5 meal from NerdWallet's December list.

## What is in the $5 Crave & Save Meal?

- Two Cheese Sliders
- Small fries
- Three-piece Chicken Rings
- Small drink

## How much is a sack of 10 sliders at White Castle?

It was **$8.99 for 10 Original Sliders** from August 3 to August 23, 2026 at participating restaurants. That is about 90 cents a slider. Rewards members who ordered it in the app also got two free soft drinks. Expect to pay a different price now that the offer has ended.

## What size packs does White Castle sell?

| Pack | Sliders |
| --- | --- |
| 10-Sack | 10 |
| Crave Clutch | 20 |
| Crave Case | 30 |

We could not verify a current national price for the Crave Clutch or Crave Case. White Castle's 2026 offers did include $2 off a Crave Clutch on Super Bowl weekend and $5 off a Crave Case from March 15 to April 5.

## What other White Castle deals are on in December 2026?

- **December 16:** a free small side for Craver Nation Rewards members.
- **December 23:** 20% off a mobile order for members.
- **Through December 31:** a $5 bonus card with every $25 gift card bought at a restaurant.
- **Holiday mug:** $9 at restaurants or the House of Crave online store.

## What did White Castle charge earlier in 2026?

| Deal | Price | Dates |
| --- | --- | --- |
| 2 Breakfast Sliders, sausage or bacon | $4 | January 2026, limited time |
| 2 Crispy Chicken Sliders, members | $4 | Through Jan 31 |
| Breakfast Slider Combo, members | $5 | Through Feb 1 |
| Panko Fish Slider Combo, members | $5 | Feb 1 to Apr 5 |
| 6-piece Chicken Rings and small fries, 8pm to 5am | $3 | Aug 10 to Aug 31 |

For a longer comparison, White Castle sold six Original Sliders for $4 from May 9, 2025, just under 67 cents each, everywhere except Florida. The August 2026 sack cost more per slider.

## How can I pay less at White Castle?

1. Join Craver Nation Rewards before you order, because the $5 meal and many free items are for members.
2. Check whether the offer is for the restaurant or the app. Some work in only one.
3. Compare the pack price with a pair deal. At 2 for $4, Double Cheese Sliders are $2 each.

## How does White Castle compare?

See [McDonald's menu prices](/mcdonalds-menu-prices/), [Wendy's menu prices](/wendys-menu-prices/) and [Hardee's menu prices](/hardees-menu-prices/) for other burger chains.
""")
