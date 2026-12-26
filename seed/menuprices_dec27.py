import yaml
OUT="/home/claude/niche-sites/sites/menuprices/content/"
DATE="2026-12-27"
def page(slug,alt,title,lt,desc,cat,answer,faq,sources,body):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":cat,"answer":answer,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":[{"title":t,"url":u} for t,u in sources],"date":DATE}
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+body.strip()+"\n"
    assert "\u2014" not in text and "\u2013" not in text
    open(OUT+slug+".md","w").write(text)
    print(slug,"title",len(title),"desc",len(desc),"answer",len(answer.split()),"words",len(body.split()))

def table(rows,h=("Item","Price")):
    return "| %s | %s |\n| --- | --- |\n"%h+"\n".join("| %s | %s |"%r for r in rows)

MX_ABOUT=("MenuXP: how prices are checked (official prices are read from the restaurant's own site)","https://www.menuxp.com/about")
MX_SLIM=("MenuXP: Slim Chickens menu with prices from slimchickens.com, Fayetteville, AR store (checked Oct 30, 2026)","https://www.menuxp.com/slim-chickens-menu")
MX_TJ=("MenuXP: Taco John's menu with prices from tacojohns.com, Cheyenne, WY store (checked Oct 30, 2026)","https://www.menuxp.com/taco-johns-menu")
MX_TB=("MenuXP: Taco Bell specials, prices from Taco Bell's online ordering menu at 60 stores (table updated Dec 11, 2026)","https://www.menuxp.com/blog/taco-bell-deals")
TB_NEWS=("Taco Bell newsroom: Luxe Value Menu changes from January 7, 2027 (Dec 21, 2026)","https://www.tacobell.com/newsroom/luxe-value-menu-experiences")
MX_KFC=("MenuXP: KFC specials, offers checked on kfc.com for a Louisville, KY store (updated Dec 19, 2026)","https://www.menuxp.com/blog/kfc-deals")
KFC_PR=("KFC via PR Newswire: KFC expands $10 Tuesday into a weekday bucket lineup (May 4, 2026)","https://www.prnewswire.com/news-releases/kfc-expands-10-tuesday-into-a-weekday-bucket-lineup-introduces-two-new-sauces-302761613.html")

