src=open("/home/claude/niche-sites/seed/sendwishes_dec16.py").read().split('\npage("christmas-messages-for-neighbours')[0]
for a,b in [('"date":"2026-12-16"}','"sources":[{"title":t,"url":u} for t,u in SRC],"date":"2026-12-18"}'),('{"christmas-messages-for-neighbours","new-year-messages-for-boss","good-morning-messages"}','{"galentines-day-messages","ramadan-mubarak-wishes","eid-mubarak-wishes"}')]:
    assert src.count(a)==1; src=src.replace(a,b)
exec(src)
GULF=("Gulf News: Ramadan, Eid Al Fitr and Eid Al Adha 2027 dates (16 Oct 2026)","https://gulfnews.com/living-in-uae/ask-us/ramadan-2027-eid-al-fitr-eid-al-adha-uae-public-holidays-1.500712923")
KT=("Khaleej Times: Ramadan and Eid 2027 likely dates (updated 1 Sep 2026)","https://www.khaleejtimes.com/uae/ramadan-eid-al-fitr-eid-al-adha-2027-likely-dates")

SRC=[("History.com: What is Galentine's Day? (updated 13 Feb 2026)","https://www.history.com/articles/what-is-galentines-day")]
page("galentines-day-messages","Galentine's Day messages: two pink envelopes with pink tulips, heart-shaped cookies and coffee cups",
"Galentine's Day Messages for Friends: {n} to Copy","Galentine's Day messages",
"{n} Galentine's Day messages for friends: short texts, funny lines, heartfelt notes for a best friend, group chat messages and party invites for February 13.",
"Holiday wishes",
"A good Galentine's Day message tells a friend what she means to you in a line or two. For example: Happy Galentine's Day! Thank you for being the friend I call first, whatever the news is. Galentine's Day is February 13, the day before Valentine's Day. In 2027 that is a Saturday, so it's an easy one to spend together.",
[("What do you say on Galentine's Day?","Happy Galentine's Day is the usual greeting. Add one thing you love about your friend or a memory you share, and it becomes a message worth keeping."),
("When is Galentine's Day 2027?","Saturday, February 13, 2027. Valentine's Day is the next day, Sunday, February 14."),
("Where does Galentine's Day come from?","The sitcom Parks and Recreation. An episode called Galentine's Day first aired on NBC in February 2010, and people began celebrating it in real life."),
("Can you send a Galentine's message to anyone?","Yes. It started as a day for women and their female friends, but many people use it for any close friend, a sister, a mum or a favourite coworker.")],
"Flowers and dinner plans are for tomorrow. Today is for the friends who answer at midnight. Pick a message, add her name or an old joke, and send it.",[
("Short Galentine's Day messages",[
"Happy Galentine's Day to my favourite human.",
"Every girl deserves a friend like you. Happy Galentine's Day!",
"You're my forever plus one.",
"Happy Galentine's Day! Life is better with you in it.",
"Love you, mean it. Happy Galentine's Day.",
"To the friend who feels like family: happy Galentine's Day.",
"Roses are lovely, but friends like you last longer.",
"So lucky you're mine. Happy Galentine's Day, bestie.",
"You, me and a very long brunch. Happy Galentine's Day!",
"Sending you a hug, a heart and half my dessert."]),
("Galentine's Day messages for your best friend",[
"Happy Galentine's Day to the person who knows the whole story and still picks up the phone.",
"You've been there for the bad haircuts, the worse boyfriends and all the good bits too. I love you.",
"Thank you for telling me the truth kindly and for bringing snacks when you do it.",
"I've never had to explain myself to you. That's the best gift anyone has ever given me.",
"If I got to choose my best friend all over again, I'd walk straight over to you.",
"You believed in me on the days I couldn't. Happy Galentine's Day to my brave, brilliant best friend.",
"We've grown up, moved house and changed jobs, and somehow we still laugh at the same silly thing."]),
("Funny Galentine's Day messages",[
"Happy Galentine's Day! You know too much, so we have to stay friends forever.",
"I'd share my password with you. Actually, I already have.",
"Thank you for liking all my photos within four minutes. That's true love.",
"Nobody else I'd rather cancel plans with.",
"Happy Galentine's Day to my unpaid therapist. Your next session is at 2 a.m.",
"You're the reason my phone bill, my coffee bill and my heart are so full.",
"Our friendship is 10 percent advice and 90 percent voice notes that should have been podcasts.",
"Men may come and go, but you still have my good jumper."]),
("Galentine's Day messages for a long-distance friend",[
"Happy Galentine's Day from far too far away. I'm raising a cup of tea to you.",
"The miles are rude, but our friendship is stubborn. Miss you today.",
"I saved you a seat at brunch. Until you can use it, here's all my love.",
"New city, new people, same best friend. Happy Galentine's Day.",
"Let's put a date in the diary before the day is over. I need a proper hug."]),
("Galentine's messages for a sister, mum or daughter",[
"To my sister: I got a best friend the day we became family. Happy Galentine's Day.",
"Mum, you were my first friend and you're still one of my best. Happy Galentine's Day.",
"To my daughter: I hope you always have friends who are as kind and funny as you are.",
"Happy Galentine's Day to my sister-in-law, the best thing my brother ever brought home."]),
("Galentine's Day messages for coworkers",[
"Happy Galentine's Day to my favourite person in every meeting.",
"Thank you for the pep talks, the spare charger and the look across the table. Happy Galentine's Day!",
"Work is a lot more fun with you at the next desk. Have a lovely day."]),
("Messages for a friend having a hard time",[
"No need to reply. I just want you to know I love you and I'm thinking about you today.",
"If tomorrow feels heavy, come to mine. There's a blanket, a film and no questions.",
"You've held so many of us together. Let us look after you this time.",
"You are loved, today and on all the plain days after it. I'm one message away."]),
("Galentine's Day group chat messages",[
"Happy Galentine's Day to the group chat that has kept me sane since forever.",
"To my girls: thank you for the laughter, the links and the 63 unread messages.",
"One chat, zero secrets, endless love. Happy Galentine's Day, everyone!",
"We should be studied by scientists. Happy Galentine's Day to the best women I know."]),
("Galentine's party invitation messages",[
"You're invited: Galentine's brunch at mine on Saturday, February 13. Bring your appetite and your best gossip.",
"Pink drinks, good music, no boyfriends. Galentine's night is at my place. Are you in?",
"Galentine's plans: pyjamas, face masks and that film we always quote. Come at seven!"])],
"""## How to write a Galentine's Day message

1. **Use the name you really call her.** A nickname does half the work.
2. **Mention one moment:** the trip, the phone call, the day she turned up with soup.
3. **Say thank you** for something she probably thinks you didn't notice.
4. **Suggest a plan.** A date for coffee is better than "we must catch up soon".

Be gentle with friends who find this week difficult. A quiet "thinking of you" is better than a joke about being single.

More messages to send: [Valentine's Day messages](/valentines-day-messages/), [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/) and [birthday wishes for sister](/birthday-wishes-for-sister/).""")

