src=open("/home/claude/niche-sites/seed/menuprices_dec16.py").read().split('\npage("hardees')[0].replace('D="2026-12-16"','D="2026-12-19"')
exec(src)

# ---------------- Long John Silver's ----------------
page("long-john-silvers-menu-prices","Long John Silver's menu prices: batter-fried fish and shrimp with hushpuppies and coleslaw in a paper-lined basket",
"Long John Silver's Menu Prices 2026: $6 Baskets, Fish and Shrimp","Long John Silver's",
"Long John Silver's menu prices for 2026: the $6 baskets, fish and chicken meals from about $12.89, platters, family meals, sides and A&W combos.",
"Seafood chains",
"Long John Silver's has kept a $6 basket on the menu through 2026: Fish & Chicken in January, shrimp baskets for Lent and a fish and chicken basket again in the fall. On DoorDash's estimated menu, a 2 Fish Combo is $12.89, a 3 piece chicken meal $13.19 and an 8 piece family meal $42.09. Prices vary by restaurant.",
[("What is in the Long John Silver's $6 basket?","It changes during the year. In January 2026 it was one piece of Alaska pollock, a Chicken Plank, a side and two hushpuppies. For Lent the choice was six batter-dipped shrimp, six grilled shrimp on rice, or popcorn shrimp."),
("Is the $6 basket available every day?","The company said in August 2026 that it wants the $6 baskets available all year, but restaurants are independently run, so check your local menu or the app first."),
("How much is a family meal at Long John Silver's?","DoorDash's estimated menu lists the 8 piece Family Meal at $42.09, 12 piece at $55.19 and 16 piece at $67.89. Chicken or fish only buckets are cheaper, from $36.49 for 12 pieces."),
("Why does Long John Silver's sell A&W burgers?","Some restaurants are shared Long John Silver's and A&W locations. Where that is the case, the menu adds A&W burgers, hot dogs, floats and shakes.")],
[("PR Newswire: Long John Silver's commits to $6 baskets through 2026 (16 Feb 2026)","https://www.prnewswire.com/news-releases/long-john-silvers-commits-to-6-baskets-through-2026-302688100.html"),
("SeafoodSource: US restaurants tout seafood value to kickstart 2026 (9 Jan 2026)","https://www.seafoodsource.com/news/foodservice-retail/us-restaurants-tout-health-value-of-seafood-in-new-promotions-to-kickstart-2026"),
("QSR Web: Long John Silver's details fall menu strategy (21 Aug 2026)","https://www.qsrweb.com/articles/long-john-silvers-details-fall-menu-strategy-following-strong-sales-growth/"),
("Parade via AOL: Long John Silver's $6 shrimp baskets (16 Feb 2026)","https://www.aol.com/articles/long-john-silvers-revives-popular-172437301.html"),
("DoorDash: Long John Silver's menu, estimated prices (checked Dec 2026)","https://www.doordash.com/business/long-john-silver's-146197/menu")],
f"""
Long John Silver's doesn't publish a national price list. This page uses the company's own announcements for the $6 baskets and DoorDash's general menu for everything else. DoorDash says those prices are estimates that change by store, and delivery prices are often higher than at the counter.

## How much is the Long John Silver's $6 basket?

$6, and the company said in February 2026 that it was committing to $6 baskets through the whole year. What goes in the basket rotates:

{table(["When","$6 basket","What comes with it"],[
["<b>January 2026</b>","Fish & Chicken Basket","1 piece Alaska pollock, 1 Chicken Plank, 1 side, 2 hushpuppies"],
["<b>Lent 2026</b>","Six-Piece Batter-Dipped Shrimp","1 side, 2 hushpuppies"],
["<b>Lent 2026</b>","Six-Piece Grilled Shrimp","on rice, with 1 side"],
["<b>Lent 2026</b>","Crispy Breaded Popcorn Shrimp","1 side, 2 hushpuppies"],
["<b>Fall 2026</b>","Fish and chicken basket","part of the ongoing $6 baskets"],
])}

The basket on offer in your area may be different, so check the app or the menu board. QSR Web also reported a $9.99 Ranch Lover's Meal and a $14.15 fish and chicken platter with fried pickles on the fall 2026 menu.

## How much are Long John Silver's meals and combos?

These are DoorDash's estimated prices, checked in December 2026.

{table(["Meal","Price"],[
["<b>2 Fish Combo (with drink)</b>","$12.89"],
["2 Chicken Combo (with drink)","$12.19"],
["2 Taco Combo (with drink)","$11.69"],
["Fish Sandwich Combo (with drink)","$10.79"],
["<b>2 piece Fish Meal</b>","$12.89"],
["3 piece Chicken Meal","$13.19"],
["Fish & Chicken Meal","$13.29"],
["8 piece Shrimp Meal","$13.69"],
["2 piece Battered Cod Meal","$14.39"],
["Grilled Salmon Meal","$14.39"],
["Grilled Shrimp Meal","$14.29"],
])}

## How much are the platters?

{table(["Platter","Price"],[
["Fish & Shrimp Platter","$16.79"],
["Fish & Chicken Platter","$16.79"],
["Fish, Chicken & Shrimp Platter","$16.79"],
["Grilled Salmon & Shrimp Platter","$16.79"],
["<b>Super Sampler Platter</b>","$17.09"],
])}

Most platters cost the same, so pick the mix you like best.

## How much are tacos, bowls and family meals?

{table(["Item","Price"],[
["2 Fish Tacos","$7.19"],
["Two Grilled Shrimp Tacos","$9.49"],
["Two Grilled Salmon Tacos","$9.49"],
["Grilled Shrimp or Salmon Rice Bowl","$11.49"],
["15 piece shrimp Sea Share (battered, grilled or popcorn)","$12.19"],
["6 piece Crab Cake Sea Share","$17.09"],
["<b>8 Piece Family Meal</b>","$42.09"],
["12 Piece Family Meal","$55.19"],
["16 Piece Family Meal","$67.89"],
["12 Piece Chicken or Fish Only","$36.49"],
["16 Piece Chicken or Fish Only","$45.29"],
["Fish and Shrimp Family Feast","$51.19"],
])}

## How much are sides, extra pieces and drinks?

{table(["Item","Price"],[
["Waffle fries, coleslaw, green beans, corn or rice","$3.49"],
["Hushpuppies (6)","$3.49"],
["Chili cheese fries or onion rings","$4.79"],
["Cheese curds","$5.89"],
["Add 1 piece fish","$3.59"],
["Add 1 piece chicken","$3.49"],
["Add 3 shrimp","$3.89"],
["Add popcorn shrimp","$4.69"],
["Add clam strips","$4.19"],
["Fountain drinks and sweet tea","$3.49"],
["Strawberry Lemonade Spritz","$4.49"],
])}

Tartar, cocktail sauce, malt vinegar and the other dips were listed free.

## What A&W items are on the menu?

At shared locations you'll also see A&W food. DoorDash listed a Papa Burger at $6.59, a Cheeseburger at $5.39, a Coney Dog at $5.09, a root beer float at $4.69 and shakes at $6.09. Combos run from $7.19 for a hot dog combo to $12.79 for the Jalapeno Queso Bacon Cheeseburger combo.

## How can I spend less at Long John Silver's?

- **Order the $6 basket.** It costs less than half of a regular 2 piece fish meal on the delivery menu.
- **Use the Sea Shares for snacking.** 15 pieces of shrimp were $12.19, less than an 8 piece shrimp meal.
- **Order at the counter or in the app.** Delivery menus are often priced higher.

## How does it compare with other chains?

For more fried fish and chicken, see [Popeyes menu prices](/popeyes-menu-prices/) and [KFC menu prices](/kfc-menu-prices/). The [Arby's menu prices](/arbys-menu-prices/) page covers its Fish 'n Cheddar season too.
""")

