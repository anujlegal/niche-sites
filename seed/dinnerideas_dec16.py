import yaml
OUT="/home/claude/niche-sites/sites/dinnerideas/content/"
SRC_TEMP={"title":"FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"}
SRC_COLD={"title":"FoodSafety.gov: Cold food storage chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts"}
SRC_LEFT={"title":"USDA FSIS: Leftovers and food safety (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety"}
def mins(iso): return int(iso[2:-1])
def page(slug,alt,title,lt,desc,answer,recipe,faq,sources,intro,ing_h,extra,pre=""):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":"Holiday dinners","type":"recipe","date":"2026-12-16","answer":answer,"recipe":recipe,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":sources}
    r=recipe
    tb='<table class="left"><tr><th>Prep</th><th>Cook</th><th>Total</th><th>Serves</th></tr><tr><td>%d min</td><td>%d min</td><td>%d min</td><td>%s</td></tr></table>'%(mins(r["prepTime"]),mins(r["cookTime"]),mins(r["totalTime"]),r["yield"])
    assert mins(r["prepTime"])+mins(r["cookTime"])==mins(r["totalTime"])
    b=[intro,""]+([pre.strip(),""] if pre else [])+[f"## {ing_h}","",tb,""]+["- "+i for i in r["ingredients"]]+["","## Method",""]+["%d. %s"%(n+1,s) for n,s in enumerate(r["steps"])]+["",extra.strip()]
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,len(desc),len(answer.split()),len(title),len("\n".join(b).split()))

page("new-years-eve-dinner-ideas","New Year's Eve dinner ideas: sliced steak with garlic butter and shrimp, roast potatoes, green beans and sparkling wine by candlelight",
"New Year's Eve Dinner Ideas 2026: 6 Easy Menus at Home","New Year's Eve dinner ideas",
"Easy New Year's Eve dinner ideas for 2026: six menus for two, families or a crowd, a 30-minute steak and shrimp recipe, and a simple plan for the evening.",
"For an easy New Year's Eve dinner at home, cook garlic butter steak and shrimp for two in 30 minutes, or bake one big dish such as baked ziti for a crowd. Add a potato side, one green vegetable and a bought dessert. Cook steak to 145°F with a 3-minute rest, and shrimp until opaque.",
{"yield":"2","prepTime":"PT15M","cookTime":"PT15M","totalTime":"PT30M","category":"Dinner","cuisine":"American",
"ingredients":["2 sirloin or strip steaks, about 8 oz (225 g) each and 1 inch (2.5 cm) thick","8 oz (225 g) large raw shrimp, peeled and deveined","1 tbsp neutral oil, divided","4 tbsp (55 g) butter","4 cloves garlic, minced","1 tbsp lemon juice","1 tbsp chopped parsley","1 pinch red pepper flakes (optional)","Salt and black pepper"],
"steps":["Pat the steaks and shrimp dry with paper towels. Season the steaks well with salt and pepper and the shrimp lightly.","Heat 2 tsp oil in a heavy skillet over medium-high heat until it shimmers. Add the steaks and sear for 4 to 5 minutes per side, until a thermometer in the thickest part reads 145°F (63°C).","Move the steaks to a warm plate and rest them for at least 3 minutes while you cook the shrimp.","Wipe out the pan if the bits look burnt. Add the last 1 tsp oil and the shrimp in one layer and cook for 1 to 2 minutes per side until pink outside and opaque inside. Move to the plate.","Turn the heat to low. Melt the butter with the garlic and red pepper flakes for about 1 minute until it smells sweet, without browning the garlic.","Take the pan off the heat, stir in the lemon juice and parsley, then toss the shrimp through half the butter. Slice the steaks and spoon over the rest."]},
[("What is a good New Year's Eve dinner for two?","Steak and shrimp in garlic butter feels like a restaurant meal and uses one pan. Salmon with green beans is a lighter choice that takes about the same effort."),
("What can I make ahead for New Year's Eve?","Assemble a baked pasta or a chili the day before and keep it in the fridge. Wash and trim vegetables, make salad dressing and chill drinks in the morning."),
("What can I cook for a New Year's Eve crowd?","Choose one big dish that looks after itself, such as baked ziti or slow cooker chili, and let people serve themselves. Add bread and a salad and skip the plated courses."),
("How long can party food sit out?","Two hours at room temperature, or one hour if it is hotter than 90°F. Keep hot food at 140°F or warmer in a slow cooker or low oven, and put out small plates you can refill.")],
[SRC_TEMP,SRC_LEFT],
"New Year's Eve 2026 falls on a Thursday, so dinner may have to fit around a workday. These menus are built for that: one main, two simple sides, and nothing that keeps you in the kitchen at midnight.",
"30-minute garlic butter steak and shrimp for two",
"""
Doubling it? Cook the steaks in two batches or two pans. A crowded pan steams the meat and you lose the crust.

## What should I serve with steak and shrimp?

- **Crispy potatoes:** toss 1 lb halved baby potatoes in oil and salt and roast at 425°F for 25 to 30 minutes. Start these first.
- **Green beans:** steam for 4 to 5 minutes, then toss in a spoonful of the garlic butter.
- **Salad:** peppery leaves, lemon juice and shaved Parmesan cut through the butter.
- **Dessert:** good ice cream with warm chocolate sauce needs no baking.

## A simple New Year's Eve dinner timeline

| Time | What to do |
| --- | --- |
| Morning | Chill drinks, thaw shrimp in the fridge if frozen overnight, trim vegetables |
| 6:30 pm | Heat the oven, set the table |
| 7:00 pm | Potatoes go in the oven |
| 7:10 pm | Season steaks and shrimp, chop garlic and parsley |
| 7:20 pm | Cook the steaks, then the shrimp and butter |
| 7:40 pm | Eat |
| By 9:30 pm | Put leftovers in the fridge |

For midnight snacks, bring out a fresh plate of cheese and crackers instead of leaving dinner on the table all evening. Leftovers keep for 3 to 4 days in the fridge.

## More holiday dinners

Still planning the week before? See [Christmas dinner ideas](/christmas-dinner-ideas/) with a turkey timetable, and use up the roast with [leftover ham recipes](/leftover-ham-recipes/).
""",
pre="""
## Six easy New Year's Eve dinner menus

| Menu | Main | Sides | Best for |
| --- | --- | --- | --- |
| Steakhouse at home | Garlic butter steak and shrimp (below) | Roast potatoes, green beans | Two people |
| Light and quick | [Garlic butter salmon](/garlic-butter-salmon-and-green-beans/) | Green beans, rice | Two to four |
| Feed a crowd | [Baked ziti](/baked-ziti/) | Green salad, garlic bread | Eight people |
| Hands-off party | [Slow cooker chili](/slow-cooker-chili/) | Cornbread, sour cream, cheese, chips | Guests arriving at different times |
| Family taco night | [Shrimp tacos](/shrimp-tacos/) | Corn, sliced avocado, lime | Kids who like to build their own |
| Meat-free | [One-pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/) | Roasted broccoli, garlic bread | Vegetarians |
""")

