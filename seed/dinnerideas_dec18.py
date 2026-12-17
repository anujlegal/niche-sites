src=open("/home/claude/niche-sites/seed/dinnerideas_dec17.py").read().split('\nCAT="Holiday dinners"')[0].replace("""replace('"date":"2026-12-16"','"date":"2026-12-17"')""","""replace('"date":"2026-12-16"','"date":"2026-12-18"')""")
exec(src)
assert '2026-12-18' in src
SRC_FSIS={"title":"USDA FSIS: Keep Food Safe, food safety basics (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/steps-keep-food-safe"}
SRC_TEMP={"title":"FoodSafety.gov: Cook to a safe minimum internal temperature (checked Dec 2026)","url":"https://www.foodsafety.gov/print/pdf/node/10"}

CAT="Sheet pan"
page("sheet-pan-gnocchi","Sheet pan gnocchi: golden roasted gnocchi with blistered tomatoes, red pepper, sausage, mozzarella and basil",
"Sheet Pan Gnocchi With Sausage, Tomatoes and Mozzarella","Sheet pan gnocchi",
"Sheet pan gnocchi with no boiling: crisp roasted gnocchi, sausage, tomatoes and melted mozzarella in 35 minutes, plus a vegetarian version and swaps.",
"To make sheet pan gnocchi, toss 1 lb uncooked shelf-stable potato gnocchi with sliced cooked sausage, cherry tomatoes, bell pepper, onion and olive oil. Roast at 425°F (220°C) for 20 minutes, add mozzarella and roast for 3 to 5 minutes more. There is no need to boil the gnocchi first. It serves 4 and takes 35 minutes.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT25M","totalTime":"PT35M","category":"Dinner","cuisine":"Italian-American",
"ingredients":["1 lb (450 g) shelf-stable potato gnocchi, uncooked","12 oz (340 g) fully cooked Italian-style sausage, sliced 1/2 inch thick","2 cups (300 g) cherry tomatoes","1 large red bell pepper, cut into 1-inch pieces","1 small red onion, cut into thin wedges","3 tbsp olive oil","3 cloves garlic, finely chopped","1 tsp dried oregano","1/2 tsp salt","1/4 tsp black pepper","5 oz (140 g) fresh mozzarella, torn and patted dry","A handful of fresh basil leaves","Grated parmesan, to serve"],
"steps":["Heat the oven to 425°F (220°C). Put a large rimmed sheet pan (about 18 x 13 inches) inside to get hot.","Break apart any gnocchi that are stuck together. In a large bowl, toss them with the sausage, tomatoes, pepper, onion, oil, oregano, salt and black pepper until everything is coated.","Carefully take out the hot pan and spread the mixture in one layer, with the gnocchi touching the metal.","Roast for 12 minutes. Add the garlic, stir, and roast for 8 minutes more, until the gnocchi are golden and the tomatoes have burst.","Scatter over the mozzarella and roast for 3 to 5 minutes until it melts.","Press a few tomatoes with the back of a spoon to make a light sauce. Top with basil and parmesan and serve straight away."]},
[("Do I need to boil gnocchi before roasting it?","No. Shelf-stable gnocchi is already cooked enough to go straight in the oven. Boiling adds water, which stops the outside from turning crisp."),
("Can I use frozen gnocchi?","Yes. Keep it frozen, don't thaw it, and add about 5 minutes to the first roasting time. It comes out softer than the shelf-stable kind."),
("Can I use raw sausage?","Yes. Squeeze it from the casing in small pieces no bigger than a walnut, and check that pork or beef sausage reaches 160°F (71°C), or chicken and turkey sausage 165°F (74°C)."),
("How do I reheat sheet pan gnocchi?","Spread it on a pan at 400°F (200°C) for 8 to 10 minutes until it reaches 165°F (74°C). The microwave works, but the gnocchi go soft.")],
[SRC_TEMP,SRC_COLD,SRC_FSIS],
"Roasting turns a packet of gnocchi crisp outside and soft in the middle, and there's no pot of water to wait for. The tomatoes burst in the oven and make the sauce for you.",
"Ingredients",
"""
## How do I get sheet pan gnocchi crispy?

- **Heat the pan first.** The gnocchi start to brown as soon as they touch it.
- **Leave space.** If the pan looks crowded, use two and swap their shelves halfway through.
- **Dry the mozzarella** with paper towels so it doesn't leak water over everything.
- **Skip the parchment** if your pan is in good shape. Bare metal browns better.

## Which gnocchi should I buy?

Look for the vacuum-sealed potato gnocchi in the pasta aisle. Refrigerated gnocchi works too, though it is stickier, so add an extra tablespoon of oil. Homemade gnocchi is too delicate for this method.

## Easy swaps

| Instead of | Use |
| --- | --- |
| Sausage | A drained can of chickpeas for a vegetarian dinner (check the cheese labels too) |
| Bell pepper | Zucchini in thick half-moons or small broccoli florets |
| Fresh mozzarella | Crumbled feta, or spoonfuls of pesto after roasting |
| Dried oregano | Italian seasoning |
| Wheat gnocchi | Gluten-free gnocchi, if the packet says it can be roasted or fried |

## What goes with sheet pan gnocchi?

It is a full meal as it is. A green salad with lemon and olive oil is enough to balance the cheese.

## How long does it keep?

Refrigerate leftovers within 2 hours and eat them within 3 to 4 days. I wouldn't freeze this one, because the gnocchi and tomatoes turn mushy once thawed.

## More easy pan dinners

Try [sheet pan sausage and vegetables](/sheet-pan-sausage-and-vegetables/), [sheet pan chicken fajitas](/sheet-pan-chicken-fajitas/) or [baked ziti](/baked-ziti/) when you want more cheese.
""".replace("I wouldn't freeze this one, because","It doesn't freeze well, because"))

