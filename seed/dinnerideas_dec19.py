import yaml, datetime
assert datetime.date(2027,2,14).strftime("%A")=="Sunday"
OUT="/home/claude/niche-sites/sites/dinnerideas/content/"
SRC_TEMP={"title":"FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"}
SRC_COLD={"title":"FoodSafety.gov: Cold food storage chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts"}
SRC_LEFT={"title":"USDA FSIS: Leftovers and food safety (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety"}
SRC_NFL={"title":"NFL: Super Bowl LXI event info overview (checked Dec 2026)","url":"https://www.nfl.com/news/super-bowl-lxi-event-info-overview"}
def mins(iso): return int(iso[2:-1])
def page(slug,alt,title,lt,desc,cat,answer,recipe,faq,sources,intro,ing_h,extra,pre=""):
    fm={"image":f"/images/{slug}.webp","imageAlt":alt,"imageW":1200,"imageH":675,"title":title,"listTitle":lt,"description":desc,"category":cat,"type":"recipe","date":"2026-12-19","answer":answer,"recipe":recipe,
        "faq":[{"q":q,"a":a} for q,a in faq],"sources":sources}
    r=recipe
    tb='<table class="left"><tr><th>Prep</th><th>Cook</th><th>Total</th><th>Serves</th></tr><tr><td>%d min</td><td>%d min</td><td>%d min</td><td>%s</td></tr></table>'%(mins(r["prepTime"]),mins(r["cookTime"]),mins(r["totalTime"]),r["yield"])
    assert mins(r["prepTime"])+mins(r["cookTime"])==mins(r["totalTime"])
    b=[intro,""]+([pre.strip(),""] if pre else [])+[f"## {ing_h}","",tb,""]+["- "+i for i in r["ingredients"]]+["","## Method",""]+["%d. %s"%(n+1,s) for n,s in enumerate(r["steps"])]+["",extra.strip()]
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(b)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,len(desc),len(answer.split()),len(title),len("\n".join(b).split()))