page("leftover-ham-recipes","Leftover ham recipes: ham and potato casserole with melted cheddar and green onions, with one scoop taken out",
"Leftover Ham Recipes: Cheesy Casserole Plus 8 Easy Dinners","Leftover ham recipes",
"Easy leftover ham recipes for after Christmas: a cheesy ham and potato casserole, eight quick dinner ideas, and how long cooked ham keeps in the fridge.",
"The easiest leftover ham dinner is a cheesy ham and potato casserole: stir 3 cups diced ham and 2 lb parboiled potatoes into a cheddar sauce and bake at 375°F for 25 minutes. Ham fried rice, split pea soup and quesadillas also work. Eat sliced or spiral-cut ham within 3 to 5 days, or freeze it.",
{"yield":"6","prepTime":"PT20M","cookTime":"PT45M","totalTime":"PT65M","category":"Dinner","cuisine":"American",
"ingredients":["2 lb (900 g) Yukon Gold potatoes, peeled and cut into 1/2 inch (1.5 cm) cubes","3 cups (about 400 g) diced cooked ham","4 tbsp (55 g) butter","1 medium onion, finely chopped","1/4 cup (30 g) all-purpose flour","2 cups (480 ml) whole milk","1 tsp Dijon mustard","2 cups (225 g) shredded sharp cheddar, divided","1/2 tsp black pepper","2 green onions, sliced"],
"steps":["Heat the oven to 375°F (190°C) and butter a 9x13 inch baking dish.","Put the potatoes in a pot of cold water, bring to a boil and simmer for 6 to 8 minutes until just tender at the edges. Drain well.","Meanwhile, melt the butter in a saucepan over medium heat and cook the onion for 5 minutes until soft. Stir in the flour for 1 minute.","Whisk in the milk a little at a time and simmer for 3 to 4 minutes until it coats a spoon. Take it off the heat and stir in the mustard, pepper and 1 1/2 cups of the cheddar.","Fold the potatoes and ham through the sauce and taste it before adding any salt. Spread in the dish and top with the remaining cheddar.","Bake for 25 minutes until bubbling and golden and 165°F (74°C) in the middle. Rest for 5 to 10 minutes and scatter with green onions."]},
[("How long does leftover ham last in the fridge?","Cooked ham that is sliced, halved or spiral cut keeps 3 to 5 days in the fridge, and a whole store-wrapped cooked ham about a week. Once ham is cooked into a casserole or soup, eat that dish within 3 to 4 days."),
("Can I freeze leftover ham?","Yes. Dice or slice it, pack it flat in freezer bags and label the date. FoodSafety.gov suggests 1 to 2 months for best quality, though it stays safe longer if kept at 0°F."),
("What can I do with a ham bone?","Simmer it with split peas or beans, onion and carrot for a smoky soup. Freeze the bone if you won't use it in the next few days."),
("How do I stop ham dishes being too salty?","Leave out added salt until the end, use unsalted butter and low-sodium stock, and pair the ham with plain potatoes, rice, pasta or eggs.")],
[SRC_COLD,SRC_TEMP,SRC_LEFT],
"Ham is the most useful leftover of the holidays because it is already cooked and seasoned. Make the casserole first, then use the rest in the quick dinners below.",
"Cheesy ham and potato casserole",
"""
To make it ahead, assemble it, cover and refrigerate for up to a day, then bake for 35 to 40 minutes. Make sure the ham itself is still within its 3 to 5 days.

## 8 more easy leftover ham dinners

| Dinner | How to make it | Time |
| --- | --- | --- |
| Ham fried rice | Stir-fry cold rice with ham, egg, peas and soy sauce | 15 min |
| Ham and cheese quesadillas | Fill tortillas with ham, cheese and a little mustard, crisp in a dry pan | 10 min |
| Split pea soup | Simmer split peas, carrot, onion and the ham bone until thick | 1 hr 15 min |
| Ham carbonara-style pasta | Toss hot pasta with fried ham, Parmesan and cream | 20 min |
| Ham and broccoli mac and cheese | Stir ham and steamed broccoli into mac and cheese | 25 min |
| Ham and vegetable frittata | Bake eggs with ham, peppers and potato to 160°F | 30 min |
| Ham and pineapple flatbreads | Top naan with tomato sauce, cheese, ham and pineapple, bake until bubbling | 15 min |
| Ham and white bean soup | Simmer stock, canned beans, carrot and kale, add ham at the end | 30 min |

For the fried rice, follow our [chicken fried rice](/chicken-fried-rice/) and swap in ham at the point where the chicken goes back in. For the pasta, the sauce from [chicken alfredo](/chicken-alfredo/) also works well.

## How long is leftover ham good for?

| Type of cooked ham | Fridge | Freezer (best quality) |
| --- | --- | --- |
| Whole, store wrapped | 1 week | 1 to 2 months |
| Slices, half or spiral cut | 3 to 5 days | 1 to 2 months |
| Vacuum sealed at the plant, unopened | 2 weeks or the use-by date | 1 to 2 months |

These times are from FoodSafety.gov, for a fridge at 40°F or below. Put ham back in the fridge within 2 hours of serving it.

## What temperature should I reheat ham to?

Reheat cooked ham to **165°F (74°C)**. FoodSafety.gov allows 140°F (60°C) for cooked hams that were packaged in a USDA-inspected plant. For slices, add a splash of water or stock and cover the dish with foil so they stay moist.

## Tips

- Dice the ham small for casseroles and soups, so every bite gets some.
- Fry diced ham for 2 to 3 minutes before adding it to eggs or pasta for crisp edges.
- Freeze 1-cup bags, so you can drop one into soup without thawing the lot.

Have turkey to use up as well? See [leftover turkey recipes](/leftover-turkey-recipes/). For the next celebration, try our [New Year's Eve dinner ideas](/new-years-eve-dinner-ideas/).
""")

