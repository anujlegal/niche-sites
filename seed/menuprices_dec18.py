import re
src=open("/home/claude/niche-sites/seed/menuprices_dec16.py").read().split('\npage("hardees')[0].replace('D="2026-12-16"','D="2026-12-18"')
exec(src)

page("steak-n-shake-menu-prices","Steak 'n Shake menu prices: a cheeseburger with crisp-edged beef, thin fries and a vanilla milkshake on a diner table",
"Steak 'n Shake Menu Prices 2026: Burgers, Combos and Shakes","Steak 'n Shake",
"Steak 'n Shake menu prices for 2026: steakburgers from $7.29, combos from $11.09, milkshakes from $6.49, plus fries, chili and how prices vary by city.",
"Burger chains",
"On the DoorDash menu checked in December 2026, a Single Steakburger with Cheese costs $7.29, the Original Double with Cheese is $8.19 and its combo is $11.99. Classic milkshakes are $6.49 and beef tallow fries start at $2.99. These are estimated delivery prices. They vary by restaurant, and ordering at the counter may cost less.",
[("What is the cheapest burger at Steak 'n Shake?","The Single Steakburger with Cheese, at $7.29 on the DoorDash estimate we checked. Adding a second patty takes it to $8.19, which is only 90 cents more."),
("How much is a milkshake at Steak 'n Shake?","Vanilla, chocolate and strawberry were $6.49, and cookie or candy flavours were $7.19. The Las Vegas restaurant charged more, at $7.45 for a classic and $8.45 for a specialty shake."),
("Does Steak 'n Shake take Bitcoin?","Yes. The chain began accepting Bitcoin in May 2025 over the Lightning Network. It also sells a Bitcoin Steakburger, which was $9.19, or $14.39 as a meal."),
("What are Steak 'n Shake fries cooked in?","Beef tallow. The chain dropped seed oils for tallow in 2025, according to the International Business Times, so the fries are not vegetarian.")],
[("DoorDash: Steak 'n Shake menu, estimated prices (checked Dec 2026)","https://www.doordash.com/business/steak-n-shake-6731/menu/"),
("DoorDash: Steak 'n Shake, Saint Clairsville OH (Oct 2026)","https://www.doordash.com/store/steak-n-shake-saint-clairsville-574897/"),
("DoorDash: Steak 'n Shake, Washington MO (checked Dec 2026)","https://www.doordash.com/en-NZ/store/steak-'n-shake-washington-896062/"),
("SinglePlatform: Steak 'n Shake, South Point, Las Vegas menu (checked Dec 2026)","https://places.singleplatform.com/steak-n-shake-576/menu"),
("International Business Times via inkl: Steak 'n Shake launches grass-fed beef burgers (2026)","https://www.inkl.com/news/steak-n-shake-launches-grass-fed-beef-burgers-nationwide-in-maha-menu-overhaul-as-price-questions-linger"),
("Benzinga via Yahoo Finance: Steak 'n Shake adds to its Bitcoin (20 Jan 2026)","https://finance.yahoo.com/news/burger-chain-steak-n-shake-143109420.html")],
f"""
We couldn't find a national price list from Steak 'n Shake. The main tables here use DoorDash's general menu, which DoorDash says is an estimate that varies by store. We then compare it with three named restaurants.

## How much are Steak 'n Shake burgers?

{table(["Steakburger","Burger only","Combo"],[
["<b>Single with Cheese</b>","$7.29","$11.09"],
["<b>Original Double with Cheese</b>","$8.19","$11.99"],
["<b>Double, Double Cheese</b>","$9.19","$12.89"],
["<b>Frisco Melt</b>","$10.59","$14.09"],
["<b>Triple (3x cheese)</b>","$11.29","$14.79"],
["Bacon 'n Cheese Single","$7.99","$11.49"],
["Bacon 'n Cheese Double","$10.49","$14.29"],
["Butter Double","$9.29","$12.79"],
["Garlic Double","$9.29","$12.99"],
["Bitcoin Steakburger","$9.19","$14.39 (Bitcoin Meal)"],
])}

Apart from the Bitcoin Meal, a combo adds $3.50 to $3.80 to the burger. Fries and a soft drink start at $2.99 each, so buying them separately would add at least $5.98.

## How much are Steak 'n Shake milkshakes?

{table(["Milkshake","Price"],[
["<b>Vanilla, Chocolate or Strawberry</b>","$6.49"],
["Banana","$6.99"],
["Birthday Cake","$6.99"],
["OREO Cookies 'n Cream","$7.19"],
["OREO Mint","$7.19"],
["OREO M&M","$7.19"],
["Chocolate Chip Cookie Dough","$7.19"],
["Orange Dreamsicle Freeze","$7.19"],
])}

The menu doesn't show shake sizes, so check the cup size before you order if that matters to you.

## How much are fries, chili and drinks?

{table(["Item","Price"],[
["<b>Beef Tallow Fries</b>","from $2.99"],
["Beef Tallow Tots","from $3.19"],
["Beef Tallow Onion Rings","from $3.99"],
["Cheese Fries","from $4.29"],
["Chili Cheese Fries","from $6.29"],
["Chili, cup or bowl","from $4.99"],
["Chili Mac","$7.29"],
["Chili 5-Way","$8.29"],
["Soft drinks, lemonade or iced tea","$2.99"],
["Frisco, ranch or BBQ sauce","$0.60"],
])}

## Why do Steak 'n Shake prices change by city?

Each restaurant has its own menu prices. Here is the same order in three places:

{table(["Combo","DoorDash estimate","Saint Clairsville, OH","Washington, MO"],[
["Frisco Melt","$14.09","$14.59","$14.89"],
["Garlic Double","$12.99","$13.49","$13.79"],
["Bacon 'n Cheese Double","$14.29","$14.79","$14.79"],
["Triple (3x cheese)","$14.79","$15.29","$15.49"],
])}

The South Point casino restaurant in Las Vegas has a different menu. A Single Steakburger was $7.75, a Double 'n Cheese $9.75, and the Frisco Melt with fries $11.95. Small beef tallow fries were $3.45 and a large was $4.45.

## What changed at Steak 'n Shake in 2026?

The International Business Times reported that every location switched to grass-fed, grass-finished beef on June 1. The company did not say whether burgers would cost more because of it. Tallow has replaced seed oils in the fryers since 2025, and you can now buy jars of it: $12.99 for 14 oz, or $16.99 for the wagyu version.

## How can I spend less at Steak 'n Shake?

- **Order the combo if you want fries and a drink.** It saves about $2 over buying each one.
- **Choose the Double over the Single.** The extra patty costs 90 cents.
- **Share the shake.** It costs nearly as much as a burger.
- **Compare the pickup price.** DoorDash says delivery and pickup prices can differ.

## How does it compare with other burger chains?

See our pages for [Five Guys menu prices](/five-guys-menu-prices/), [Shake Shack menu prices](/shake-shack-menu-prices/) and [Whataburger menu prices](/whataburger-menu-prices/).
""")