# ---------- Valentine's Day ----------
page("valentines-day-dinner-ideas","Valentine's Day dinner ideas: creamy Tuscan shrimp pasta with sun-dried tomatoes and spinach for two by candlelight with roses",
"Valentine's Day Dinner Ideas 2027: Easy Romantic Meals at Home","Valentine's Day dinner ideas",
"Easy Valentine's Day dinner ideas for 2027: a 30-minute creamy Tuscan shrimp pasta for two, five more menus, make-ahead desserts and a simple timing plan.",
"Holiday dinners",
"For an easy Valentine's Day dinner at home, make creamy Tuscan shrimp pasta for two: shrimp, garlic, sun-dried tomatoes, spinach and Parmesan cream over linguine, ready in 30 minutes. Cook the shrimp until pearly and opaque. Add a green salad and a bought or make-ahead dessert. Valentine's Day 2027 is Sunday, February 14.",
{"yield":"2","prepTime":"PT10M","cookTime":"PT20M","totalTime":"PT30M","category":"Dinner","cuisine":"Italian-American",
"ingredients":["6 oz (170 g) linguine or fettuccine","10 oz (280 g) large raw shrimp, peeled and deveined","1 tbsp olive oil","1 tbsp butter","3 cloves garlic, finely chopped","1/3 cup (40 g) sun-dried tomatoes in oil, drained and sliced","3/4 cup (180 ml) heavy cream","1/3 cup (30 g) finely grated Parmesan, plus extra to serve","2 large handfuls (60 g) baby spinach","1/2 tsp Italian seasoning","1 pinch red pepper flakes (optional)","Salt and black pepper","A few basil leaves, to serve"],
"steps":["Bring a pot of well-salted water to a boil and cook the pasta until al dente. Save 1/2 cup of the pasta water, then drain.","While the pasta cooks, pat the shrimp dry and season lightly with salt and pepper.","Heat the oil in a large skillet over medium-high heat. Add the shrimp in one layer and cook for 1 to 2 minutes per side, until pearly and opaque. Move them to a plate.","Turn the heat to medium. Melt the butter, add the garlic and sun-dried tomatoes and stir for 1 minute until fragrant.","Pour in the cream, add the Italian seasoning and pepper flakes and simmer for 2 to 3 minutes until it thickens slightly.","Stir in the Parmesan, then the spinach, and cook until the spinach wilts.","Add the pasta and shrimp and toss, adding a splash of pasta water if the sauce is too thick. Taste for salt, then serve with basil and more Parmesan."]},
[("What is an easy romantic dinner to make at home?","A pasta like this one, or seared steak with potatoes, works because both take about 30 minutes and use one or two pans. Pick a dessert you can make the day before so you're not cooking all evening."),
("Can I make this pasta without shrimp?","Yes. Use sliced cooked chicken breast, or white beans for a vegetarian version. Check the Parmesan label if you need it to be vegetarian, because traditional Parmesan uses animal rennet."),
("What dessert can I make ahead for Valentine's Day?","Chocolate mousse, cheesecake or panna cotta can all be made the day before and kept in the fridge. Strawberries dipped in melted chocolate take 15 minutes and set in an hour."),
("Is Valentine's Day 2027 the same day as the Super Bowl?","Yes. The NFL has scheduled Super Bowl LXI for Sunday, February 14, 2027, so some couples may be planning dinner around the game.")],
[SRC_TEMP,SRC_COLD,SRC_NFL],
"Valentine's Day 2027 falls on a Sunday, which gives you the afternoon to shop and cook without rushing home from work. This menu keeps the cooking to 30 minutes so the evening isn't spent at the stove.",
"30-minute creamy Tuscan shrimp pasta for two",
"""
## More Valentine's Day dinner ideas

| Menu | Main | Sides | Effort |
| --- | --- | --- | --- |
| **Steakhouse night** | Pan-seared steak with garlic butter | Crispy potatoes, green beans | 35 minutes |
| **Seafood supper** | [Garlic butter salmon and green beans](/garlic-butter-salmon-and-green-beans/) | Lemon rice | 25 minutes |
| **Cosy comfort** | [Chicken alfredo](/chicken-alfredo/) | Garlic bread, Caesar salad | 30 minutes |
| **Make-ahead** | [Beef stroganoff](/beef-stroganoff/) | Egg noodles, peas | 30 minutes, reheats well |
| **Meat-free** | Mushroom risotto | Rocket and Parmesan salad | 40 minutes |

## How do I plan a Valentine's dinner at home?

- **The day before:** make the dessert, buy flowers, and chill anything you're drinking.
- **One hour before:** set the table, wash the salad and get the pasta water on.
- **30 minutes before:** cook the main. Everything above comes together in a single pan or pot.

## What sides go with Tuscan shrimp pasta?

A crisp green salad with lemon dressing balances the cream sauce. Warm crusty bread is good for the last of the sauce. Roasted asparagus or broccoli works if you want a vegetable on the plate.

## How long do leftovers keep?

Refrigerate leftovers within 2 hours and eat them within 3 to 4 days. Reheat gently in a pan with a splash of water or milk until the shrimp is hot all the way through. Cream sauces split in the microwave, so stir often if you use one.

If the big game is on in your house too, see our [Super Bowl dinner ideas](/super-bowl-dinner-ideas/).
""")