# ---------------- Slim Chickens ----------------
page("slim-chickens-menu-prices",
"Slim Chickens menu prices: crispy chicken tenders, fries, Texas toast and dipping sauces in a basket (illustrative photo)",
"Slim Chickens Menu Prices 2026: Tenders, Wings and Family Meals",
"Slim Chickens",
"Slim Chickens menu prices from its own online menu (Oct 2026): 3 tenders $5.99, 6 wings $8.99, chicken and waffles $9.69, kids meals, shakes and family packs.",
"Chicken chains",
"At the Slim Chickens in Fayetteville, Arkansas, 3 tenders cost $5.99, 5 tenders $8.79, 6 wings $8.99, a Crispy Chicken Sandwich $5.79, Chicken and Waffles $9.69 and a milkshake $4.49, from Slim Chickens' own online menu checked October 30, 2026. Family meals run $24.99 to $39.99. Prices vary by location.",
[("How much are tenders at Slim Chickens?","At the Fayetteville, Arkansas store, 3 tenders were $5.99, 5 tenders $8.79 and 7 tenders $11.59 (October 2026). Tender Bites were $5.59 for 6 and $7.79 for 10 a la carte."),
 ("How much are wings at Slim Chickens?","6 wings were $8.99 and 8 wings $10.89 on their own, or $11.99 and $13.89 as meals. A 10-wing party tray was $15.99 and a 20-wing tray $32.99."),
 ("What is the cheapest thing at Slim Chickens?","Below sauces and add-ons, the cheapest items were the Chocolate Chip Brownie at $1.99, regular fries at $2.99 and the Kids Mac at $4.99. The cheapest chicken entree was the Crispy Chicken Sandwich at $5.79."),
 ("How much is a Slim Chickens family meal?","The Grab and Go Pack was $24.99, the Southern Style Family Meal $32.99, the Picnic Pack $36.99 and the Razorbacks Tailgate Pack $39.99 at the Fayetteville store."),
 ("Are Slim Chickens prices the same everywhere?","No. These prices are from one store's online menu in its home town of Fayetteville. Franchised locations set their own prices, so check the Slim Chickens app or website for yours.")],
[MX_SLIM,MX_ABOUT],
"""
Slim Chickens is a tenders and wings chain founded in Fayetteville, Arkansas in 2003. The prices below come from Slim Chickens' own online ordering menu for the store at 1855 MLK Jr Blvd, Fayetteville, read on October 30, 2026. Prices exclude tax and can differ at other locations.

## How much are tenders and wings at Slim Chickens?

"""+table([("3 Tenders","$5.99"),("5 Tenders","$8.79"),("7 Tenders","$11.59"),("6 Wings","$8.99"),("8 Wings","$10.89"),("6 Wing Meal","$11.99"),("8 Wing Meal","$13.89"),("Chick's Meal","$8.99"),("Classic Meal","$10.29"),("Slim's Meal","$11.79"),("3 and 3 Meal","$12.99"),("Hungry Meal","$14.59"),("5 and 5 Meal","$15.69")])+"""

The meal names are Slim Chickens' own. Meals add sides and a drink, so check the app for what your store includes.

## Tender Bites, sandwiches and wraps

"""+table([("6 Piece Tender Bites","$5.59"),("10 Piece Tender Bites","$7.79"),("6 Piece Tender Bites Meal","$8.69"),("10 Piece Tender Bites Meal","$10.89"),("Crispy Chicken Sandwich","$5.79"),("Cayenne Ranch Chicken Sandwich","$6.99"),("Chicken Club Sandwich","$7.99"),("Slim's Wrap","$7.99"),("Crispy Chicken Sandwich Meal","$8.89"),("Cayenne Ranch Chicken Sandwich Meal","$9.99"),("Slim's Wrap Meal","$10.59"),("Chicken Club Sandwich Meal","$10.99")])+"""

## Chicken and waffles, mac bowls and salad

"""+table([("Waffle only","$6.69"),("Chicken and Waffles","$9.69"),("Tender Mac and Cheese Bowl Meal (or Spicy)","$9.19"),("Buffalo Mac and Cheese Bowl Meal (or Spicy)","$10.19"),("Slim's Salad","$10.59")])+"""

## Sides, sweets and drinks

"""+table([("Fries, regular / large","$2.99 / $7.29"),("Mac and Cheese, regular / large","$3.99 / $5.99"),("Potato Salad, regular / large","$3.99 / $6.59"),("Side Salad","$3.99"),("Fried Pickles, Fried Mushrooms or Fried Okra","$5.69"),("Texas Toast, 1 slice","$0.59"),("House Dipping Sauce, 2 oz","$0.49"),("Chocolate Chip Brownie","$1.99"),("Dessert jar (Cherry Cheesecake, Banana Pudding or Chocolate Brownie Pudding)","$6.99"),("Hand-spun milkshake (Oreo, chocolate, strawberry or vanilla)","$4.49"),("Fountain drink, 20 oz / 32 oz","$2.39 / $2.99"),("Gallon of tea (sweet, unsweet, peach or raspberry)","$6.99"),("Gallon of lemonade","$10.99")])+"""

## Kids meals

"""+table([("Kids Mac","$4.99"),("Kids Tender Bite Meal","$5.99"),("Kids Tender Meal","$6.19")])+"""

## Slim Chickens family meals and party trays

"""+table([("Grab and Go Pack","$24.99"),("Southern Style Family Meal","$32.99"),("Picnic Pack","$36.99"),("Razorbacks Tailgate Pack","$39.99"),("10 Wings tray","$15.99"),("10 Tenders (serves 2 to 3)","$18.99"),("20 Wings (serves 4)","$32.99"),("25 Tenders (serves 8)","$41.99"),("50 Tender Bites","$41.99"),("100 Tender Tray (serves 32)","$149.99"),("100 Wing Tray (serves 20)","$149.99")])+"""

Per piece, tenders get cheaper as you buy more: about $2.00 each for 3, $1.76 for 5, $1.68 for 25 and $1.50 on the 100 Tender Tray.

## How Slim Chickens compares

Slim Chickens' 3 tenders at $5.99 sit close to other tender chains. For the same kind of order elsewhere, see [Raising Cane's menu prices](/raising-canes-menu-prices/), [Popeyes tenders price](/popeyes-tenders-price/) and [Wingstop menu prices](/wingstop-menu-prices/). Looking for the cheapest meal on the road? Try [cheapest fast food value menus](/cheapest-fast-food-value-menus/).
""")

