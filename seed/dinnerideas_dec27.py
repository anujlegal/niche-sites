src=open("/home/claude/niche-sites/seed/dinnerideas_dec19.py").read().split("\n# ---------- Valentine's Day ----------")[0].replace('"date":"2026-12-19"','"date":"2026-12-27"')
assert '"date":"2026-12-27"' in src
exec(src)

# ---------- Air fryer whole chicken ----------
page("air-fryer-whole-chicken","Air fryer whole chicken: a golden roast chicken with crisp skin on a board with lemon halves and thyme (illustrative photo)",
"Air Fryer Whole Chicken: Crispy Roast Chicken in About an Hour","Air fryer whole chicken",
"Air fryer whole chicken: a 3 1/2 to 4 lb bird at 360°F for 50 to 60 minutes, breast side down first, with a times chart by weight, rub, gravy and carving tips.",
"Air fryer",
"Air fry a 3 1/2 to 4 lb (1.6 to 1.8 kg) whole chicken at 360°F (180°C) for 50 to 60 minutes: breast side down for the first 30 minutes, then breast side up for 20 to 30 more, until the thickest part of the thigh reads 165°F (74°C). Rest it 10 minutes before carving. You need an air fryer of at least 5.5 to 6 quarts.",
{"yield":"4","prepTime":"PT10M","cookTime":"PT55M","totalTime":"PT65M","category":"Dinner","cuisine":"American",
"ingredients":["1 whole chicken, 3 1/2 to 4 lb (1.6 to 1.8 kg), giblets removed","1 tbsp olive oil","1 1/4 tsp salt","1 tsp smoked paprika","1 tsp garlic powder","1/2 tsp onion powder","1/2 tsp dried thyme","1/2 tsp dried rosemary, crushed","1/2 tsp black pepper","1/2 lemon, plus wedges to serve","2 garlic cloves, lightly crushed"],
"steps":["Check that the chicken fits in your air fryer basket with at least 1 inch (2.5 cm) of space above it. Pat it very dry inside and out with paper towels.","Mix the salt, paprika, garlic powder, onion powder, thyme, rosemary and pepper. Rub the chicken all over with the oil, then the seasoning, including under the breast skin. Put the lemon half and garlic inside the cavity and tie the legs together with kitchen string if you have it.","Preheat the air fryer to 360°F (180°C) for 3 to 5 minutes. Lightly oil the basket.","Place the chicken breast side down in the basket and air fry for 30 minutes.","Using tongs and a wad of paper towels, carefully turn the chicken breast side up. Air fry for 20 to 30 minutes more, until the skin is deep golden.","Check the temperature in the thickest part of the thigh, not touching the bone: it should read at least 165°F (74°C), and the breast at least 165°F too. Rest the chicken on a board for 10 minutes, then carve and serve with lemon wedges."]},
[("How long does a whole chicken take in the air fryer?","About 50 to 60 minutes at 360°F (180°C) for a 3 1/2 to 4 lb (1.6 to 1.8 kg) bird, or roughly 14 to 15 minutes per pound. A 3 lb chicken can be done in 45 minutes and a 5 lb one may need 70 to 75. Go by a thermometer, not the clock."),
("What size air fryer do I need for a whole chicken?","Most basket air fryers of 5.5 to 6 quarts fit a chicken up to about 4 lb. For a 5 lb bird you usually need 7 quarts or more. The chicken shouldn't touch the heating element at the top."),
("Should I cook a whole chicken breast side up or down?","Start breast side down so the breast stays juicy and the back browns, then flip so the breast skin crisps for the second half. Cooking only breast side up works but can dry the breast before the thighs are done."),
("What temperature should a whole chicken reach?","165°F (74°C) in the thickest part of the thigh and breast, measured without touching bone, per FoodSafety.gov's safe minimum internal temperature chart."),
("How do I store and reheat leftover chicken?","Refrigerate carved chicken within 2 hours and eat it within 3 to 4 days, or freeze it. Reheat in the air fryer at 350°F (175°C) for 5 to 8 minutes until hot all the way through, or use it cold in salads and sandwiches.")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"A whole roast chicken in the air fryer comes out with crackly skin and juicy meat, and it frees up the oven for sides. It is a Sunday-style dinner that works on a weeknight.",
"Air fryer whole chicken ingredients",
"""
## Air fryer whole chicken times by weight

| Chicken weight | Temperature | Approximate time |
| --- | --- | --- |
| 3 lb (1.4 kg) | 360°F (180°C) | 45 to 50 minutes |
| 3 1/2 lb (1.6 kg) | 360°F (180°C) | 50 to 55 minutes |
| 4 lb (1.8 kg) | 360°F (180°C) | 55 to 60 minutes |
| 4 1/2 lb (2 kg) | 350°F (175°C) | 60 to 70 minutes |
| 5 lb (2.3 kg) | 350°F (175°C) | 70 to 75 minutes |

Larger birds cook at a slightly lower temperature so the skin doesn't burn before the inside is done. Air fryers vary, so start checking 10 minutes early.

## Tips for the crispiest skin

- **Dry brine if you can.** Salt the chicken and leave it uncovered in the fridge for 8 to 24 hours. The skin dries out and crisps beautifully.
- **Don't skip the flip.** It browns both sides and keeps the breast moist.
- **Rest before carving.** Ten minutes lets the juices settle so they stay in the meat.
- **Save the drippings.** Pour the juices from the bottom of the drawer into a small pan, add 1 cup (240 ml) chicken broth, simmer and thicken with 1 tbsp cornstarch mixed into 2 tbsp cold water for a quick gravy.

## Flavor swaps

- **Lemon pepper:** replace the paprika, thyme and rosemary with 2 tsp lemon pepper seasoning.
- **Honey garlic glaze:** brush with our [honey garlic chicken](/honey-garlic-chicken/) sauce for the last 5 minutes.
- **Cajun:** use 2 tsp Cajun seasoning and cut the salt to 1/2 tsp, since most blends are salty.

## What to serve with air fryer whole chicken

Mashed potatoes, roasted carrots, a green salad or rice all work. Short on time? Cook pieces instead: [air fryer chicken legs](/air-fryer-chicken-legs/), [air fryer chicken thighs](/air-fryer-chicken-thighs/) or [air fryer chicken breast](/air-fryer-chicken-breast/) take 15 to 35 minutes.
""")

# ---------- 30-minute chicken stir fry ----------
page("chicken-stir-fry","Chicken stir fry: sliced chicken with broccoli, red pepper, snap peas and carrots in a glossy sauce in a wok (illustrative photo)",
"Easy Chicken Stir Fry in 30 Minutes with Vegetables","Chicken stir fry",
"Easy chicken stir fry in 30 minutes: thin-sliced chicken, broccoli, peppers and snap peas in a garlic, ginger and soy sauce, with swaps and storage tips.",
"30-minute dinners",
"Slice 1 1/4 lb (570 g) chicken breast thinly, toss with cornstarch and soy, and stir fry over high heat for 4 to 5 minutes until cooked through. Stir fry broccoli, pepper, snap peas and carrot for 3 to 4 minutes, add garlic and ginger, then the chicken and a soy, honey and oyster sauce for 1 to 2 minutes until glossy. Serves 4 in 30 minutes.",
{"yield":"4","prepTime":"PT15M","cookTime":"PT15M","totalTime":"PT30M","category":"Dinner","cuisine":"Asian-inspired",
"ingredients":["1 1/4 lb (570 g) boneless skinless chicken breast or thighs","1 tbsp cornstarch, plus 2 tsp for the sauce","1 tbsp soy sauce, plus 3 tbsp for the sauce","2 tbsp oyster sauce","1 tbsp honey","1 tsp toasted sesame oil","1/2 cup (120 ml) chicken broth or water","2 tbsp neutral oil, such as vegetable or peanut oil","2 cups (180 g) small broccoli florets","1 red bell pepper, sliced","1 cup (100 g) snap peas or snow peas","1 medium carrot, thinly sliced on an angle","3 garlic cloves, minced","1 tbsp fresh ginger, grated","2 green onions, sliced","Cooked rice or noodles, to serve"],
"steps":["Slice the chicken across the grain into thin strips about 1/4 inch (6 mm) thick. Toss with 1 tbsp cornstarch and 1 tbsp soy sauce and set aside while you prep the vegetables.","Whisk the sauce: 3 tbsp soy sauce, the oyster sauce, honey, sesame oil, broth and 2 tsp cornstarch.","Heat 1 tbsp oil in a wok or large skillet over high heat until shimmering. Add the chicken in a single layer and cook for 2 minutes without stirring, then stir fry 2 to 3 minutes more until golden and cooked through to 165°F (74°C). Move it to a plate.","Add the remaining 1 tbsp oil. Add the broccoli and carrot with 2 tbsp water and stir fry for 2 minutes. Add the pepper and snap peas and stir fry for 1 to 2 minutes, until bright and just tender.","Push the vegetables to the side, add the garlic and ginger to the space and stir for 30 seconds, until fragrant.","Return the chicken. Stir the sauce, pour it in and toss for 1 to 2 minutes until it bubbles and turns glossy. Top with green onions and serve over rice or noodles."]},
[("How do I keep chicken tender in a stir fry?","Slice it thinly across the grain, coat it in a little cornstarch and soy before cooking, and cook it fast over high heat in a single layer. Take it out as soon as it is cooked and add it back at the end so it doesn't overcook."),
("Can I use chicken thighs?","Yes. Boneless thighs stay juicier and are harder to overcook. Slice them the same way and allow an extra minute or so in the pan."),
("What vegetables can I use?","Any quick-cooking vegetables: mushrooms, zucchini, bok choy, baby corn, green beans or frozen stir fry mix. Add hard ones like carrots and broccoli first and leafy ones last."),
("Can I make it without oyster sauce?","Replace it with 1 tbsp hoisin sauce, or an extra tablespoon of soy sauce and 1 tsp more honey. For gluten-free, use tamari and a gluten-free oyster sauce."),
("How long does chicken stir fry keep?","Refrigerate within 2 hours and eat within 3 to 4 days. Reheat in a hot pan with a splash of water, or in the microwave, until steaming hot all the way through.")],
[SRC_TEMP,SRC_COLD,SRC_LEFT],
"A chicken stir fry is one of the fastest dinners you can make from scratch. Prep everything before the pan gets hot, and the cooking takes about 10 minutes.",
"Chicken stir fry ingredients",
"""
## Tips for a better stir fry

- **Prep first.** Slice everything and mix the sauce before you turn on the heat; stir frying moves too fast to chop as you go.
- **Use high heat and don't crowd the pan.** If your pan is small, cook the chicken in two batches so it browns instead of steaming.
- **Cut vegetables to similar sizes.** They cook evenly and finish at the same time.
- **Thicken at the end.** The cornstarch in the sauce turns it glossy in a minute; add a splash of water if it gets too thick.

## Make it your own

- **Spicy:** add 1 to 2 tsp chili garlic sauce or a pinch of red pepper flakes to the sauce.
- **Honey garlic:** double the honey and garlic for a sweeter sauce, like our [honey garlic chicken](/honey-garlic-chicken/).
- **Beef or shrimp:** try our [beef stir fry](/beef-stir-fry/) or swap in shrimp, cooking them for just 2 to 3 minutes.

## What to serve with chicken stir fry

Steamed jasmine rice, egg noodles or leftover rice made into [chicken fried rice](/chicken-fried-rice/). More quick chicken dinners: [garlic butter chicken bites](/garlic-butter-chicken-bites/) and [lemon pepper chicken](/lemon-pepper-chicken/).
""")
