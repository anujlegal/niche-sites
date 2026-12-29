R="/home/claude/niche-sites/sites/"
L={
"menuprices/content/bojangles-menu-prices.md":"Comparing breakfast biscuits? See [Waffle House menu prices](/waffle-house-menu-prices/) and [fast food breakfast prices](/fast-food-breakfast-prices/).",
"menuprices/content/mcdonalds-breakfast-hours.md":"What does breakfast cost? Compare chains in [fast food breakfast prices](/fast-food-breakfast-prices/), or see [Waffle House menu prices](/waffle-house-menu-prices/).",
"menuprices/content/cheapest-pizza-deals.md":"More pizza prices: [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/) and [MOD Pizza menu prices](/mod-pizza-menu-prices/).",
"menuprices/content/dominos-menu-prices.md":"How does Domino's compare with Papa Johns? See [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/).",
"menuprices/content/dominos-vs-pizza-hut-prices.md":"Next matchup: [Domino's vs Papa Johns prices](/dominos-vs-papa-johns-prices/).",
"menuprices/content/cheapest-fast-food-value-menus.md":"Looking for the cheapest breakfast? See [fast food breakfast prices](/fast-food-breakfast-prices/).",
"menuprices/content/dunkin-menu-prices.md":"Compare Dunkin' breakfast with other chains in [fast food breakfast prices](/fast-food-breakfast-prices/).",
"sendwishes/content/valentines-day-messages.md":"Writing to your children? See [Valentine's Day messages for kids](/valentines-day-messages-for-kids/).",
"sendwishes/content/birthday-wishes-for-son.md":"For February 14, see [Valentine's Day messages for kids](/valentines-day-messages-for-kids/), with notes for sons and daughters.",
"sendwishes/content/birthday-wishes-for-daughter.md":"For February 14, see [Valentine's Day messages for kids](/valentines-day-messages-for-kids/), with notes for daughters and sons.",
"sendwishes/content/thank-you-messages-for-coworkers.md":"Someone new on the team? See [welcome messages for a new employee](/welcome-messages-for-new-employee/).",
"sendwishes/content/work-anniversary-messages.md":"Greeting a new hire instead? See [welcome messages for a new employee](/welcome-messages-for-new-employee/).",
"sendwishes/content/farewell-messages-for-coworker.md":"Welcoming their replacement? Try our [welcome messages for a new employee](/welcome-messages-for-new-employee/).",
"dinnerideas/content/chicken-alfredo.md":"Another creamy chicken dinner: [Tuscan chicken](/tuscan-chicken/) with sun-dried tomatoes and spinach, in 30 minutes.",
"dinnerideas/content/honey-garlic-chicken-breast.md":"Prefer a creamy sauce? Try [Tuscan chicken](/tuscan-chicken/), made with the same thin cutlets.",
"dinnerideas/content/air-fryer-chicken-breast.md":"Want a filling? Try [air fryer stuffed chicken breast](/air-fryer-stuffed-chicken-breast/) with spinach and cream cheese.",
"dinnerideas/content/garlic-butter-chicken-bites.md":"More quick chicken: [Tuscan chicken](/tuscan-chicken/) and [air fryer stuffed chicken breast](/air-fryer-stuffed-chicken-breast/).",
}
for p,line in L.items():
    s=open(R+p).read()
    if line in s: continue
    s=s.rstrip("\n")+"\n\n"+line+"\n"
    assert "\u2014" not in s
    open(R+p,"w").write(s); print("linked",p)