# ---------------- Taco John's ----------------
page("taco-johns-menu-prices",
"Taco John's menu prices: crispy tacos, a burrito and seasoned potato rounds on a tray (illustrative photo)",
"Taco John's Menu Prices 2026: Tacos, Potato Oles and $3 Deals",
"Taco John's",
"Taco John's menu prices from its own online menu (Oct 2026): crispy tacos $1.99, Taco Tuesday $1.39, burritos, Potato Oles, combos, breakfast and six-packs.",
"Mexican chains",
"At the Taco John's in Cheyenne, Wyoming, a crispy beef taco costs $1.99 ($1.39 on Taco Tuesday), a Taco Bravo $3.99, a Super Burrito $4.99, medium Potato Oles $3.69 and a Six-Pack of tacos $16.49, from Taco John's own online menu checked October 30, 2026. Online deals start at $3. Prices vary by location.",
[("How much is a taco at Taco John's?","A crispy beef or bean taco was $1.99 and a softshell $2.29 at the Cheyenne, Wyoming store in October 2026. On Taco Tuesday the beef crispy taco was $1.39 and the beef softshell $1.89."),
 ("How much are Potato Oles?","Small $3.19, medium $3.69 and large $4.19 at the Cheyenne store. Chips and nacho cheese were $2.89."),
 ("How much is a Six-Pack and a Pound at Taco John's?","The six-pack of crispy, softshell or mixed tacos was $16.49, and the six-pack of Super tacos $20.69. The menu groups these under Six-Pack and a Pound."),
 ("Does Taco John's have a value menu?","Yes. It listed $3, $5, $7 and $9 deals as online exclusives, plus value items such as the beef Nacho Crunch Burrito at $2.49 and the Four Cheese Quesadilla at $3.79. Wake Up Wednesday cut breakfast burritos to $2.99 to $4.48."),
 ("Where is Taco John's?","Taco John's started in Cheyenne, Wyoming in 1969 and has about 340 restaurants, mostly in the Midwest and Mountain West, according to MenuXP's chain profile. Prices differ between locations.")],
[MX_TJ,MX_ABOUT],
"""
Taco John's is a Mexican-style fast food chain best known for Potato Oles and the Taco Bravo. These prices come from Taco John's own online ordering menu for the restaurant at 3411 E Pershing Blvd, Cheyenne, Wyoming, read on October 30, 2026. Prices exclude tax and vary by location.

## How much are tacos at Taco John's?

"""+table([("Crispy Taco, beef or beans","$1.99"),("Softshell Taco, beef or beans","$2.29"),("Taco Tuesday beef crispy taco","$1.39"),("Taco Tuesday beef softshell taco","$1.89"),("Crispy Taco, grilled chicken / sirloin steak","$2.59 / $3.29"),("Softshell Taco, grilled chicken / sirloin steak","$2.89 / $3.59"),("Fiesta Softshell Taco, chicken / steak","$2.99 / $4.29"),("Taco Bravo, beef or beans","$3.99"),("Taco Bravo Thursday","$2.79"),("Taco Burger, beef or beans","$3.79"),("Stuffed Grilled Taco, beef or beans","$4.99"),("Crispy Chicken Taco (new)","$3.49"),("Taco Salad, beef or beans","$6.99")])+"""

## Burritos, quesadillas and bowls

"""+table([("Bean Burrito","$2.29"),("Nacho Crunch Burrito, beef","$2.49"),("Beef Burrito","$3.99"),("Combination Burrito","$3.99"),("Super Burrito","$4.99"),("Grilled Burrito","$5.29"),("Meat and Potato Burrito","$5.39"),("Western Gold Grilled Burrito (new)","$5.99"),("Boss Burrito, chicken / steak","$7.59 / $8.89"),("Four Cheese Quesadilla","$3.79"),("Four Cheese Quesadilla, chicken / steak","$5.29 / $5.79"),("Mexi Rolls, 2 / 4 / 6","$3.99 / $5.99 / $7.99"),("Super Nachos","$7.79"),("Boss Bowl, chicken / steak","$7.99 / $9.29"),("Crispy Chicken Tenders, 3 / 4 (new)","$5.79 / $7.49")])+"""

## Potato Oles and sides

"""+table([("Potato Oles, small / medium / large","$3.19 / $3.69 / $4.19"),("Chips and Nacho Cheese","$2.89"),("Refried Beans","$2.59"),("Red Rice","$2.59"),("Churro","$2.49"),("Nacho cheese, guacamole or sour cream add-on","$1.49")])+"""

## Combos

"""+table([("Four Cheese Quesadilla Combo","$7.99"),("Two Crispy Tacos Combo, beef","$8.49"),("Taco Bravo Combo, beef","$8.49"),("Two Softshell Tacos Combo, beef","$8.99"),("Super Burrito Combo","$9.59"),("Meat and Potato Burrito Combo","$9.79"),("Grilled Burrito Combo","$10.59"),("Crispy Chicken Tenders Combo, 3 tenders","$10.79"),("Western Gold Grilled Burrito Combo","$10.99"),("Two Crispy Chicken Tacos Combo","$11.99"),("Boss Burrito Combo, chicken / steak","$11.99 / $13.28")])+"""

## Breakfast

"""+table([("Junior Breakfast Burrito, bacon or sausage","$2.39"),("Scrambler Breakfast Burrito, bacon or sausage","$4.89"),("Meat and Potato Breakfast Burrito, bacon or sausage","$4.49"),("Spicy Chorizo Breakfast Burrito","$4.29"),("Wake Up Wednesday burritos","$2.99 to $4.48"),("Mexican Donut Bites","$2.79"),("Two Junior Breakfast Burritos Combo","$7.99"),("Coffee","$2.69")])+"""

## Kids meals, group orders and drinks

"""+table([("Kids meal (quesadilla, softshell or crispy taco)","$4.49"),("Kids Crispy Chicken Tenders","$4.99"),("Six-Pack of tacos (crispy, softshell or mixed)","$16.49"),("Six-Pack of Super tacos","$20.69"),("Fountain drink, small / medium / large","$2.79 / $2.99 / $3.29"),("Bottled water","$1.99")])+"""

## Taco John's deals

The Cheyenne menu listed online-exclusive **$3, $5, $7 and $9 deals**, plus weekly specials: **Taco Tuesday** ($1.39 crispy beef tacos), **Wake Up Wednesday** (cheaper breakfast burritos) and **Taco Bravo Thursday** ($2.79). Deal contents change, so check the Taco John's app.

How does it stack up against the biggest taco chain? See [Taco John's vs Taco Bell prices](/taco-johns-vs-taco-bell-prices/). Related: [Taco Bell menu prices](/taco-bell-menu-prices/), [Del Taco menu prices](/del-taco-menu-prices/) and [fast food deals this week](/fast-food-deals-this-week/).
""")

