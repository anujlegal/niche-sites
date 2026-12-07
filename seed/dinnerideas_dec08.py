import yaml
OUT="/home/claude/niche-sites/sites/dinnerideas/content/"
SRC_TEMP={"title":"FoodSafety.gov: Safe minimum internal temperatures chart (checked Dec 2026)","url":"https://www.foodsafety.gov/food-safety-charts/safe-minimum-internal-temperatures"}
SRC_LEFT={"title":"USDA FSIS: Leftovers and food safety (checked Dec 2026)","url":"https://www.fsis.usda.gov/food-safety/safe-food-handling-and-preparation/food-safety-basics/leftovers-and-food-safety"}
def mins(iso): return int(iso[2:-1])
def page(slug, fm, intro, tips, more):
    r=fm["recipe"]
    body=[intro,"",'<table class="left"><tr><th>Prep</th><th>Cook</th><th>Total</th><th>Serves</th></tr><tr><td>%d min</td><td>%d min</td><td>%d min</td><td>%s</td></tr></table>'%(mins(r["prepTime"]),mins(r["cookTime"]),mins(r["totalTime"]),fm.pop("servesLabel")),"","## Ingredients",""]
    body+=["- "+i for i in r["ingredients"]]
    body+=["","## Method",""]+["%d. %s"%(n+1,s) for n,s in enumerate(r["steps"])]
    body+=["","## Tips",""]+["- "+t for t in tips]+["","## More easy dinners","",more]
    text="---\n"+yaml.safe_dump(fm,sort_keys=False,allow_unicode=True,width=10000)+"---\n\n"+"\n".join(body)+"\n"
    assert "—" not in text and "–" not in text
    open(OUT+slug+".md","w").write(text); print(slug,len(text.split()))

D="2026-12-08"

page("chicken-fried-rice",{
"image":"/images/chicken-fried-rice.webp","imageAlt":"Chicken fried rice in a black skillet with scrambled egg, peas, carrots and green onions","imageW":1200,"imageH":675,
"title":"Chicken Fried Rice in 25 Minutes: Better Than Takeout",
"listTitle":"Chicken fried rice",
"description":"Easy chicken fried rice in 25 minutes: day-old rice, diced chicken, egg, peas and carrots stir-fried with soy sauce and sesame oil in one pan.",
"category":"30-minute dinners","type":"recipe","date":D,
"answer":"Stir-fry 1 lb diced chicken in a hot oiled pan until it reaches 165°F (74°C), then set aside. Scramble 3 eggs, add onion, garlic and 1 1/2 cups peas and carrots, then 4 cups cold cooked rice. Toss with 3 tbsp soy sauce, 1 tsp sesame oil, the chicken and green onions until hot. Serves 4 in about 25 minutes.",
"recipe":{"yield":"4","prepTime":"PT10M","cookTime":"PT15M","totalTime":"PT25M","category":"Dinner","cuisine":"Chinese-American",
"ingredients":["4 cups (about 600 g) cold cooked long-grain rice, ideally a day old","1 lb (450 g) boneless skinless chicken breast or thighs, cut into 1/2 inch (1.5 cm) pieces","3 large eggs, beaten","1 1/2 cups (200 g) frozen peas and carrots","1 small onion, finely chopped","3 cloves garlic, minced","3 tbsp soy sauce (or to taste)","1 tbsp oyster sauce (optional)","1 tsp toasted sesame oil","3 tbsp neutral oil, divided","4 green onions, sliced","1/4 tsp white or black pepper"],
"steps":["Break up any clumps in the cold rice with your fingers so the grains separate.","Heat 1 tbsp oil in a large skillet or wok over high heat. Add the chicken with a pinch of salt and stir-fry for 5 to 6 minutes until browned and cooked to 165°F (74°C). Move to a plate.","Add another 1 tbsp oil, pour in the eggs and scramble for about 1 minute until just set. Push them to one side or move them to the plate.","Add the last 1 tbsp oil, the onion and the peas and carrots. Stir-fry for 2 to 3 minutes, then add the garlic for 30 seconds.","Add the rice and spread it out. Let it sit for 1 minute to toast, then stir-fry for 2 to 3 minutes until hot.","Pour the soy sauce and oyster sauce around the edge of the pan, return the chicken and egg, add the pepper and toss well.","Turn off the heat, stir in the sesame oil and green onions, taste for salt and serve."]},
"faq":[{"q":"Can I use freshly cooked rice for fried rice?","a":"You can, but it turns sticky. Spread fresh rice on a tray and chill it uncovered for 30 to 60 minutes first so the grains dry out."},
{"q":"How long does leftover chicken fried rice keep?","a":"Refrigerate it within 2 hours of cooking in a shallow container and eat it within 3 to 4 days. Reheat until steaming hot all the way through."},
{"q":"What can I use instead of chicken?","a":"Shrimp (cook for 2 to 3 minutes until pink), diced ham, leftover roast pork or firm tofu all work. Keep the same steps."},
{"q":"Can I make it without soy sauce?","a":"Use tamari for gluten free or coconut aminos for a lower-sodium, soy-free version. Add a little extra salt if needed."}],
"sources":[SRC_TEMP,SRC_LEFT],"servesLabel":"4"},
"The best use for leftover rice. Cold rice, a very hot pan and not too much sauce are what make takeout-style fried rice at home.",
["Cook in two batches if your pan is small; crowding steams the rice instead of frying it.","Add soy sauce around the hot edge of the pan, not the middle, for a slightly toasty flavour.","Use any leftover vegetables: corn, diced peppers, broccoli or bean sprouts.","Cool leftover rice quickly and refrigerate it within 2 hours, then use it within a few days."],
"More fast dinners: [beef stir fry](/beef-stir-fry/), [honey garlic chicken](/honey-garlic-chicken/) or [teriyaki salmon](/teriyaki-salmon/).")