# ---------- Super Bowl ----------
page("super-bowl-dinner-ideas","Super Bowl dinner ideas: a sheet pan of loaded beef nachos with melted cheese, jalapenos, guacamole and sour cream on a coffee table",
"Super Bowl Dinner Ideas 2027: Easy Game Day Food for a Crowd","Super Bowl dinner ideas",
"Easy Super Bowl dinner ideas for 2027: a 30-minute sheet pan beef nachos recipe, five more game day dinners, make-ahead tips and how long food can sit out.",
"Holiday dinners",
"For an easy Super Bowl dinner, bake loaded sheet pan nachos: tortilla chips, seasoned ground beef, beans and cheese, ready in 30 minutes and enough for 6. Cook the beef to 160°F. For a bigger crowd add slow cooker chili or baked ziti. Super Bowl LXI is on Sunday, February 14, 2027 at SoFi Stadium.",
{"yield":"6","prepTime":"PT15M","cookTime":"PT15M","totalTime":"PT30M","category":"Dinner","cuisine":"Tex-Mex",
"ingredients":["1 lb (450 g) ground beef (85% lean)","2 tbsp taco seasoning","1/3 cup (80 ml) water","1 can (15 oz / 425 g) black beans, drained and rinsed","1 bag (11 to 13 oz / 310 to 370 g) sturdy tortilla chips","3 cups (340 g) shredded cheddar or Mexican blend cheese","1 cup (150 g) cherry tomatoes, quartered","1/2 small red onion, finely chopped","1 to 2 jalapenos, sliced","To serve: sour cream, guacamole, salsa, chopped cilantro and lime wedges"],
"steps":["Heat the oven to 400°F (200°C). Line a large rimmed sheet pan with foil or parchment.","Brown the beef in a skillet over medium-high heat, breaking it up, for 6 to 8 minutes until no pink remains and it reaches 160°F (71°C). Drain off excess fat.","Stir in the taco seasoning and water and simmer for 2 minutes until thick. Stir in the black beans.","Spread half the chips over the pan. Top with half the beef and half the cheese. Repeat with the rest of the chips, beef and cheese.","Bake for 8 to 10 minutes, until the cheese is melted and bubbling at the edges.","Scatter over the tomatoes, onion and jalapenos. Serve straight from the pan with the toppings in bowls on the side."]},
[("What is a good easy dinner for a Super Bowl party?","Choose food people can serve themselves during the game, such as nachos, chili, sliders or a baked pasta. Keep anything that needs carving or plating for another day."),
("Can I make Super Bowl food ahead?","Yes. Cook the nacho beef or a pot of chili the day before and refrigerate it within 2 hours. Reheat it to 165°F (74°C) before the guests arrive and assemble the nachos at kickoff."),
("How long can game day food sit out?","No more than 2 hours at room temperature, or 1 hour if it's above 90°F. Keep hot dishes at 140°F or warmer in a slow cooker and swap out cold dips rather than topping them up."),
("How do I keep nachos from going soggy?","Use thick restaurant-style chips, drain the beef well, and add wet toppings like salsa, sour cream and guacamole after baking, or serve them on the side.")],
[SRC_NFL,SRC_TEMP,SRC_LEFT],
"Super Bowl LXI is set for Sunday, February 14, 2027 at SoFi Stadium in Inglewood, California, so it also lands on Valentine's Day. Game day food should look after itself: one big pan, a few bowls of toppings, and nobody stuck in the kitchen at kickoff.",
"30-minute sheet pan beef nachos",
"""
Feeding more than 6? Make two pans and bake them one after the other, so the second batch comes out hot at halftime.

## More Super Bowl dinner ideas

| Dish | Why it works | Make ahead? |
| --- | --- | --- |
| [Slow cooker chili](/slow-cooker-chili/) | Stays hot all game on the warm setting | Yes, the day before |
| [Baked ziti](/baked-ziti/) | One dish feeds 8 | Yes, assemble the day before |
| [Shrimp tacos](/shrimp-tacos/) | Fast to cook, guests build their own | Prep toppings ahead |
| [Sheet pan chicken fajitas](/sheet-pan-chicken-fajitas/) | One pan, warm tortillas on the side | Slice everything ahead |
| [Air fryer chicken thighs](/air-fryer-chicken-thighs/) | A lighter alternative to wings | Cook in batches |

## How much food do I need for a Super Bowl party?

Plan on at least one main dish plus two or three snacks. A sheet pan of nachos and a pot of chili together comfortably feed 10 to 12 people with chips and dips on the side. If the party starts before kickoff and runs through the halftime show, guests graze for hours, so hold some food back for the second half.

## How do I keep food safe during the game?

- Set out smaller bowls and refill them from the fridge or oven instead of leaving one big bowl out.
- Keep chili and dips hot in a slow cooker at 140°F or higher.
- Put leftovers in the fridge within 2 hours, and eat them within 3 to 4 days.

## How do I reheat leftover nachos?

Spread them on a sheet pan and warm them at 375°F (190°C) for 5 to 8 minutes. Scrape off cold toppings first and add fresh ones afterwards. The microwave makes the chips soft.

Planning a romantic meal for after the game? See our [Valentine's Day dinner ideas](/valentines-day-dinner-ideas/).
""")