SRC=[("Gulf News: Ramadan Kareem or Ramadan Mubarak, which greeting is right? (19 Feb 2026)","https://gulfnews.com/lifestyle/ramadan-kareem-or-ramadan-mubarak-which-greeting-is-right-1.500448399"),GULF,KT]
page("ramadan-mubarak-wishes","Ramadan Mubarak wishes: a glowing brass lantern, a bowl of dates and a blank card on a wooden table at dusk",
"Ramadan Mubarak Wishes 2027: {n} Messages to Copy","Ramadan Mubarak wishes",
"{n} Ramadan Mubarak wishes for 2027: short greetings, messages for family, friends and coworkers, duas, iftar invites and what to write if you're not Muslim.",
"Holiday wishes",
"Ramadan Mubarak means blessed Ramadan, and you can send it at any time in the month. For example: Ramadan Mubarak to you and your family. May this month bring you peace, patience and many blessings. Ramadan 2027 is expected to begin on Monday, February 8 in the UAE, subject to the sighting of the moon.",
[("What is the difference between Ramadan Mubarak and Ramadan Kareem?","Mubarak means blessed and Kareem means generous. Gulf News describes Ramadan Mubarak as the more formal and religious of the two. Both are widely used and friendly."),
("When does Ramadan 2027 start?","Monday, February 8, 2027 is the expected date in the UAE, based on astronomical calculations. The moon sighting decides it, so other countries may begin on a different day."),
("Can a non-Muslim say Ramadan Mubarak?","Yes. It is a kind thing to say to a friend, neighbour or coworker, and you don't need any other words. Ramadan Kareem is fine too."),
("How long can I send Ramadan wishes for?","All month. Most people send them in the first few days, but a message in the middle of the month is just as welcome. Once the month ends, the greeting changes to Eid Mubarak.")],
"These Ramadan wishes are ready to copy for a text, a card or a status. There are simple lines for anyone, prayers for family and friends who are fasting, and respectful messages for work.",[
("Short Ramadan Mubarak wishes",[
"Ramadan Mubarak to you and your family.",
"Ramadan Kareem! Wishing you a peaceful month.",
"Wishing you a blessed and gentle Ramadan.",
"May this Ramadan fill your home with light.",
"Ramadan Mubarak! May your fasts be easy and your prayers accepted.",
"Peace, patience and blessings to you this Ramadan.",
"May every day of this month bring you closer to Allah.",
"Ramadan Mubarak. Please remember me in your duas.",
"Wishing you calm days and beautiful nights this Ramadan.",
"A blessed month to you and everyone you love."]),
("Ramadan wishes for family",[
"Ramadan Mubarak to my dear family. May Allah keep us together around this table for many years.",
"Mum and Dad, thank you for teaching me what this month means. May Allah reward you and give you good health.",
"To my brother and sister: may our fasts be accepted, and may somebody else wake up first for suhoor.",
"Ramadan Mubarak, my love. I'm grateful to share every fast and every iftar with you.",
"To my children: may this month teach you kindness, patience and how good a date tastes at sunset.",
"Grandma, our home smells of your cooking every Ramadan. May Allah bless you and keep you well.",
"May Allah have mercy on those who are missing from our table, and bring peace to all of us who miss them."]),
("Ramadan messages for friends",[
"Ramadan Mubarak, my friend. May you find this month the rest your heart has been looking for.",
"May your suhoor be filling, your day be light and your iftar be worth the wait.",
"I'm making dua for you this month. Tell me if there's anything special you'd like me to ask for.",
"Ramadan Kareem! Let's plan an iftar together before the month runs away from us.",
"May Allah accept your good deeds, forgive your mistakes and open doors you didn't expect.",
"Thank you for being a friend who reminds me of what matters. Ramadan Mubarak."]),
("Ramadan duas and religious wishes",[
"May Allah accept our fasting, our prayers and the small good deeds nobody sees. Ameen.",
"O Allah, let this month soften our hearts and leave us better than it found us.",
"May the Quran be the light of your nights and the comfort of your days this Ramadan.",
"May Allah forgive us, guide us and give strength to everyone who is struggling this month.",
"May the last ten nights bring you peace, forgiveness and answered prayers.",
"O Allah, grant health to the sick, comfort to the grieving and food to the hungry this Ramadan. Ameen."]),
("Ramadan wishes for coworkers and clients",[
"Ramadan Mubarak. Wishing you and your family a peaceful and blessed month.",
"Ramadan Kareem to all our colleagues and partners. We wish you a month of peace and generosity.",
"Wishing you a blessed Ramadan. If moving a meeting would help during the month, please just tell me.",
"To our valued clients: Ramadan Mubarak from all of us. Thank you for your trust.",
"Ramadan Mubarak to the team. Thank you for the care you bring to your work, and may the month be kind to you."]),
("Ramadan messages if you are not Muslim",[
"Ramadan Mubarak! I hope the month is a peaceful one for you and your family.",
"Thinking of you as Ramadan begins. I hope the fasting goes well and the evenings are full of good food and company.",
"Happy Ramadan, neighbour! We're wishing you a lovely month from next door.",
"Ramadan Kareem! I'd love to hear about your family's traditions whenever you feel like sharing."]),
("Iftar invitation messages",[
"Ramadan Mubarak! Please join us for iftar on Friday. Bring the family, and come hungry.",
"We'd love to break the fast with you this week. Which evening suits you?",
"Iftar at ours this Saturday. Dates, soup and good company are ready. Just bring yourselves."]),
("Ramadan captions for status and stories",[
"The moon is here, and so is the month we missed.",
"Less noise, more prayer. Ramadan Mubarak.",
"Thirty days to begin again.",
"Fasting hands, full hearts. Ramadan Kareem."])],
"""## When is Ramadan 2027?

| Event | Expected date in the UAE |
| --- | --- |
| First day of Ramadan | Monday, February 8, 2027 |
| Eid al-Fitr | Tuesday, March 9 or Wednesday, March 10, 2027 |

These are estimates from UAE astronomers. A month lasts 29 or 30 days, and the moon-sighting committee announces the official dates. Your local mosque will confirm the date where you live.

## What should I write in a Ramadan message?

1. **Start with the greeting:** Ramadan Mubarak or Ramadan Kareem.
2. **Wish for something that suits the month,** such as peace, patience, good health or accepted prayers.
3. **Include the family.** Ramadan evenings are often shared.
4. **Keep it respectful.** Avoid jokes about food or weight, and don't ask people whether or why they are not fasting.

When the month ends, send one of our [Eid Mubarak wishes](/eid-mubarak-wishes/). For other messages, see [good morning messages](/good-morning-messages/) and [happy holidays messages for clients](/happy-holidays-messages-for-clients/).""")