page("butter-chicken",{
"image":"/images/butter-chicken.webp","imageAlt":"Butter chicken in a creamy tomato sauce with cilantro, served with basmati rice and naan","imageW":1200,"imageH":675,
"title":"Easy Butter Chicken in 40 Minutes: Creamy One-Pan Recipe",
"listTitle":"Butter chicken",
"description":"Easy butter chicken in 40 minutes: tender chicken thighs in a creamy, mildly spiced tomato butter sauce, made in one pan. Serve with rice or naan.",
"category":"30-minute dinners","type":"recipe","date":D,
"answer":"Marinate 1 1/2 lb diced chicken thighs in yogurt and spices for 15 minutes, then sear until browned. Cook onion, garlic and ginger in butter, add garam masala, cumin and 1 cup tomato puree, simmer, then stir in 1/2 cup cream. Return the chicken and simmer until it reaches 165°F (74°C). Serves 4 in about 40 minutes.",
"recipe":{"yield":"4","prepTime":"PT20M","cookTime":"PT20M","totalTime":"PT40M","category":"Dinner","cuisine":"Indian",
"ingredients":["1 1/2 lb (680 g) boneless skinless chicken thighs, cut into bite-size pieces","1/2 cup (120 g) plain yogurt","2 tsp garam masala, divided","1 tsp ground cumin","1 tsp Kashmiri chili powder or mild paprika","1 tsp salt, divided","1 tbsp neutral oil","3 tbsp butter","1 medium onion, finely chopped","4 cloves garlic, grated","1 tbsp fresh ginger, grated","1 cup (240 g) tomato puree (passata)","1/2 cup (120 ml) heavy cream","1 tsp sugar or honey (optional)","1 tsp dried fenugreek leaves (kasuri methi, optional)","Fresh cilantro, rice or naan to serve"],
"steps":["Mix the yogurt, 1 tsp garam masala, the cumin, chili powder and 1/2 tsp salt. Stir in the chicken and leave for 15 minutes (or up to a day in the fridge).","Heat the oil in a large skillet over medium-high heat. Add the chicken, shaking off excess marinade, and sear for 3 to 4 minutes per side until browned. It does not need to be cooked through yet. Move to a plate.","Lower the heat to medium and melt the butter. Cook the onion for 5 minutes until soft, then add the garlic and ginger for 1 minute.","Stir in the remaining 1 tsp garam masala, then the tomato puree and remaining 1/2 tsp salt. Simmer for 5 minutes, stirring, until slightly thickened.","Stir in the cream, sugar and fenugreek leaves. Return the chicken with its juices.","Simmer gently for 6 to 8 minutes until the chicken reaches 165°F (74°C) in the thickest piece and the sauce coats a spoon. Taste for salt and finish with cilantro."]},
"faq":[{"q":"Is butter chicken spicy?","a":"This version is mild. Kashmiri chili powder adds colour more than heat. Add 1/4 tsp cayenne or a chopped green chili if you want it hotter."},
{"q":"Can I use chicken breast instead of thighs?","a":"Yes. Breast cooks faster and dries out sooner, so simmer it only until it reaches 165°F (74°C), usually 5 to 6 minutes."},
{"q":"What can I use instead of heavy cream?","a":"Half-and-half, evaporated milk or full-fat coconut milk all work. Keep the heat low after adding them so they do not split."},
{"q":"How do I store and reheat butter chicken?","a":"Refrigerate within 2 hours and eat within 3 to 4 days, or freeze for up to 3 months. Reheat gently on the stove with a splash of water until steaming hot."}],
"sources":[SRC_TEMP,SRC_LEFT],"servesLabel":"4"},
"Rich, creamy and gently spiced, butter chicken is the curry most people fall for first. This one-pan version uses chicken thighs so it stays tender.",
["A quick yogurt marinade makes the chicken more tender; overnight is even better.","Blend the sauce with a stick blender before adding the chicken for a restaurant-smooth finish.","Kasuri methi gives the classic restaurant flavour; leave it out if you cannot find it.","Make it ahead: the sauce tastes even better the next day."],
"Love saucy chicken? Try [honey garlic chicken](/honey-garlic-chicken/) or [chicken alfredo](/chicken-alfredo/). For a meat-free night, make [black bean burgers](/black-bean-burgers/).")