page("dutch-bros-menu-prices","Dutch Bros menu prices: an iced latte, a blended mocha with whipped cream and a red iced energy drink in plain cups",
"Dutch Bros Menu Prices 2026: Coffee, Rebel and Freeze","Dutch Bros",
"Dutch Bros menu prices for 2026 from Austin and San Diego: lattes from $4.45, a Rebel at $4.75, kids drinks from $2.55, cup sizes and the holiday menu.",
"Coffee and donuts",
"At Dutch Bros in Austin, Texas in July 2026, a small iced latte was $4.45, a 16 oz hot Americano $3.25, a 16 oz Rebel energy drink $4.75 and a 16 oz mocha Freeze $4.95. San Diego cost more, with a small hot latte at $4.85 in January 2026. Prices vary by location, so check the app for your stand.",
[("What is the cheapest drink at Dutch Bros?","A kids hot cocoa, at $2.55 in the San Diego area in January 2026. For coffee, the lowest price we found was $3.25 for a 16 oz hot Americano in Austin."),
("How much is a Golden Eagle at Dutch Bros?","In the San Diego area a small was $5.65 hot and $6.05 cold in January 2026. Expect a different price in states where Dutch Bros charges less."),
("Is Dutch Bros cheaper than Starbucks?","It was in Austin in July 2026. The Takeout compared similar 16 oz drinks and Dutch Bros came out 80 cents to $1 lower each time."),
("Does Dutch Bros sell food?","Yes, though the choice depends on the shop. Austin listed egg and cheese breakfast sliders at $3.25, banana bread at $3.75 and cake pops at $2.95.")],
[("The Takeout: How far $20 will take you at Dutch Bros vs Starbucks (7 Jul 2026)","https://www.thetakeout.com/2206342/dutch-bros-starbucks-twenty-bucks/?zsource=aol"),
("Tasting Table: The 9 best Dutch Bros drinks under $5 (3 Jan 2026)","https://www.tastingtable.com/2063121/best-dutch-bros-drinks-under-5-dollars"),
("Mashed: Dutch Bros vs Starbucks drink sizes (12 May 2026)","https://www.mashed.com/2166571/starbucks-vs-dutch-bros-drink-sizes/"),
("Dutch Bros via PR Newswire: Holiday lineup (1 Nov 2026)","https://www.morningstar.com/news/pr-newswire/20261101sf82897/dutch-bros-unwraps-its-most-festive-holiday-lineup-yet")],
f"""
We didn't find a national Dutch Bros price list, and what you pay depends on where you are. The prices below come from two cities where a food writer checked the menu in 2026.

## How much is coffee at Dutch Bros?

{table(["Drink","Size","Price","Where and when"],[
["<b>Hot Americano</b>","Medium, 16 oz","$3.25","Austin, Jul 2026"],
["<b>Iced latte</b>","Small, 16 oz","$4.45","Austin, Jul 2026"],
["<b>Hot latte</b>","Small, 12 oz","$4.85","San Diego area, Jan 2026"],
["Hot oat milk latte","Small, 12 oz","$4.85","San Diego area, Jan 2026"],
["Toasted cold brew, served hot","Small, 12 oz","$4.85","San Diego area, Jan 2026"],
["Toasted cold brew, served hot","Medium, 16 oz","$4.95","San Diego area, Jan 2026"],
["Golden Eagle, hot","Small, 12 oz","$5.65","San Diego area, Jan 2026"],
["Mocha Freeze (blended)","Small, 16 oz","$4.95","Austin, Jul 2026"],
])}

Adding vanilla to the Austin latte cost 50 cents.

## How much is a Dutch Bros Rebel?

A 16 oz Vampire Slayer Rebel was **$4.75** in Austin in July 2026. Adding strawberry was 70 cents, which made it $5.45. Rebel is the chain's own energy drink, and you can have it iced or blended.

## How much are tea, chai, soda and kids drinks?

All of these are from the San Diego area in January 2026.

{table(["Drink","Size","Price"],[
["Hot chai latte","Small","$4.95"],
["Earl Grey tea","Small","$4.25"],
["Earl Grey tea","Medium","$4.65"],
["Vanilla shake","Small","$4.95"],
["Vanilla shake","Kids","$3.55"],
["Hot cocoa","Kids","$2.55"],
["Hot cocoa","20 oz","$4.15"],
["Fizz","Kids","$3.15"],
])}

## What sizes does Dutch Bros have?

{table(["Size","Hot","Cold or blended"],[
["Kids","10 oz","10 oz"],
["Small","12 oz","16 oz"],
["Medium","16 oz","24 oz"],
["Large","24 oz","32 oz"],
["Extra large","32 oz","44 oz"],
])}

A small cold drink at Dutch Bros holds 16 oz, the same as a Starbucks grande. Keep that in mind when you compare prices.

## Is Dutch Bros cheaper than Starbucks?

Yes, in the one direct comparison we found. The Takeout checked both online menus in Austin in July 2026:

{table(["Order","Dutch Bros","Starbucks","Difference"],[
["Hot Americano, 16 oz","$3.25","$4.25","$1.00"],
["Iced latte, 16 oz","$4.45","$5.25","$0.80"],
["Blended mocha, 16 oz","$4.95","$5.95","$1.00"],
["Strawberry energy drink, 16 oz","$5.45","$6.25","$0.80"],
["Cake pop","$2.95","$3.45","$0.50"],
["Banana bread","$3.75","$4.75","$1.00"],
])}

The drinks are similar but not identical, and tax and tip are not included.

## What food does Dutch Bros sell?

In Austin, a breakfast slider with egg, cheese and sausage or bacon was $3.25, banana bread was $3.75, a cake pop was $2.95 and a muffin top was about $3. Not every shop sells all of them.

## What is on the Dutch Bros holiday menu in 2026?

The holiday drinks arrived on November 1 at all 1,225 or more shops and are sold while supplies last. Dutch Bros did not announce prices.

- **Merry Magic (new):** a Rebel, a Myst Energy Refresher or a lemonade.
- **Sprinkle Cookie (new):** a Freeze, iced latte or iced chai.
- **Candy Cane:** a mocha, Freeze, cold brew or hot cocoa.
- **Hazelnut Truffle:** a hot or iced mocha, or a Freeze.
- **Holiday Sugar Cookie Cake Pop (new).**

## Where else can I check coffee prices?

Compare it with our [Starbucks menu prices](/starbucks-menu-prices/), [Dunkin' menu prices](/dunkin-menu-prices/) and [Krispy Kreme menu prices](/krispy-kreme-menu-prices/).
""")