# ---------------- Taco John's vs Taco Bell ----------------
page("taco-johns-vs-taco-bell-prices",
"Taco John's vs Taco Bell prices: crispy tacos, a burrito and fried potato sides side by side on a table (illustrative photo)",
"Taco John's vs Taco Bell Prices: Tacos, Burritos and Combos",
"Taco John's vs Taco Bell",
"Taco John's vs Taco Bell prices compared item by item from each chain's own online menu: tacos, bean burritos, combos, Potato Oles vs Nacho Fries and group packs.",
"Deals and comparisons",
"Taco Bell is usually a little cheaper. A crunchy taco costs $1.79 to $2.84 at Taco Bell (60 stores, December 2026) and $1.99 at a Cheyenne Taco John's, while a 3 Crunchy Tacos Combo is $6.99 to $11.84 against $8.49 for Taco John's two-taco combo. Taco John's wins on Taco Tuesday ($1.39) and group six-packs.",
[("Is Taco John's cheaper than Taco Bell?","Item for item they are close. Taco Bell's lowest store prices beat Taco John's Cheyenne prices on tacos, bean burritos and sides, but Taco John's $1.39 Taco Tuesday taco and $16.49 six-pack are cheaper than most Taco Bell equivalents."),
 ("What is cheaper, Potato Oles or Nacho Fries?","Nacho Fries were $2.49 to $3.19 at 60 Taco Bell stores in December 2026. Small Potato Oles were $3.19 at the Cheyenne Taco John's, so Nacho Fries are usually cheaper."),
 ("Which chain has the cheaper combo?","Taco Bell's Classic Luxe Box (Beefy 5-Layer Burrito, Crunchy Taco, Cinnamon Twists and a medium drink) was $5.00 to $5.99, cheaper than any Taco John's combo, which started at $7.99."),
 ("Which is better for feeding a group?","Taco John's Six-Pack of tacos was $16.49 in Cheyenne. Taco Bell's Meal for 2 was $12.50 to $20.99 and its Taco Party Pack $17.99 to $30.22, depending on the store.")],
[MX_TJ,MX_TB,TB_NEWS],
"""
Both chains sell crispy tacos, burritos and seasoned potatoes, but prices differ by store. Taco John's prices here are from its own online menu for one Cheyenne, Wyoming restaurant (October 30, 2026). Taco Bell prices are the lowest and highest on Taco Bell's own online menu at 60 stores (December 11, 2026). Both were read by MenuXP. Prices vary by location.

## Taco John's vs Taco Bell: item by item

| Item | Taco John's (Cheyenne, WY) | Taco Bell (60 stores) |
| --- | --- | --- |
| Crispy / Crunchy Taco | $1.99 | $1.79 to $2.84 |
| Bean Burrito | $2.29 | $1.89 to $3.03 |
| Chips and nacho cheese | $2.89 | $1.99 to $3.69 |
| Seasoned potato side | Potato Oles, small $3.19 | Nacho Fries $2.49 to $3.19 |
| Cheesy roll / quesadilla | Four Cheese Quesadilla $3.79 | Cheesy Roll Up $1.29 to $2.07 |
| Dessert | Churro $2.49 | Cinnamon Twists $1.00 to $2.39 |
| Taco combo | Two Crispy Tacos Combo $8.49 | 3 Crunchy Tacos Combo $6.99 to $11.84 |
| Cheapest combo | Four Cheese Quesadilla Combo $7.99 | Classic Luxe Box $5.00 to $5.99 |
| Group order | Six-Pack of tacos $16.49 | Taco Party Pack $17.99 to $30.22 |

## Where Taco Bell is cheaper

Taco Bell's value items undercut Taco John's. Its Cheesy Roll Up starts at $1.29, Cinnamon Twists at $1.00 and the Classic Luxe Box at $5.00. Taco Bell also says its Luxe Value Menu changes on January 7, 2027, with items announced from $1.29 to $2.99. See [Taco Bell deals](/taco-bell-deals/) for the full list.

## Where Taco John's is cheaper

- **Taco Tuesday:** a crispy beef taco for $1.39 and a beef softshell for $1.89, below Taco Bell's lowest regular taco price.
- **Taco Bravo Thursday:** the Taco Bravo drops from $3.99 to $2.79.
- **Six-packs:** six tacos for $16.49, which beats Taco Bell's Taco Party Pack at all but the cheapest stores.
- **Breakfast:** Junior Breakfast Burritos at $2.39, and Wake Up Wednesday burritos from $2.99.

## Which should you pick?

For the cheapest single snack or a solo combo, Taco Bell usually wins, especially at its lowest-priced stores. For a Tuesday taco run or a family order, Taco John's often comes out ahead. Full menus: [Taco John's menu prices](/taco-johns-menu-prices/) and [Taco Bell menu prices](/taco-bell-menu-prices/). Comparing Taco Bell with a fast casual chain instead? Read [Taco Bell vs Chipotle prices](/taco-bell-vs-chipotle-prices/).
""")

