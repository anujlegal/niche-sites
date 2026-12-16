import re
src=open("/home/claude/niche-sites/seed/menuprices_dec16.py").read().split('\npage("hardees')[0].replace('D="2026-12-16"','D="2026-12-17"')
exec(src)

page("krispy-kreme-menu-prices","Krispy Kreme menu prices: an open box of glazed ring doughnuts beside a cup of black coffee on a marble counter",
"Krispy Kreme Menu Prices 2026: Dozens, Coffee and Deals","Krispy Kreme",
"Krispy Kreme menu prices for 2026: what an Original Glazed dozen costs, DoorDash prices by pack, coffee prices, holiday dozens and the December 18 freebie.",
"Coffee and donuts",
"An Original Glazed dozen at Krispy Kreme costs roughly $17, according to an Allrecipes report from December 2026, and about $22.29 on DoorDash. A create-your-own dozen was $19 and the holiday dozens were $20.99 to $21.99. Krispy Kreme publishes no national price list, so your shop may charge more or less.",
[("Is the Krispy Kreme $1 dozen still available?","No. Day of the Dozens ran on Saturday, December 12, 2026 only, and it needed a regular-price dozen first. It is an annual offer tied to 12/12."),
("How do I get a free Krispy Kreme doughnut in December 2026?","Wear a holiday sweater to a participating US shop on Friday, December 18. You can pick one Original Glazed or one Classic Assorted Ring doughnut, with no purchase, while supplies last."),
("Why is Krispy Kreme more expensive on DoorDash?","The delivery menu has its own prices, and DoorDash adds fees on top. In our comparison an Original Glazed dozen was about $5 more on DoorDash than the Allrecipes estimate, so check the pickup price first."),
("Does Krispy Kreme sell half dozens?","The DoorDash menu lists packs of 3 and 6 as well as a dozen, in Original Glazed or build-your-own. The 6-pack costs much more per doughnut than the dozen.")],
[("Krispy Kreme: Day of the Dozens press release (9 Dec 2026)","https://investors.krispykreme.com/news-releases/news-release-details/more-merrier-krispy-kremer-brings-back-annual-day-dozens-offer"),
("Allrecipes via Yahoo: Krispy Kreme is giving away free doughnuts (11 Dec 2026)","https://www.yahoo.com/lifestyle/food-drink/articles/krispy-kreme-giving-away-free-190000471.html"),
("DoorDash: Krispy Kreme menu, estimated prices (checked Dec 2026)","https://www.doordash.com/en/business/krispy-kreme-1164/menu"),
("DoorDash: Krispy Kreme, Denver (checked Dec 2026)","https://www.doordash.com/store/krispy-kreme-denver-222970/"),
("Totally The Bomb: Krispy Kreme Christmas doughnuts explained (14 Dec 2026)","https://totallythebomb.com/krispy-kreme-christmas-doughnuts-2026/")],
f"""
Krispy Kreme lets each shop set its own prices and does not print a national list. Below are the prices Allrecipes reported this month and the delivery prices we found on DoorDash.

## How much is a dozen Krispy Kreme doughnuts?

{table(["Dozen","Reported by Allrecipes","DoorDash menu"],[
["<b>Original Glazed dozen</b>","roughly $17","$22.29"],
["<b>Create or build your own dozen</b>","$19","$25.59"],
["<b>Rudolph Christmas Dozen</b>","$20.99 to $21.99","$33.09 (Denver)"],
["<b>Holiday Seasonal Dozen</b>","$20.99 to $21.99","not checked"],
["Classic Assorted Dozen","not found","$25.59"],
["Signature Assorted Dozen","not found","$28.29"],
["Double Original Glazed Bundle","not found","$35.99"]])}

The Allrecipes figures date from December 11, 2026, and the $17 is the writer's own rough estimate. The DoorDash figures are starting prices that DoorDash says are estimated from your location and can vary by store.

## How much is Krispy Kreme in different cities?

Prices move by city. On DoorDash, the Denver shop listed the Original Glazed dozen at $23.59 and the Build Your Own dozen at $27.69 in December 2026. The general DoorDash menu showed $22.29 and $25.59 for the same two boxes.

## How much are 3 or 6 Krispy Kreme doughnuts?

{table(["Pack","DoorDash price from","Per doughnut"],[
["3 Original Glazed","$7.99","$2.66"],
["6 Original Glazed","$15.89","$2.65"],
["12 Original Glazed","$22.29","$1.86"],
["3 Build Your Own","$9.69","$3.23"],
["6 Build Your Own","$19.39","$3.23"],
["12 Build Your Own","$25.59","$2.13"],
["10 Original Glazed Doughnut Dots","$5.69","$0.57"],
["24 Original Glazed Doughnut Dots","$10.09","$0.42"]])}

The dozen is the better buy. On this menu, going from 6 to 12 Original Glazed adds $6.40, which is little more than $1 for each extra doughnut.

## How much is coffee at Krispy Kreme?

{table(["Drink","DoorDash price from"],[
["Classic Brewed Coffee","$3.79"],
["Iced Coffee with Milk","$3.99"],
["Iced Latte","$5.29"],
["Frozen Caramel Mocha Specialty Latte","$5.89"],
["Classic Coffee Brew Box","$26.99"]])}

## What are the Krispy Kreme Christmas doughnuts for 2026?

**Rudolph collection:** three new doughnuts, Rudolph, Bumble and Sam the Snowman, plus the returning Santa Belly. Krispy Kreme says only that it is here for a limited time. Totally The Bomb reports it ends on December 24.

**Holiday Seasonal collection:** Hot Cocoa (made with Ghirardelli Hot Cocoa), Sugar Cookie and Caramel Toffee Cheesecake, along with a Sugar Cookie Latte. No end date has been given.

## What Krispy Kreme deals are on in December 2026?

| Offer | Date | Terms |
| --- | --- | --- |
| Free doughnut for a holiday sweater | Friday, December 18 | One per guest at participating US shops, no purchase, while supplies last |
| $1 Original Glazed dozen with a regular-price dozen | Ended December 12 | Two per guest in the shop, one online with a code |

The $1 deal was a good example of how to read the maths: with the reported $17 dozen, two boxes came to about $18.

## How can I spend less at Krispy Kreme?

- **Buy the dozen** if you want more than six. The price per doughnut drops by almost a third on the menu we checked.
- **Pick up in the shop** and skip delivery prices and fees.
- **Choose Original Glazed.** It is the cheapest dozen, and mixed or seasonal boxes cost more.

Comparing coffee runs? See [Dunkin' menu prices](/dunkin-menu-prices/) and [Starbucks menu prices](/starbucks-menu-prices/).
""")