CAT="30-minute dinners"
page("chicken-tortilla-soup","Chicken tortilla soup: red tomato broth with shredded chicken, black beans and corn, topped with avocado and tortilla strips",
"Easy Chicken Tortilla Soup: One Pot, Ready in 30 Minutes","Chicken tortilla soup",
"Easy chicken tortilla soup in one pot and 30 minutes: tender shredded chicken, black beans, corn and crisp tortilla strips, plus slow cooker directions.",
"For easy chicken tortilla soup, soften onion and jalapeño in oil, then add garlic, chili powder and cumin. Add fire-roasted tomatoes, chicken broth, black beans, corn and 1 lb halved chicken breasts. Simmer for 10 to 12 minutes until the chicken reaches 165°F (74°C), then shred it and finish with lime. It serves 4 in 30 minutes.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT20M","totalTime":"PT30M","category":"Soup","cuisine":"Mexican-inspired",
"ingredients":["1 tbsp olive oil","1 medium onion, chopped","1 jalapeño, seeded and finely chopped","3 cloves garlic, minced","2 tsp chili powder","1 tsp ground cumin","1/2 tsp smoked paprika","1 can (14.5 oz / 410 g) fire-roasted diced tomatoes","4 cups (950 ml) low-sodium chicken broth","1 can (15 oz / 425 g) black beans, drained and rinsed","1 cup (150 g) frozen corn","1 lb (450 g) boneless, skinless chicken breasts, halved horizontally into thin cutlets","1/2 tsp salt, plus more to taste","Juice of 1 lime","1/4 cup chopped cilantro","To serve: 2 cups tortilla chips or strips, 1 sliced avocado, sour cream, shredded cheese"],
"steps":["Heat the oil in a large pot over medium-high heat. Cook the onion and jalapeño for 4 minutes until soft.","Add the garlic, chili powder, cumin and paprika and stir for 30 seconds.","Pour in the tomatoes and broth and scrape the bottom of the pot. Add the beans, corn, chicken and salt, cover and bring to a boil.","Lower the heat and simmer gently for 10 to 12 minutes, until the thickest piece of chicken reaches 165°F (74°C).","Lift out the chicken, shred it with two forks and return it to the pot.","Turn off the heat and stir in the lime juice and cilantro. Taste for salt, then ladle into bowls and add the tortilla strips and toppings."]},
[("Can I use rotisserie chicken?","Yes. Simmer the soup for 10 minutes without the raw chicken, then stir in about 3 cups of shredded cooked chicken and heat until it is steaming, at 165°F (74°C)."),
("Is chicken tortilla soup spicy?","This one is mild to medium. Leave out the jalapeño for children, or keep the seeds and add a chopped chipotle in adobo for more heat."),
("Is it gluten-free?","It can be. Use corn tortilla chips and check the labels on the broth and chili powder, because some brands contain wheat."),
("Can I freeze chicken tortilla soup?","Yes, for 2 to 3 months at best quality. Freeze it without the chips, avocado, sour cream and cheese, and add fresh lime after reheating.")],
[SRC_TEMP,SRC_COLD,SRC_FSIS],
"This soup tastes as if it has been on the stove for hours, but the spices, smoky canned tomatoes and lime do that work in 30 minutes. Put the toppings on the table and let everyone build their own bowl.",
"Ingredients",
"""
## How do I make crispy tortilla strips?

Cut 4 small corn tortillas into thin strips and toss them with 1 tablespoon of oil and a pinch of salt. Bake on a sheet pan at 375°F (190°C) for 10 to 12 minutes, stirring once, until crisp. In the air fryer they take about 5 to 6 minutes at 350°F (175°C). Add them at the last moment so they stay crunchy.

## How do I make it thicker?

Mash half a cup of the beans before you add them. You can also simmer two torn corn tortillas in the broth, where they break down and thicken the soup.

## Can I make chicken tortilla soup in the slow cooker?

Yes. Put everything except the lime, cilantro and toppings in the slow cooker, and leave the chicken breasts whole and fully thawed. Cook on low for 5 to 6 hours or on high for 3 to 4 hours, until the chicken reaches 165°F (74°C). Shred it, then add the lime and cilantro.

## Easy swaps

| Instead of | Use |
| --- | --- |
| Chicken breasts | Boneless thighs, simmered about 5 minutes longer |
| Chicken | A second can of beans and vegetable broth for a vegetarian soup |
| Fire-roasted tomatoes | Plain diced tomatoes and a little more smoked paprika |
| Black beans | Pinto beans |
| Cilantro | Sliced green onions |

## How long does it keep?

Put leftovers in shallow containers in the fridge within 2 hours and eat them within 3 to 4 days. Reheat to 165°F (74°C).

## More bowls and Tex-Mex dinners

Next, try [slow cooker chili](/slow-cooker-chili/), [shrimp tacos](/shrimp-tacos/) or [sheet pan chicken fajitas](/sheet-pan-chicken-fajitas/).
""")

