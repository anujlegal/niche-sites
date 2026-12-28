R="/home/claude/niche-sites/sites/"
L={
"menuprices/content/wendys-menu-prices.md":"How does Wendy's compare with the Whopper? See [Wendy's vs Burger King prices](/wendys-vs-burger-king-prices/).",
"menuprices/content/burger-king-menu-prices.md":"Whopper or Baconator? Compare them in [Wendy's vs Burger King prices](/wendys-vs-burger-king-prices/).",
"menuprices/content/churchs-texas-chicken-menu-prices.md":"Compare Church's with its biggest rival in [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/), or see where its $2.49 sandwich ranks in [fast food chicken sandwich prices](/fast-food-chicken-sandwich-prices/).",
"menuprices/content/popeyes-menu-prices.md":"More comparisons: [fast food chicken sandwich prices](/fast-food-chicken-sandwich-prices/) and [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/).",
"menuprices/content/popeyes-tenders-price.md":"How do Popeyes tenders compare with Church's? See [Popeyes vs Church's prices](/popeyes-vs-churchs-prices/) and [fast food nugget prices](/fast-food-nugget-prices/).",
"menuprices/content/kfc-bucket-of-the-day.md":"The Monday nuggets bucket is the cheapest per piece we track: see [fast food nugget prices](/fast-food-nugget-prices/).",
"menuprices/content/wendys-deals.md":"Compare Wendy's with other chains: [fast food nugget prices](/fast-food-nugget-prices/) and [Wendy's vs Burger King prices](/wendys-vs-burger-king-prices/).",
"sendwishes/content/mothers-day-messages.md":"Valentine's Day comes first: see [Valentine's Day messages for mom](/valentines-day-messages-for-mom/).",
"sendwishes/content/birthday-wishes-for-mom.md":"For February 14, see [Valentine's Day messages for mom](/valentines-day-messages-for-mom/).",
"sendwishes/content/work-anniversary-messages.md":"Want to thank a colleague? See [thank you messages for coworkers](/thank-you-messages-for-coworkers/).",
"sendwishes/content/farewell-messages-for-coworker.md":"Leaving yourself? Say thanks with our [thank you messages for coworkers](/thank-you-messages-for-coworkers/).",
"dinnerideas/content/honey-garlic-chicken.md":"Prefer white meat? Try [honey garlic chicken breast](/honey-garlic-chicken-breast/), made with thin cutlets in 25 minutes.",
"dinnerideas/content/air-fryer-chicken-breast.md":"Want a sticky glaze? See [honey garlic chicken breast](/honey-garlic-chicken-breast/). For a bigger roast, try [air fryer turkey breast](/air-fryer-turkey-breast/).",
"dinnerideas/content/leftover-turkey-recipes.md":"Cooking a smaller roast? See [air fryer turkey breast](/air-fryer-turkey-breast/).",
"dinnerideas/content/air-fryer-whole-chicken.md":"Another easy air fryer roast: [air fryer turkey breast](/air-fryer-turkey-breast/).",
}
for p,line in L.items():
    s=open(R+p).read()
    href=line.split("](")[1].split(")")[0]
    if line in s: continue
    s=s.rstrip("\n")+"\n\n"+line+"\n"
    assert "\u2014" not in s
    open(R+p,"w").write(s); print("linked",p)