page("checkers-menu-prices","Checkers menu prices: a cheeseburger with lettuce and tomato beside a pile of seasoned fries on brown paper",
"Checkers and Rally's Menu Prices 2026: Value Menu and Combos","Checkers and Rally's",
"Checkers and Rally's menu prices for 2026: the seven-item Cha-Ching Menu under $2, the $4 Meal Deal, Big Buford combo prices in four cities and what's new.",
"Burger chains",
"Seven items at Checkers and Rally's cost under $2 each on the Cha-Ching Menu, which launched on November 10, 2026, though some markets charge up to just under $2.50. The Unbeatable Meal Deal was announced at $4, or $5 in select markets. On DoorDash, a Big Buford Combo started from $11.39 to $13.79 in the four cities we checked.",
[("Are Checkers and Rally's the same restaurant?","They are one company with two names, and they share the same deals and menu launches. Which name you see depends on where you live."),
("Is the Big Buford on the under $2 menu?","No. The Cha-Ching Menu has the All American Cheeseburger and the Smokehouse Cheddar Burger. The Big Buford is sold at its regular price."),
("When does the Cha-Ching Menu end?","Checkers and Rally's has not given an end date. The launch was tied to the 2026 holiday season, so check the app or the menu board before you count on it."),
("Is the $4 Meal Deal available everywhere?","No. It was announced for participating restaurants nationwide, and some markets sell it for $5. The company did not name those markets.")],
[("Checkers & Rally's via PR Newswire: Under $2 Cha-Ching Menu (10 Nov 2026)","https://www.prnewswire.com/news-releases/checkers--rallys-launches-new-under-2-cha-ching-menu-bringing-big-flavor-and-big-savings-to-the-holiday-season-302934290.html"),
("Checkers & Rally's via PR Newswire: Unbeatable Meal Deal (16 Jul 2026)","https://www.prnewswire.com/news-releases/checkers--rallys-doubles-down-on-value-with-unbeatable-meal-deal-and-bold-menu-innovations-302827714.html"),
("Food World News: seven-item under $2 menu (18 Nov 2026)","https://www.foodworldnews.com/articles/81920/20261118/checkers-rallys-under-2-cha-ching-menu.htm"),
("Allrecipes via Yahoo: new value menu (11 Nov 2026)","https://www.yahoo.com/lifestyle/articles/fast-food-chain-100-times-210000373.html"),
("DoorDash: Checkers & Rally's, Suwanee GA (checked Dec 2026)","https://www.doordash.com/store/checkers-&-rallys-620905/"),
("DoorDash: Checkers & Rally's, East Point GA (checked Dec 2026)","https://www.doordash.com/store/382301"),
("DoorDash: Checkers & Rally's, Mobile AL (checked Dec 2026)","https://www.doordash.com/en/store/checkers-&-rallys-mobile-448364/"),
("DoorDash: Checkers & Rally's, Pennsauken NJ (checked Dec 2026)","https://www.doordash.com/store/checkers-&-rallys-pennsauken-township-792348/")],
f"""
Checkers and Rally's run the same value menus under two names, with almost 700 restaurants between them. Prices vary by restaurant, so this page separates the company's announced deals from the delivery prices we found city by city.

## What is on the Checkers $2 menu?

The Cha-Ching Menu has seven items, each priced under $2 at participating restaurants and under $2.50 in select markets:

{table(["Cha-Ching Menu item","Announced price"],[
["<b>Smokehouse Cheddar Burger</b> (new)","under $2"],
["<b>All American Cheeseburger</b>","under $2"],
["<b>8-Piece Chicken Bites</b>","under $2"],
["<b>Grilled Hot Dog</b>","under $2"],
["Value Fry","under $2"],
["Apple Pie","under $2"],
["Value Soft Drink","under $2"]])}

The price is for each item, not for a meal. A burger, fry and drink from this list come to under $6 where the $2 price applies, or under $7.50 where the limit is $2.50. Allrecipes reported the Smokehouse Cheddar Burger at $1.99, but the company's release does not print a price for each item.

## How much is the Checkers Meal Deal?

The Unbeatable Meal Deal launched on July 16, 2026 at **$4**, or **$5 in select markets**. It comes with:

- one main: Loaded Tender Wrap, Spicy Chicken Sandwich or Classic Burger
- a Value Fry
- 8-piece Chicken Bites
- a 16-ounce small drink

No end date was announced. If your restaurant still has it, it beats building the same order from the Cha-Ching Menu, because four separate items could come to nearly $8.

## How much is a Big Buford combo?

These are DoorDash starting prices seen in December 2026. Delivery prices can be higher than the drive-thru.

{table(["Restaurant","Big Buford Combo","Baconzilla Combo","Choose Two and Save Combo"],[
["Mobile, AL","$11.39","$12.59","$3.69"],
["East Point, GA","$11.39","$12.59","$3.69"],
["Suwanee, GA","$13.19","$14.39","$4.89"],
["Pennsauken Township, NJ","$13.79","$14.99","$4.29"]])}

The same Big Buford Combo costs $2.40 more in Pennsauken than in Mobile. In every city we checked, the Baconzilla Combo was $1.20 more than the Big Buford Combo.

## Other Checkers and Rally's prices

{table(["Item","Price from","Where"],[
["Big Buford, burger only","$8.39","Suwanee, GA, DoorDash"],
["Triple Baconzilla Combo","$15.59","Suwanee, GA, DoorDash"],
["Smoky BBQ Bacon Buford Combo","$12.39","East Point, GA, DoorDash"],
["20 Piece Classic Wings","$24.09","East Point, GA, DoorDash"],
["Classic Burger Combo","$7.09","Mobile, AL, DoorDash"],
["Fry Lover's Double Combo","$8.39","Mobile, AL, DoorDash"],
["Spicy Chicken Sandwich Combo","$10.79","Pennsauken, NJ, DoorDash"],
["Cheesy Potato Bites, 5-piece","$2.99","Company launch price, Jul 2026"]])}

## What is new at Checkers and Rally's?

- **Smokehouse Cheddar Burger:** added in November 2026 as part of the Cha-Ching Menu.
- **Loaded Tender Wrap:** a chicken tender with cheddar, bacon and ranch in a flour tortilla, added in July 2026.
- **Cheesy Potato Bites:** breaded potato and cheddar bites, added in July 2026.
- **Super Loaded Buford:** brought back in July 2026. The release gave no price for it.

## What is the cheapest way to eat at Checkers?

1. Ask for the $4 or $5 Meal Deal first. It has the most food for the money.
2. If it has ended, order two or three Cha-Ching items in place of a combo.
3. Order at the restaurant. The under $2 price is for participating restaurants, and we could not confirm it on the DoorDash pages we opened.

For more burger value menus, see [Wendy's menu prices](/wendys-menu-prices/), [Burger King menu prices](/burger-king-menu-prices/) and [White Castle menu prices](/white-castle-menu-prices/).
""")