# ---------- Turkey meatballs ----------
page("turkey-meatballs","Baked turkey meatballs in marinara sauce in a cast iron skillet with Parmesan and basil next to a bowl of spaghetti",
"Turkey Meatballs: Juicy Baked Recipe in 30 Minutes","Turkey meatballs",
"Juicy baked turkey meatballs in 30 minutes: simple ingredients, no frying, the safe internal temperature, plus serving ideas, freezing and reheating tips.",
"30-minute dinners",
"To make juicy turkey meatballs, mix 1 lb ground turkey with breadcrumbs soaked in milk, an egg, Parmesan, garlic and Italian seasoning. Roll into 16 balls and bake at 400°F (200°C) for 15 to 18 minutes, until they reach 165°F (74°C) inside. Simmer in marinara for 5 minutes and serve with pasta. Serves 4.",
{"yield":"4","prepTime":"PT12M","cookTime":"PT18M","totalTime":"PT30M","category":"Dinner","cuisine":"Italian-American",
"ingredients":["1 lb (450 g) ground turkey (93% lean)","1/2 cup (30 g) panko or plain breadcrumbs","3 tbsp milk","1 large egg","1/3 cup (30 g) finely grated Parmesan","2 cloves garlic, finely grated","2 tbsp chopped parsley","1 tsp Italian seasoning","3/4 tsp salt","1/4 tsp black pepper","1 tbsp olive oil, for the pan","2 cups (500 ml) marinara sauce","To serve: spaghetti, extra Parmesan and basil"],
"steps":["Heat the oven to 400°F (200°C). Brush a rimmed sheet pan with the olive oil or line it with parchment.","In a large bowl, stir the breadcrumbs and milk together and leave for 2 minutes to soften.","Add the egg, Parmesan, garlic, parsley, Italian seasoning, salt and pepper and mix well.","Add the turkey and mix gently with your hands until just combined. Overworking makes the meatballs tough.","With wet hands, roll the mixture into 16 balls about 1 1/2 inches (4 cm) across and space them out on the pan.","Bake for 15 to 18 minutes, until lightly browned and an instant-read thermometer reads 165°F (74°C) in the centre of the largest one.","Warm the marinara in a large skillet, add the meatballs and simmer for 5 minutes, turning to coat. Serve over spaghetti with Parmesan and basil."]},
[("How do I keep turkey meatballs from drying out?","Use 93% lean turkey rather than 99%, soak the breadcrumbs in milk first, and take them out of the oven as soon as they reach 165°F. Simmering them in sauce afterwards keeps them moist."),
("Can I freeze turkey meatballs?","Yes. Freeze cooked meatballs on a tray, then bag them. FoodSafety.gov gives 2 to 6 months for cooked meat and poultry leftovers in the freezer, and reheat from frozen in simmering sauce until they reach 165°F."),
("Can I make turkey meatballs without breadcrumbs?","Yes. Swap in the same amount of quick oats or almond flour. Almond flour makes them slightly denser but keeps them gluten-free if your other ingredients are too."),
("Can I cook turkey meatballs in the air fryer?","Yes. Cook them in a single layer at 375°F (190°C) for 10 to 12 minutes, shaking the basket halfway, until they reach 165°F.")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"Turkey meatballs are lighter than beef ones but can turn dry and crumbly. Soaking the breadcrumbs in milk and baking them hot keeps them tender, and the oven does the browning without any frying.",
"Ingredients",
"""
## What can I serve turkey meatballs with?

- **Spaghetti or penne** with the marinara, the classic way.
- **Meatball subs:** pile them into toasted rolls with sauce and melted mozzarella.
- **Rice bowls:** skip the marinara and toss them in teriyaki sauce with rice and steamed broccoli.
- **Zucchini noodles** or polenta for a lighter plate.

## Easy swaps

| Instead of | Use |
| --- | --- |
| Ground turkey | Ground chicken, cooked to the same 165°F (74°C) |
| Parmesan | Pecorino, or leave it out and add 1/4 tsp extra salt |
| Parsley | Basil or a little chopped spinach |
| Marinara | Swedish meatball gravy, or sweet chili sauce for an appetizer |

## Can I make them ahead?

Roll the meatballs and keep them covered in the fridge for up to a day before baking. Cooked meatballs keep in the fridge for 3 to 4 days. Reheat them in sauce on the stove until they reach 165°F (74°C).

Want more weeknight ideas? Try [baked ziti](/baked-ziti/), [chicken alfredo](/chicken-alfredo/) or [honey garlic chicken](/honey-garlic-chicken/).
""")