page("baked-ziti",{
"image":"/images/baked-ziti.webp","imageAlt":"Baked ziti with bubbling melted mozzarella and tomato sauce in a baking dish, one serving scooped out","imageW":1200,"imageH":675,
"title":"Easy Baked Ziti: Cheesy Make-Ahead Dinner for 8",
"listTitle":"Baked ziti",
"description":"Easy baked ziti with Italian sausage, marinara, ricotta and melted mozzarella. Make it ahead, bake for 25 minutes and feed 8. Includes freezing tips.",
"category":"Holiday dinners","type":"recipe","date":D,
"answer":"Boil 1 lb ziti for 2 minutes less than the package says. Brown 1 lb Italian sausage to 160°F (71°C), add a 24 oz jar of marinara, then mix with the pasta, 15 oz ricotta, an egg and Parmesan. Spread in a 9x13 dish, top with 3 cups mozzarella and bake at 375°F (190°C) for 25 to 30 minutes. Serves 8.",
"recipe":{"yield":"8","prepTime":"PT20M","cookTime":"PT35M","totalTime":"PT55M","category":"Dinner","cuisine":"Italian-American",
"ingredients":["1 lb (450 g) ziti or penne","1 lb (450 g) Italian sausage, casings removed (or lean ground beef)","1 small onion, finely chopped","3 cloves garlic, minced","1 jar (24 oz / 680 g) marinara sauce","1 can (14.5 oz / 410 g) crushed tomatoes","15 oz (425 g) ricotta","1 large egg","3/4 cup (60 g) grated Parmesan, divided","3 cups (340 g) shredded low-moisture mozzarella, divided","1 tsp dried Italian seasoning","Salt and pepper","Fresh basil, to serve"],
"steps":["Heat the oven to 375°F (190°C) and grease a 9x13 inch baking dish.","Cook the ziti in well-salted boiling water for 2 minutes less than the package time. Drain.","Meanwhile, brown the sausage and onion in a large pan over medium-high heat, breaking it up, for 7 to 8 minutes until no pink remains and it reaches 160°F (71°C). Drain excess fat, add the garlic for 1 minute.","Stir in the marinara, crushed tomatoes and Italian seasoning and simmer for 5 minutes. Season to taste.","In a bowl mix the ricotta, egg, half the Parmesan and 1 cup mozzarella.","Toss the pasta with the meat sauce. Spread half in the dish, dot with the ricotta mixture, then cover with the rest of the pasta.","Top with the remaining 2 cups mozzarella and Parmesan. Bake uncovered for 25 to 30 minutes until bubbling and golden. Rest for 10 minutes, then scatter with basil."]},
"faq":[{"q":"Can I make baked ziti ahead?","a":"Yes. Assemble it, cover and refrigerate for up to a day. Bake straight from the fridge, covered with foil for 20 minutes, then uncovered for 20 to 25 minutes until hot in the middle."},
{"q":"Can I freeze baked ziti?","a":"Freeze it unbaked or baked, well wrapped, for up to 3 months. Thaw overnight in the fridge and bake until it reaches 165°F (74°C) in the centre."},
{"q":"Can I make it vegetarian?","a":"Leave out the sausage and add sauteed mushrooms, spinach or zucchini to the sauce. Use a vegetarian Parmesan if needed."},
{"q":"Why is my baked ziti dry?","a":"The pasta absorbs sauce as it bakes. Undercook the pasta by 2 minutes and use plenty of sauce; add a splash of water before reheating leftovers."}],
"sources":[SRC_TEMP,SRC_LEFT],"servesLabel":"8"},
"A big, bubbling pan of baked ziti feeds a crowd and can be made a day ahead, which makes it a stress-free choice for busy December nights and holiday guests.",
["Low-moisture mozzarella melts without making the dish watery.","Penne or rigatoni work if you cannot find ziti.","Halve the recipe in an 8x8 dish for 4 people and bake for about 20 minutes.","Leftovers keep in the fridge for 3 to 4 days; reheat portions until steaming hot."],
"Planning holiday meals? See [Christmas dinner ideas](/christmas-dinner-ideas/) and [leftover turkey recipes](/leftover-turkey-recipes/). For a quicker pasta, try [one-pot creamy tomato pasta](/one-pot-creamy-tomato-pasta/).")