page("firehouse-subs-menu-prices","Firehouse Subs menu prices: a toasted sub with turkey, ham, melted cheese, lettuce and tomato cut in half on a wooden board",
"Firehouse Subs Menu Prices 2026: Subs, Combos and Deals","Firehouse Subs",
"Firehouse Subs menu prices for 2026: Hook & Ladder and other sub prices in four places, combo and side prices, the $8.59 sub of the day and member coupons.",
"Sandwich chains",
"Most Firehouse Subs sandwiches cost about $11 to $13 on delivery menus. The Hook & Ladder was $11.60 in Columbus, Ohio in July 2026, with a combo at $16.30, and $13.50 on DoorDash in Mesa, Arizona in December. A cheaper option is the sub of the day, listed at $8.59 in most locations in October 2026.",
[("How much is a medium sub at Firehouse Subs?","EatDrinkDeals puts the Chicken Parmesan Meatball Sub at around $10 for a medium most of the time. Delivery menus usually start higher, at roughly $11 to $13 for the well-known subs."),
("What is the Firehouse Subs sub of the day?","It is one set sub at a lower price each day, $8.59 in most locations as of October 2026. Monday is the Firehouse Meatball and Wednesday is the New York Steamer, for example."),
("How much is a kids meal at Firehouse Subs?","EatDrinkDeals says small subs and kids meals start at around $6. DoorDash showed a Kids Smoked Turkey Combo from $7.20 in December 2026."),
("Do you need to join rewards for Firehouse Subs coupons?","For the main ones, yes. The 2 medium subs for $14 and four meals for $40 coupons were listed as rewards member offers, so check the Offers tab in the app before you order.")],
[("EatDrinkDeals: Firehouse Subs deals (updated 5 Oct 2026)","https://www.eatdrinkdeals.com/firehouse-subs-coupons/"),
("FastFoodMenuPrices: Firehouse Subs, Columbus OH delivery menu (Jul 2026)","https://fastfoodmenuprices.com/firehouse-subs-prices/"),
("DoorDash: Firehouse Subs menu, estimated prices (checked Dec 2026)","https://www.doordash.com/en/business/Firehouse-Subs-2764/menu"),
("DoorDash: Firehouse Subs, Mesa AZ (checked Dec 2026)","https://www.doordash.com/store/firehouse-subs-mesa-88486/"),
("DoorDash: Firehouse Subs, Franklin NC (checked Dec 2026)","https://www.doordash.com/en/store/firehouse-subs-franklin-31914723/")],
f"""
Firehouse Subs prices depend on the restaurant, and delivery menus usually cost more than the counter. We list where and when each price was seen, so you can judge how close it is to your own shop.

## How much is a Hook & Ladder at Firehouse Subs?

{table(["Where","Hook & Ladder","Italian","Source and date"],[
["DoorDash general menu","$11.05","$11.05","Estimate, Dec 2026"],
["Columbus, OH","$11.60","$11.85","Delivery menu, Jul 2026"],
["Franklin, NC","$11.65","$11.85","DoorDash, Dec 2026"],
["Mesa, AZ","$13.50","$13.65","DoorDash, Dec 2026"]])}

That is a gap of $2.45 for the same sub between the lowest and highest menu. These are starting prices, and the pages do not say which size they cover.

## How much are Firehouse Subs sandwiches and combos?

All of these come from one restaurant's delivery menu in Columbus, Ohio, recorded in July 2026. The site that published them notes that in-store prices are often lower.

{table(["Sub","Sub only","Combo"],[
["<b>Hook & Ladder</b>","$11.60","$16.30"],
["<b>Firehouse Meatball</b>","$11.60","$16.30"],
["<b>Italian</b>","$11.85","$16.55"],
["<b>Firehouse Steak & Cheese</b>","$12.35","$17.05"],
["<b>Smokehouse Beef & Cheddar Brisket</b>","$13.15","$17.85"],
["Firehouse Hero","$12.60","$17.30"],
["New York Steamer","$11.95","$16.65"],
["Engineer","$11.95","$16.65"],
["Turkey Bacon Ranch","$11.95","$16.65"],
["Club on a Sub","$11.70","$16.40"],
["Jamaican Jerk Turkey","$11.60","$16.30"],
["Tuna Salad","$11.45","$16.15"],
["Veggie","$10.65","$15.35"]])}

Every combo on that menu costs $4.70 more than the sub. Chips were $2.20 and a bottled soda $3.65, so buying them separately would cost $5.85.

## How much are sides, salads and chili?

{table(["Item","Price","Source"],[
["Firehouse Salad, plain","$7.80","Columbus, Jul 2026"],
["Hook & Ladder Salad","$12.35","Columbus, Jul 2026"],
["Mac & Cheese","$5.75","Columbus, Jul 2026"],
["Cup of Firehouse Chili","$4.55","DoorDash estimate, Dec 2026"],
["Bowl of Firehouse Chili","$6.00","DoorDash estimate, Dec 2026"],
["Brownie","$2.40 to $3.00","Both menus"],
["Cookie","$1.55 to $1.85","Both menus"],
["Chips","$2.05 to $2.20","Both menus"]])}

## What is the Firehouse Subs sub of the day?

EatDrinkDeals listed one sub a day at **$8.59 in most locations** in October 2026:

| Day | Sub |
| --- | --- |
| Monday | Firehouse Meatball |
| Tuesday | Turkey Bacon Ranch |
| Wednesday | New York Steamer |
| Thursday | Spicy Cajun Chicken |
| Friday | Jamaican Jerk Turkey |
| Saturday | Club on a Sub |
| Sunday | Italian |

## What Firehouse Subs coupons are there?

The same October 2026 page listed these for rewards members. Coupons change often, so confirm them in the app:

- **2 medium subs for $14, or 2 large for $20.** That is $7 a medium, the best price per sub we found.
- **Four meals for $40.**
- **25% off your order after 6 pm.**
- **A free medium sub on your birthday** if you are registered.

## Is the Thanksgiving Turkey Sub still available?

It was due to run through the end of December while supplies last. In December 2026 DoorDash showed it at $14.40 in Franklin, North Carolina and $16.25 in Mesa, Arizona.

## How does Firehouse Subs compare with other sub shops?

See our pages for [Jersey Mike's menu prices](/jersey-mikes-menu-prices/), [Jimmy John's menu prices](/jimmy-johns-menu-prices/) and [Subway menu prices](/subway-menu-prices/).
""")