CAT="Air fryer"
page("air-fryer-pork-chops","Air fryer pork chops: a thick chop with a browned paprika crust beside green beans and a lemon wedge",
"Air Fryer Pork Chops: Juicy in 12 Minutes, No Breading","Air fryer pork chops",
"Air fryer pork chops that stay juicy: 1-inch boneless chops at 400°F for 10 to 12 minutes, with a time chart by thickness and the safe temperature.",
"Cook 1-inch boneless pork chops in the air fryer at 400°F (200°C) for 10 to 12 minutes, turning them halfway. They are done when a thermometer in the thickest part reads 145°F (63°C), followed by a 3-minute rest. Thinner 1/2-inch chops need 6 to 8 minutes, and bone-in chops take a few minutes longer.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT12M","totalTime":"PT22M","category":"Dinner","cuisine":"American",
"ingredients":["4 boneless pork loin chops, 1 inch thick (about 6 oz / 170 g each)","1 tbsp olive oil","1 tbsp brown sugar","2 tsp smoked paprika","1 tsp garlic powder","1 tsp onion powder","3/4 tsp salt","1/2 tsp black pepper","Lemon wedges, to serve"],
"steps":["Heat the air fryer to 400°F (200°C) for 3 minutes.","Pat the chops dry with paper towels and rub them all over with the oil.","Mix the sugar, paprika, garlic powder, onion powder, salt and pepper, and press the mix onto both sides of the chops.","Lay the chops in the basket in one layer without touching. Cook in two batches if they don't fit.","Cook for 6 minutes, turn them over and cook for 4 to 6 minutes more, until the thickest part reaches 145°F (63°C).","Move the chops to a warm plate and rest them for at least 3 minutes. Serve with the juices and a squeeze of lemon."]},
[("Can pork chops be a little pink inside?","Yes. At 145°F (63°C) with a 3-minute rest, a whole chop is safe even if the middle is slightly pink. Trust the thermometer more than the color."),
("Can I cook frozen pork chops in the air fryer?","Yes, as long as they are separate. Start at 360°F (180°C) for 5 minutes, add the oil and seasoning, then cook at 380°F (190°C) for 10 to 14 minutes and check for 145°F (63°C)."),
("Why are my air fryer pork chops dry?","They were probably thin or left in too long. Buy 1-inch chops and start checking the temperature 2 minutes before the time is up."),
("Can I bread them instead?","Yes. Dip the chops in flour, beaten egg and panko, spray them with oil, and cook at 375°F (190°C) for 12 to 14 minutes, turning once.")],
[SRC_TEMP,SRC_COLD,SRC_FSIS],
"Pork chops go from juicy to dry in a couple of minutes, so the thermometer matters more than the recipe. The sweet paprika rub gives you a brown crust without any breading.",
"Ingredients",
"""
## How long do pork chops take in the air fryer at 400°F?

| Chop | Time at 400°F (200°C) |
| --- | --- |
| Boneless, 1/2 inch | 6 to 8 minutes |
| Boneless, 3/4 inch | 8 to 10 minutes |
| Boneless, 1 inch | 10 to 12 minutes |
| Bone-in, 1 inch | 12 to 15 minutes |
| Boneless, 1 1/2 inch | 14 to 17 minutes |

Turn them halfway. Air fryers vary a lot, so treat these as a guide and check for 145°F (63°C) early.

## What temperature is safe for pork chops?

FoodSafety.gov gives 145°F (63°C) with a 3-minute rest for whole chops. Push the thermometer in from the side so the tip sits in the middle of the meat, away from any bone. Ground pork is different and needs 160°F (71°C).

## How do I keep pork chops juicy?

- **Buy thick chops.** Thin ones overcook before they brown.
- **Brine them if you have time.** Stir 2 tablespoons of table salt into 4 cups of cold water and soak the chops in the fridge for 30 minutes to 2 hours. Pat them dry and leave the salt out of the rub.
- **Don't skip the rest.** The juices settle and the temperature evens out.

## What goes with air fryer pork chops?

Green beans, mashed potatoes, apple sauce or coleslaw all work. If your basket is big enough, cook the beans at 400°F for 7 to 8 minutes while the chops rest.

## How do I store and reheat them?

Refrigerate leftovers within 2 hours and eat them within 3 to 4 days. Reheat in the air fryer at 350°F (175°C) for 3 to 5 minutes, until they reach 165°F (74°C). Raw chops keep in the fridge for 3 to 5 days, or 4 to 12 months in the freezer for best quality.

## More air fryer dinners

Try [air fryer chicken breast](/air-fryer-chicken-breast/), [air fryer chicken thighs](/air-fryer-chicken-thighs/) or [air fryer salmon bites](/air-fryer-salmon-bites/).
""")