page("cava-menu-prices","Cava menu prices: a Mediterranean grain bowl with grilled chicken, saffron rice, hummus, feta, cucumber and pita chips",
"Cava Menu Prices 2026: Bowls, Pitas, Sides and Kids Meals","Cava",
"Cava menu prices for 2026: chicken bowls around $13 to $14.50 on DoorDash, steak and salmon bowls, pitas, dips, drinks and the kids meal, by city.",
"Sandwich chains",
"A chicken and rice bowl at Cava costs about $13.10 to $14.45 on DoorDash, depending on the city. Steak bowls run from about $17 to $19, a basic pita is $13.71 and the kids meal is $8.55. These are delivery prices seen in 2026. Cava says it did not raise base bowl or pita prices in its January 2026 increase.",
[("How much is a steak bowl at Cava?","Steak + Harissa was $17.04 in Birmingham, $18.51 in Miami and $19.00 in Mission, Kansas on DoorDash in 2026. That is about $4 to $4.60 more than the chicken bowl at the same restaurant."),
("How much is the Cava kids meal?","$8.55 on DoorDash's general Cava menu in October 2026. It is the lowest-priced full meal on that menu."),
("Did Cava raise prices in 2026?","Slightly. Prices went up about 1.4% in January, mainly on sides, drinks and premium add-ons such as steak. The company said no more increases were planned for the year."),
("How much do people usually spend at Cava?","The average check was $16.05 in 2025, according to Technomic data quoted by Restaurant Business. Chipotle's was $17.35 and Sweetgreen's was $16.80.")],
[("DoorDash: CAVA menu, estimated prices (Oct 2026)","https://www.doordash.com/business/cava-52234/menu/"),
("DoorDash: CAVA, Mission KS (checked Dec 2026)","https://www.doordash.com/store/cava-mission-27655151/"),
("DoorDash: CAVA, Miami (checked Dec 2026)","https://www.doordash.com/en/store/cava-miami-34878973/"),
("DoorDash: CAVA, Birmingham (checked Dec 2026)","https://www.doordash.com/en-NZ/store/cava-birmingham-24058179/"),
("Restaurant Business: Cava proves keeping menu prices down can drive traffic (20 May 2026)","https://www.restaurantbusinessonline.com/operations/cava-proves-keeping-menu-prices-down-can-drive-traffic-without-harming-margins"),
("Restaurant Dive: Cava Q3 2026 results (4 Nov 2026)","https://www.restaurantdive.com/news/cava-q3-2026-comps-growth-moderates-price-mix-traffic/873779/")],
f"""
Cava prices depend on the restaurant and the protein you pick. The prices here are from DoorDash, where restaurants set their own delivery prices. We couldn't verify in-store prices, so check the Cava app before you go.

## How much is a Cava bowl?

{table(["Restaurant","Chicken + Rice","Build-your-own grains bowl","Steak + Harissa"],[
["Birmingham","$13.10","$13.10","$17.04"],
["DoorDash general menu","$13.71","not listed","$17.84"],
["Miami","$13.96","$13.96","$18.51"],
["Mission, KS","$14.45","$14.45","$19.00"],
])}

Build-your-own prices are starting prices. Premium proteins and extras add to the total.

## How much are Cava's set bowls and pitas?

These are from DoorDash's general Cava menu, recorded in October 2026. DoorDash calls them estimates.

{table(["Item","Starting price"],[
["<b>Chicken + Rice bowl</b>","$13.71"],
["<b>Falafel Crunch bowl</b>","$13.71"],
["<b>Greek Salad</b>","$13.71"],
["<b>Greek Chicken pita</b>","$13.71"],
["Build-your-own pita","$13.71"],
["Steak + Harissa bowl","$17.84"],
["Steak + Feta pita","$17.84"],
["Greek Goddess Steak Salad","$17.84"],
["Salmon + Yogurt Dill bowl","$18.57"],
["Greek Goddess Salmon","$18.57"],
["Pomegranate Glazed Salmon","$21.71"],
["Kids Meal","$8.55"],
])}

Chicken and falafel cost the same here. Steak adds $4.13 and salmon adds $4.86.

## How much are Cava sides, dips and drinks?

{table(["Item","Starting price"],[
["Classic or Harissa BBQ Pita Chips","$3.26"],
["Side Pita","$2.64"],
["Side Hummus or Red Pepper Hummus","$4.00"],
["Side Tzatziki or Harissa","$4.00"],
["Side Roasted Eggplant","$4.24"],
["Side Crazy Feta","$4.86"],
["Lemonades and iced tea","$3.63"],
["Spindrift or Open Water","$3.26"],
["Salted Chocolate Oat Cookie","$4.00"],
["Greyston Brownie or Blondie","$3.38"],
])}

A chicken bowl, pita chips and a lemonade come to $20.60 before tax, fees and tip.

## Is Cava raising prices?

Only a little. Cava put prices up by about 1.4% in January 2026, and executives said the base bowl and pita stayed the same. The finance chief said in November that the increase mostly hit sides such as pita chips, drinks and premium add-ons such as steak.

## How do I keep a Cava order cheap?

- **Choose chicken or falafel.** Steak and salmon cost over $4 more.
- **Skip the separate dip.** Pick your spreads inside the bowl before paying about $4 for a side.
- **Order the kids meal** for a small appetite. It was more than $5 cheaper than a bowl.
- **Check the pickup price** in Cava's own app, since the delivery menu can be higher.

## What are the alternatives to Cava?

For other build-your-own meals, see [Chipotle menu prices](/chipotle-menu-prices/) and [Panda Express menu prices](/panda-express-menu-prices/). For soup, salads and sandwiches, try [Panera Bread menu prices](/panera-bread-menu-prices/).
""")