# ---------------- KFC deals ----------------
page("kfc-deals",
"KFC deals: a bucket of fried chicken with biscuits, fries and a drink on a table (illustrative photo)",
"KFC Deals Today: $3.49 Go Buckets, Box Feasts and $10 Buckets",
"KFC deals",
"KFC deals for late December 2026 from kfc.com: $3.49 Go Buckets, $7, $9 and $11 Box Feasts, 20% off an 8-piece meal, $5 tenders combo and $10 weekday buckets.",
"Deals and comparisons",
"The best KFC deals in late December 2026 are $3.49 Go Buckets, the $7, $9 and $11 Box Feasts, 20% off an 8-piece Chicken Meal for KFC Rewards members, a $5 3-piece Tenders Combo with your next $10 online order, and $10 weekday buckets with $20 meal versions. Offers were checked on kfc.com on December 19, 2026; prices vary by store.",
[("What is in a KFC Box Feast?","Every Box Feast comes with fries and a medium drink. The $7 box adds 1 KFC Snacker, 5 nuggets and a sauce; the $9 box 2 Snackers, 5 nuggets and a sauce; the $11 box a Chicken Sandwich, 2 tenders and two sauces (kfc.com, November 17, 2026)."),
 ("How much is a KFC Go Bucket?","$3.49 for a Tender, Nuggets or Double Crispy Hot Wings Go Bucket at the Louisville store checked on kfc.com in November and December 2026. KFC describes them as costing under $4."),
 ("What is the KFC 20% off deal?","KFC Rewards members get 20% off an 8-piece Chicken Meal on kfc.com or in the app, one per order. It was on the kfc.com home page on December 19, 2026."),
 ("Does KFC have a $10 bucket?","Yes. KFC's weekday lineup has a different bucket each weekday, and on November 17, 2026 the Louisville store listed 24 nuggets, 8 tenders, 10 hot wings and an 8-piece drumstick and thigh bucket at $10 each. See our KFC Bucket of the Day schedule."),
 ("Is the KFC Dune meal still available?","The Dune x KFC 12th Spice Meal was announced on November 30, 2026 while supplies last. It was from $9.99 at the Louisville store on December 13. KFC did not give a national price or end date.")],
[MX_KFC,KFC_PR],
"""
These are the KFC deals running at the end of December 2026. Offers were checked on kfc.com with a Louisville, Kentucky store selected on November 17 and December 19, 2026, and national price ranges come from KFC's online menu at 60 price groups on October 2, 2026 (all read by MenuXP). Each KFC sets its own prices.

## KFC deals at a glance

| Deal | Price | Notes |
| --- | --- | --- |
| Go Bucket (tenders, nuggets or Double Crispy Hot Wings) | $3.49 | Louisville, Dec 19 |
| $7 Box Feast | $7.00 | Same at every store checked |
| $9 Box Feast | $9.00 | Same at every store checked |
| $11 Box Feast | $11.00 | Same at every store checked |
| 8 pc. Chicken Meal | 20% off | KFC Rewards, kfc.com or app, one per order |
| 3 pc. Tenders Combo | $5 | With your next $10 online purchase |
| Weekday $10 buckets | $10, or $20 as a meal | Different bucket each weekday |
| 24 pc. Nuggets | $10.00 | Same at every store checked |
| 4 Cookies | $3.49 to $5.00 | $3.49 in Louisville |
| Meal for Two: 5 pc. chicken, 2 sides, 2 biscuits, 2 medium drinks | $15 | Louisville, Nov 17 |
| Country Fried Steak Meal | $4.99 | Wednesdays, Louisville |
| Dune x KFC 12th Spice Meal | from $9.99 | While supplies last |

## KFC Box Feasts: $7, $9 and $11

| Box | What is inside |
| --- | --- |
| $7 Box Feast | 1 KFC Snacker, 5 nuggets, 1 sauce, fries, medium drink |
| $9 Box Feast | 2 KFC Snackers, 5 nuggets, 1 sauce, fries, medium drink |
| $11 Box Feast | Chicken Sandwich, 2 tenders, 2 sauces, fries, medium drink |

The Box Feasts were the same price at every one of the 60 price groups in KFC's October menu, which makes them one of the few fixed-price deals at KFC.

## KFC $10 weekday buckets

KFC announced a weekday bucket lineup in May 2026: nuggets on Monday, a chicken bucket on Tuesday, wings on Wednesday and tenders on Thursday. On November 17 the Louisville store listed 24 pc. Nuggets, 8 Tenders, 10 pc. Hot Wings and the 8 pc. Tuesday Special (drums and thighs) at $10 each, with $20 meals that add 2 large sides and 4 biscuits. Not every store takes part. Day by day details: [KFC Bucket of the Day](/kfc-bucket-of-the-day/).

## How much do you save?

| Order | Regular price | Deal price |
| --- | --- | --- |
| 8 pc. Chicken Meal | $20.00 to $38.29 (60 stores, Oct 2026) | 20% off for Rewards members |
| 8 pc. chicken, dark meat | 8 pc. Chicken Only $17.99 to $27.49 | Drumstick and Thigh Bucket $11 |
| 10 hot wings | 10 pc. Wings Only $10.00 to $15.00 | $10 on wing day |
| 12 pc. Double Crispy Hot Wings | $14.49 to $18.99 | 20 pc. $23.99 in Louisville |

## Tips to pay less at KFC

1. Join KFC Rewards for the 20% off 8-piece meal and the $5 tenders combo.
2. Buy on the weekday that matches what you want for the $10 bucket.
3. For one person, a $3.49 Go Bucket or the $7 Box Feast is cheaper than most combos.
4. Order on kfc.com or in the app: many offers are online only.

Full regular prices: [KFC menu prices](/kfc-menu-prices/). Comparing chicken chains? See [KFC vs Popeyes prices](/kfc-vs-popeyes-prices/), [Popeyes deals](/popeyes-deals/) and [fast food deals this week](/fast-food-deals-this-week/).
""")