# ---------------- Portillo's ----------------
page("portillos-menu-prices","Portillo's menu prices: a Chicago Italian beef sandwich with giardiniera and jus beside crinkle-cut fries",
"Portillo's Menu Prices 2026: Italian Beef, Hot Dogs and Cake","Portillo's",
"Portillo's menu prices for 2026: Italian beef from about $11, hot dogs from $5.15, Famous Five meals, burgers, salads, chocolate cake and cake shakes.",
"Sandwich chains",
"On DoorDash's estimated Portillo's menu, an Italian Beef Sandwich is $11.05, a Hot Dog $5.15 and a Cheeseburger $9.80. The Famous Meal #1, an Italian beef with a large fry and drink, is $14.90. A slice of chocolate cake is $5.15 and the Chocolate Cake Shake $6.70. Prices vary by restaurant and are usually lower in store.",
[("How much is an Italian beef at Portillo's?","$11.05 on DoorDash's general estimated menu, $10.99 at the Plainfield listing and $11.45 at a Chicago listing we checked in December 2026. A combo with char-grilled Italian sausage is $12.60."),
("How much is a Portillo's hot dog?","A hot dog was $5.15 on the estimated menu and a chili cheese dog $6.95. The Famous Meal #2, two hot dogs with a large fry and a drink, was $14.15."),
("How much is a whole Portillo's chocolate cake?","DoorDash listed the whole chocolate cake at $37.30. A single slice was $5.15."),
("Are Portillo's DoorDash prices higher than in store?","The Chicago listing says prices are set by the restaurant and may be higher than in store, so ordering at the counter or in the Portillo's app can cost less.")],
[("DoorDash: Portillo's menu, estimated prices (checked Dec 2026)","https://www.doordash.com/business/portillos-1673/menu"),
("DoorDash: Portillo's, Chicago listing (checked Dec 2026)","https://www.doordash.com/store/portillos-chicago-50831/"),
("DoorDash: Portillo's, Plainfield listing (checked Dec 2026)","https://www.doordash.com/en-US/store/portillos-plainfield-37589707/")],
f"""
Portillo's doesn't post one national price list. The tables below come from DoorDash's general menu, which DoorDash calls an estimate based on location, and we compare a few items with two Illinois listings.

## How much is an Italian beef at Portillo's?

{table(["Sandwich or bowl","Price"],[
["<b>Italian Beef Sandwich</b>","$11.05"],
["Combo Beef & Char-Grilled Italian Sausage","$12.60"],
["Char-Grilled Italian Sausage Sandwich","$9.00"],
["Beef & Cheddar Croissant","$11.60"],
["Classic Beef Bowl","$11.05"],
["Chicago Combo Bowl","$11.60"],
["Gravy Bread","$3.85"],
["Hot or sweet peppers (extra)","$1.30"],
])}

## How much are Portillo's hot dogs?

{table(["Item","Price"],[
["<b>Hot Dog</b>","$5.15"],
["Chili Cheese Dog","$6.95"],
["Plant-based Garden Dog","$5.65"],
["Char-Grilled Maxwell Street Polish","$9.00"],
["Char-Grilled Polish Sausage","$9.00"],
])}

## What are the Famous Five meals?

{table(["Meal","What you get","Price"],[
["<b>#1</b>","Italian Beef, large fry, drink","$14.90"],
["#2","Two hot dogs, large fry, drink","$14.15"],
["#3","Cheeseburger, large fry, drink","$13.65"],
["#4","Spicy Chicken Sandwich, large fry, drink","$13.90"],
["#5","Chopped Salad, house bread, drink","$16.95"],
])}

## How much are burgers, chicken and salads?

{table(["Item","Price"],[
["Hamburger","$8.90"],
["<b>Cheeseburger</b>","$9.80"],
["Bacon Cheeseburger","$11.45"],
["Rodeo Burger","$12.50"],
["Spicy Chicken Sandwich","$10.05"],
["Crispy or Char-Broiled Chicken Sandwich","$9.50"],
["Chicken Tenders","$8.10"],
["Breaded Whitefish Sandwich","$9.00"],
["Chopped Salad","$16.95"],
["Caesar Salad","$12.60"],
["Garden Side Salad","$7.70"],
])}

## How much are fries, cake and shakes?

{table(["Item","Price"],[
["Fries or Cheese Fries","$3.85"],
["Onion Rings","$5.40"],
["Cheese Sauce","$1.55"],
["<b>Chocolate Cake slice</b>","$5.15"],
["Strawberry Shortcake","$7.10"],
["Chocolate Eclair Cake","$7.10"],
["Whole Chocolate Cake","$37.30"],
["<b>Chocolate Cake Shake</b>","$6.70"],
])}

Fountain drinks and regular shakes showed no price on the general menu, because they depend on size.

## Do Portillo's prices change by location?

Yes. Here are the same items at two Illinois DoorDash listings:

{table(["Item","Estimated menu","Plainfield","Chicago"],[
["Italian Beef Sandwich","$11.05","$10.99","$11.45"],
["Cheeseburger","$9.80","$9.74","$10.15"],
["Hot Dog","$5.15","$5.61","$5.90"],
["Fries","$3.85","$4.11","$4.40"],
["Chicken Tenders","$8.10","$7.99","$8.25"],
])}

## How can I spend less at Portillo's?

- **Choose a Famous Five meal** if you want fries and a drink anyway.
- **Order catering sizes for parties.** Jumbo fries that serve 5 were $25.70, and 10 servings of jumbo tenders were $36.
- **Pick up instead of delivery.** The listings warn that delivery prices may be higher.

## Where else can I get a sandwich?

Compare with [Jersey Mike's menu prices](/jersey-mikes-menu-prices/), [Jimmy John's menu prices](/jimmy-johns-menu-prices/) or [Steak 'n Shake menu prices](/steak-n-shake-menu-prices/).
""")