page("chicken-pot-pie","Chicken pot pie with a golden crust in a white pie dish, one slice removed to show chicken, carrots and peas",
"Easy Chicken Pot Pie: Flaky Crust and Creamy Filling","Chicken pot pie",
"Easy chicken pot pie with cooked chicken, frozen vegetables and store-bought crust. A creamy filling, a crisp base and make-ahead and freezing tips. Serves 6.",
"To make an easy chicken pot pie, cook onion and celery in butter, thicken with flour, stock and milk, then stir in 3 cups cooked chicken and 2 cups frozen vegetables. Fill a 9-inch pie crust, cover with a second crust and bake at 400°F (200°C) for 35 to 40 minutes. Rest 15 minutes. Serves 6.",
{"yield":"6","prepTime":"PT25M","cookTime":"PT50M","totalTime":"PT75M","category":"Dinner","cuisine":"American",
"ingredients":["2 refrigerated 9-inch pie crusts (one 14 oz box)","6 tbsp (85 g) butter","1 medium onion, finely chopped","2 celery stalks, thinly sliced","2 cloves garlic, minced","6 tbsp (45 g) all-purpose flour","1 1/2 cups (360 ml) chicken stock","3/4 cup (180 ml) whole milk","3 cups (about 400 g) chopped or shredded cooked chicken","2 cups (280 g) frozen peas and carrots","1 tsp dried thyme","1/2 tsp salt, plus more to taste","1/2 tsp black pepper","1 egg, beaten"],
"steps":["Put a baking sheet on the lower rack and heat the oven to 400°F (200°C). Let the pie crusts soften at room temperature as the box directs.","Melt the butter in a large pan over medium heat. Cook the onion and celery for 5 to 6 minutes until soft, then add the garlic for 30 seconds.","Stir in the flour and cook for 1 minute. Whisk in the stock a little at a time, then the milk, and simmer for 3 to 4 minutes until thick.","Take the pan off the heat. Stir in the chicken, frozen vegetables, thyme, salt and pepper. The filling should be thick enough to mound on a spoon. Leave it to cool for 10 minutes.","Line a 9-inch deep pie dish with one crust and spoon in the filling. Cover with the second crust, trim and crimp the edges, cut four slits in the top and brush with beaten egg.","Bake on the hot baking sheet for 35 to 40 minutes until deep golden and 165°F (74°C) in the middle of the filling. Cover the edges with foil if they brown too fast.","Rest for 15 minutes before slicing so the filling sets."]},
[("Can I make chicken pot pie ahead?","Yes. Make the filling up to a day ahead and chill it, then assemble and bake on the day. Cold filling needs 5 to 10 extra minutes in the oven."),
("Can I freeze chicken pot pie?","Freeze it unbaked and well wrapped for up to 3 months. Bake from frozen at 375°F for about 75 to 90 minutes, covering the top with foil once it is golden, until the middle reaches 165°F."),
("Why is my pot pie filling runny?","The sauce was probably too thin before baking, or the pie was cut too soon. Simmer until it coats a spoon thickly and rest the pie for 15 minutes."),
("Can I use raw chicken?","Cook it first. Poach 1 1/4 lb boneless breasts or thighs in simmering stock for 12 to 15 minutes until they reach 165°F, then chop them and use the stock in the sauce.")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"This is a proper double-crust pot pie with shortcuts where they don't hurt: cooked chicken, frozen vegetables and ready-made pastry. A rotisserie chicken gives you plenty of meat.",
"Ingredients",
"""
## How do I keep the bottom crust crisp?

- **Preheat the baking sheet.** A hot surface under the dish sets the base quickly.
- **Cool the filling.** Ten minutes is enough to stop it melting the pastry.
- **Bake on the lower rack.** The top still browns well at 400°F.
- **Use a metal or glass dish.** Thick ceramic takes longer to heat.

## Can I make it with only a top crust?

Yes, and it is quicker. Spoon the filling into a baking dish, cover it with one pie crust or a sheet of puff pastry, and bake at 400°F for 25 to 30 minutes until golden and bubbling.

## Easy swaps

| Instead of | Use |
| --- | --- |
| Chicken | Cooked turkey or diced ham |
| Peas and carrots | Corn, green beans, mushrooms or diced cooked potato |
| Whole milk | Half-and-half for a richer sauce |
| Pie crust | Puff pastry or biscuit dough on top |
| Thyme | Sage or rosemary, using half as much |

## How long does chicken pot pie keep?

Refrigerate leftovers within 2 hours and eat them within 3 to 4 days. Reheat slices in a 350°F oven for about 20 minutes until they reach 165°F. A microwave works, but the crust turns soft.

## More easy dinners

Short on time? Our [leftover turkey recipes](/leftover-turkey-recipes/) include a 35-minute skillet pot pie. For another make-ahead bake, try [baked ziti](/baked-ziti/), or keep it creamy with [chicken alfredo](/chicken-alfredo/).
""")
