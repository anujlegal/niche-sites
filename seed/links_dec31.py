R="/home/claude/niche-sites/sites/"
L={
"menuprices/content/fast-food-family-meal-prices.md":"Ordering for one child? Compare [fast food kids meal prices](/fast-food-kids-meal-prices/).",
"menuprices/content/cheapest-fast-food-value-menus.md":"Cheapest meals for children: [fast food kids meal prices](/fast-food-kids-meal-prices/).",
"menuprices/content/culvers-menu-prices.md":"How do Culver's kids' meals compare? See [fast food kids meal prices](/fast-food-kids-meal-prices/).",
"menuprices/content/wingstop-menu-prices.md":"How does Wingstop compare with pizza and chicken chains? See [fast food wings prices](/fast-food-wings-prices/), with the price per wing.",
"menuprices/content/dominos-vs-papa-johns-prices.md":"Wings at every chain, with the price per wing: [fast food wings prices](/fast-food-wings-prices/).",
"menuprices/content/pizza-hut-menu-prices.md":"Compare Pizza Hut wings with Domino's, Papa Johns, KFC and Popeyes in [fast food wings prices](/fast-food-wings-prices/).",
"menuprices/content/bojangles-menu-prices.md":"How does Bojangles compare with Popeyes? See [Popeyes vs Bojangles prices](/popeyes-vs-bojangles-prices/).",
"menuprices/content/popeyes-menu-prices.md":"Popeyes against a Southern rival: [Popeyes vs Bojangles prices](/popeyes-vs-bojangles-prices/).",
"menuprices/content/popeyes-vs-churchs-prices.md":"Next matchup: [Popeyes vs Bojangles prices](/popeyes-vs-bojangles-prices/).",
"menuprices/content/captain-ds-menu-prices.md":"How does Captain D's compare with its biggest rival? See [Captain D's vs Long John Silver's prices](/captain-ds-vs-long-john-silvers-prices/).",
"menuprices/content/long-john-silvers-menu-prices.md":"Compare the two seafood chains in [Captain D's vs Long John Silver's prices](/captain-ds-vs-long-john-silvers-prices/).",
"dinnerideas/content/air-fryer-chicken-thighs.md":"Using boneless, skinless thighs? Follow [air fryer boneless chicken thighs](/air-fryer-boneless-chicken-thighs/): about 12 to 14 minutes at 400°F.",
"dinnerideas/content/air-fryer-chicken-breast.md":"Prefer dark meat? Try [air fryer boneless chicken thighs](/air-fryer-boneless-chicken-thighs/), which stay juicy in about 15 minutes.",
"dinnerideas/content/teriyaki-salmon.md":"Same sauce, different protein: [chicken teriyaki](/chicken-teriyaki/) in 25 minutes.",
"dinnerideas/content/chicken-fried-rice.md":"Serve it with [chicken teriyaki](/chicken-teriyaki/) or [honey garlic chicken](/honey-garlic-chicken/) for a takeout-style night in.",
"sendwishes/content/valentines-day-messages.md":"Apart this year? See [long distance Valentine's Day messages](/valentines-day-messages-long-distance/).",
"sendwishes/content/valentines-day-messages-for-boyfriend.md":"Miles apart? Try our [long distance Valentine's Day messages](/valentines-day-messages-long-distance/).",
"sendwishes/content/valentines-day-messages-for-girlfriend.md":"Miles apart? Try our [long distance Valentine's Day messages](/valentines-day-messages-long-distance/).",
"sendwishes/content/anniversary-wishes-for-husband.md":"Celebrating Mom and Dad? See [anniversary wishes for parents](/anniversary-wishes-for-parents/).",
"sendwishes/content/anniversary-wishes-for-wife.md":"Celebrating Mom and Dad? See [anniversary wishes for parents](/anniversary-wishes-for-parents/).",
"sendwishes/content/birthday-wishes-for-mom.md":"For your parents' big day together, see [anniversary wishes for parents](/anniversary-wishes-for-parents/).",
}
for p,line in L.items():
    t=open(R+p).read(); slug=line.split("](")[1].split(")")[0]
    assert "—" not in line
    if slug in t: print("already",p,slug); continue
    open(R+p,"w").write(t.rstrip()+"\n\n"+line+"\n"); print("ok",p)