SRC=[("EBSCO Research Starters: Eid Mubarak (2023)","https://ebsco.com/research-starters/communication-and-mass-media/eid-mubarak"),
("The National: Eid Mubarak and other ways to wish someone a happy Eid (18 May 2026)","https://www.thenationalnews.com/arts-culture/2026/05/18/eid-al-adha-greetings-wishes/"),GULF,KT]
page("eid-mubarak-wishes","Eid Mubarak wishes: a plate of sugar-dusted cookies with dates, gold teapots and an ivory envelope on a festive table",
"Eid Mubarak Wishes 2027: {n} Messages for Family and Friends","Eid Mubarak wishes",
"{n} Eid Mubarak wishes for 2027: short greetings, messages for family, friends, coworkers and children, Eid al-Adha lines, duas and how to reply.",
"Holiday wishes",
"Eid Mubarak means blessed Eid, and it suits both Eid al-Fitr and Eid al-Adha. For example: Eid Mubarak to you and your family! May your day be full of joy, good food and the people you love. Eid al-Fitr 2027 is expected on Tuesday, March 9 or Wednesday, March 10 in the UAE, depending on the moon.",
[("How do you reply to Eid Mubarak?","Saying Eid Mubarak back is always right. You can also answer with Taqabbal Allahu minna wa minkum, which means may Allah accept from you and us."),
("When is Eid al-Fitr 2027?","Tuesday, March 9 or Wednesday, March 10, 2027 in the UAE, according to astronomers. The sighting of the moon decides, so the date can differ by a day in other countries."),
("Can I say Eid Mubarak if I'm not Muslim?","Yes. It is a warm and normal thing to say to a Muslim friend, neighbour or colleague. Happy Eid is fine too."),
("Is Eid Mubarak used for both Eids?","Yes. Muslims use it at Eid al-Fitr, when Ramadan ends, and at Eid al-Adha later in the year.")],
"Eid messages start arriving before breakfast, so it helps to have yours ready. Copy one of these Eid Mubarak wishes, add a name, and send it to family, friends or the whole office.",[
("Short Eid Mubarak wishes",[
"Eid Mubarak to you and your loved ones!",
"Happy Eid! May your day be sweet and your heart be light.",
"Wishing you a joyful and blessed Eid.",
"Eid Mubarak! Eat well, rest well and be happy.",
"May this Eid bring peace to your home.",
"Blessed Eid to you, from our family to yours.",
"Eid Mubarak! May your smiles be many today.",
"Sending you love and duas this Eid.",
"May Allah fill your Eid with joy.",
"Eid Mubarak, today and every year you're with us."]),
("Eid wishes for family",[
"Eid Mubarak, Mum and Dad. Every Eid I remember is beautiful because of you.",
"To my wonderful family: may Allah keep our home full of laughter, guests and second helpings.",
"Eid Mubarak to my husband. Thank you for making every celebration feel like home.",
"Eid Mubarak to my beautiful wife. You are the best blessing Allah has given me.",
"Happy Eid to my sister. The henna, the outfits and the giggling wouldn't be the same without you.",
"Eid Mubarak, brother. May Allah give you success, good health and a better parking space than last year.",
"Grandad, we're coming for your stories and your hugs. Eid Mubarak, with all our love."]),
("Eid messages for friends",[
"Eid Mubarak, my friend! May Allah bless you with everything you quietly prayed for.",
"You've been a blessing in my life this year. I wish you an Eid as generous as you are.",
"Happy Eid! Save me some sweets, and I'll bring the tea.",
"May your worries be small, your plate be full and your Eid be unforgettable.",
"From childhood Eids to grown-up ones, I'm so glad we still celebrate together.",
"Eid Mubarak! I can't wait to see you, your new outfit and your mum's biryani."]),
("Eid al-Fitr wishes after Ramadan",[
"Ramadan has gone, but may its peace stay with you. Eid Mubarak.",
"May Allah accept your fasts, your prayers and every hungry hour. Happy Eid al-Fitr!",
"You made it through the month with patience and grace. Now enjoy your morning coffee. Eid Mubarak!",
"May the good habits of Ramadan stay with us long after the last biscuit is gone.",
"Eid al-Fitr Mubarak! May the end of this fast be the start of many blessings."]),
("Eid al-Adha wishes",[
"Eid al-Adha Mubarak. May Allah accept your sacrifice and reward your generosity.",
"May the faith of Ibrahim, peace be upon him, inspire us today. Eid Mubarak.",
"Wishing you a blessed Eid al-Adha, with enough to share and loved ones to share it with.",
"To everyone who went on Hajj this year: may Allah accept it and bring you safely home."]),
("Religious Eid wishes and duas",[
"Taqabbal Allahu minna wa minkum. May Allah accept from you and from us.",
"May Allah shower your family with mercy, good health and provision. Eid Mubarak.",
"O Allah, bring joy to every home today, and comfort to every home that is hurting. Ameen.",
"May Allah bring us together for many more Eids, with strong faith and grateful hearts."]),
("Eid wishes for coworkers and clients",[
"Eid Mubarak! Wishing you and your family a happy and restful holiday.",
"Eid Mubarak to our clients and partners. Thank you for working with us, and enjoy the celebrations.",
"Happy Eid to the whole team. Please switch off your laptops and enjoy the time with your families.",
"Wishing you a wonderful Eid. Everything here can wait until you're back."]),
("Eid wishes for children",[
"Eid Mubarak, superstar! I hope your pockets are full of Eidi and your tummy is full of cake.",
"Happy Eid, little one! You make our celebrations brighter than all the lanterns.",
"Eid Mubarak to the best-dressed person in the family. Yes, it's you!"]),
("Eid messages for someone far away or grieving",[
"There's an empty chair at our table with your name on it. Eid Mubarak from across the miles.",
"We'll save you a plate and call you at lunchtime. Missing you this Eid.",
"I know this Eid feels different without them. I'm thinking of you and making dua for your family.",
"You don't have to be cheerful today. I'm here, and I'm sending you love this Eid."])],
"""## What do common Eid greetings mean?

| Greeting | Meaning | When to use it |
| --- | --- | --- |
| Eid Mubarak | Blessed Eid | With anyone, at either Eid |
| Taqabbal Allahu minna wa minkum | May Allah accept from you and us | As a greeting or a reply between Muslims |
| Kul 'am wa antum bi-khair | May you be well every year | Common in Arabic, for Eid and other yearly occasions |

English spellings of Arabic phrases vary, so don't worry if a friend writes them differently.

## When should I send Eid wishes?

Send them on the evening the date is announced or on the morning of Eid. Eid al-Fitr 2027 is expected on Tuesday, March 9 or Wednesday, March 10 in the UAE. If you're not sure which day your friend celebrates, ask, or wait until they mention it.

Before then, share our [Ramadan Mubarak wishes](/ramadan-mubarak-wishes/). You may also like [birthday wishes for mom](/birthday-wishes-for-mom/) and [good morning messages](/good-morning-messages/).""")