# ---------------- Freddy's ----------------
rows=[
["Lee's Summit, MO","$12.70","$13.45","$14.40","$15.00","$14.05"],
["Springfield, IL","$13.85","$14.60","$15.65","$16.25","not shown"],
["Branson, MO","$14.10","$14.85","$15.90","$16.50","$15.50"],
["Easley, SC","$14.50","$15.25","$16.25","$16.90","$15.90"],
["Durango, CO","not shown","$16.70","$17.75","$18.45","$17.35"],
]
page("freddys-menu-prices","Freddy's menu prices: a cheeseburger with crispy-edged beef, thin fries and a cup of vanilla frozen custard",
"Freddy's Menu Prices 2026: Steakburger Combos by City","Freddy's",
"Freddy's Frozen Custard and Steakburgers menu prices for 2026: Original Double combos from $13.45 to $16.70 on DoorDash, compared across five cities.",
"Burger chains",
"A Freddy's Original Double combo costs between $13.45 and $16.70 on DoorDash, depending on the city, based on five restaurants checked in late 2026. The Single Steakburger combo started at $12.70 in Lee's Summit, Missouri, and the Triple combo ranged from $15.00 to $18.45. These are delivery prices set by each restaurant.",
[("How much is a Freddy's Original Double combo?","From $13.45 in Lee's Summit, Missouri to $16.70 in Durango, Colorado on DoorDash. Springfield, Illinois, Branson, Missouri and Easley, South Carolina were in between."),
("What is the cheapest combo at Freddy's?","Of the featured combos we could see, the Single Steakburger combo was lowest, from $12.70 in Lee's Summit. Freddy's also lists value, kids and senior meals, but their prices were not shown."),
("How much does bacon and cheese add at Freddy's?","About $1. The Original Bacon and Cheese Double combo cost $0.95 to $1.05 more than the Original Double at the same restaurant."),
("Are Freddy's prices cheaper in store?","Each DoorDash listing says prices are set by the restaurant and may differ between delivery and pickup, so the counter or the Freddy's app may be cheaper.")],
[("DoorDash: Freddy's, Lee's Summit MO (Oct 2026)","https://www.doordash.com/store/freddys-frozen-custard-&-steakburgers-lees-summit-906752/"),
("DoorDash: Freddy's, Springfield IL (checked Dec 2026)","https://www.doordash.com/store/freddys-frozen-custard-&-steakburgers-springfield-906770"),
("DoorDash: Freddy's, Branson MO (checked Dec 2026)","https://www.doordash.com/store/freddys-frozen-custard-&-steakburgers-branson-951124/"),
("DoorDash: Freddy's, Durango CO (checked Dec 2026)","https://www.doordash.com/store/freddys-frozen-custard-&-steakburgers-durango-2722483/"),
("DoorDash: Freddy's, Easley SC (checked Dec 2026)","https://www.doordash.com/store/freddys-frozen-custard-&-steakburgers-easley-936792/")],
f"""
Freddy's doesn't publish national prices, and each restaurant sets its own. We could only verify combo prices, taken from the featured items on five DoorDash listings. Custard, kids meal and drink prices were not shown, so they aren't on this page.

## How much is a Freddy's combo in each city?

All prices are DoorDash starting prices for a combo meal. "Not shown" means the item wasn't among that store's featured items.

{table(["City","Single Steakburger combo","Original Double combo","Bacon and Cheese Double combo","Triple combo","5 piece tender combo"],rows)}

The Lee's Summit prices were recorded in October 2026. The others were checked in December 2026.

## What other combos did we see?

{table(["Combo","Restaurant","Price"],[
["California Style Double","Lee's Summit, MO","$14.05"],
["California Style Double","Springfield, IL","$15.25"],
["California Style Double","Branson, MO","$15.50"],
["California Style Double","Durango, CO","$17.35"],
["Grilled Cheese Steakburger","Springfield, IL","$16.65"],
["Jalapeno Pepper Jack Double","Durango, CO","$17.25"],
["Prime Rib Steakburger","Easley, SC","$18.70"],
])}

## Why do Freddy's prices vary so much?

Every listing says the restaurant sets its own delivery prices. The Original Double combo cost $3.25 more in Durango, Colorado than in Lee's Summit, Missouri.

## How do the combos step up in price?

At the same restaurant, the pattern is steady:

- Single to Original Double: **$0.75** more in every city where both were shown.
- Original Double to Bacon and Cheese Double: about **$1** more.
- Original Double to Triple: **$1.55 to $1.75** more.

So the double is the best value if you want more beef, and the third patty costs about twice as much as the second.

## What is on the Freddy's menu?

The listings show combo meals, frozen custard, sandwiches, savory sides, drinks, kids meals and senior meals, and some stores add bowls or a value section. We couldn't verify prices for these, so check the Freddy's app for your store.

## How does Freddy's compare?

See [Steak 'n Shake menu prices](/steak-n-shake-menu-prices/) for another thin steakburger, or [Dairy Queen menu prices](/dairy-queen-menu-prices/) and [Five Guys menu prices](/five-guys-menu-prices/).
""")
