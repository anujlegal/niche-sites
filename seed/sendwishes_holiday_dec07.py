import html, glob, re
OUT = "/home/claude/niche-sites/sites/sendwishes/content/"
TODAY = "2026-12-07"

def block(msgs):
    return "\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in msgs)

# existing messages, to avoid repeats
existing = set()
for f in glob.glob(OUT + "*.md"):
    for m in re.findall(r'<div class="copy"><p>(.*?)</p>', open(f).read()):
        existing.add(html.unescape(m).strip().lower())

def page(slug, fm, intro, sections, outro):
    body = [intro, ""]
    n = 0
    seen = set()
    for h, msgs in sections:
        for m in msgs:
            k = m.strip().lower()
            assert k not in existing, ("repeat of existing page", m)
            assert k not in seen, ("repeat in page", m)
            assert "—" not in m and "–" not in m, m
            seen.add(k)
        n += len(msgs)
        body += [f"## {h}", "", block(msgs), ""]
    body.append(outro)
    text = fm.strip().replace("DATE", TODAY) + "\n\n" + "\n".join(body).strip() + "\n"
    assert "—" not in text
    open(OUT + slug + ".md", "w").write(text)
    print(slug, n)

# ---------- Christmas wishes for friends ----------
page("christmas-wishes-for-friends", '''
---
image: "/images/christmas-wishes-for-friends.webp"
imageAlt: "Christmas wishes for friends: mugs of hot cocoa, gingerbread cookies, wrapped gifts and fairy lights on a table shared by friends"
imageW: 1200
imageH: 675
title: "Christmas Wishes for Friends: 46 Short, Funny and Heartfelt"
listTitle: "Christmas wishes for friends"
description: "46 Christmas wishes for friends: short texts, funny lines, heartfelt card messages, notes for faraway friends and religious blessings, ready to copy."
category: "Holiday wishes"
answer: "A good Christmas wish for a friend is warm, personal and short. For example: Merry Christmas to the friend who makes every year better. Thanks for the laughs, the late-night talks and always showing up. Wishing you a cosy, happy holiday and a great year ahead. Add one shared memory to make it yours."
faq:
  - q: "What do you write in a Christmas card to a friend?"
    a: "Wish them a merry Christmas, mention one moment from this year you shared, and end with something you look forward to doing together next year. Three or four sentences is plenty."
  - q: "What is a short Christmas message for a friend?"
    a: "Merry Christmas! So glad you're my friend. A line this short works for a text, a group chat or a gift tag."
  - q: "How do I wish a friend merry Christmas if they don't celebrate it?"
    a: "Use a general holiday greeting such as Happy holidays or Wishing you a restful end of the year. It keeps the warmth without assuming their traditions."
  - q: "When should I send Christmas messages to friends?"
    a: "Cards by post usually go out in the first two weeks of December. Texts and social messages are best on Christmas Eve or Christmas morning."
date: DATE
---
''', "Friends are the family you pick, so your Christmas message can be a little more relaxed than a card to relatives. Choose a line below and add one memory from this year.", [
("Short Christmas wishes for friends", [
"Merry Christmas! So glad you're my friend.",
"Merry Christmas to my favourite person to laugh with.",
"Wishing you cocoa, cosy socks and zero stress. Merry Christmas!",
"Merry Christmas, friend. Thanks for another great year.",
"Happy Christmas to a friend who feels like family.",
"Sending you a big hug and lots of festive cheer.",
"Merry Christmas! Save me a cookie.",
"Here's to good food, good friends and a merry Christmas.",
"Merry Christmas to the one who always shows up.",
"Wishing you a calm, bright and happy Christmas.",
]),
("Heartfelt Christmas messages for friends", [
"Merry Christmas to the friend who makes every year better. Thanks for the laughs, the late-night talks and always showing up. Wishing you a cosy, happy holiday and a great year ahead.",
"Of all the gifts this year, your friendship is the one I'd never swap. Merry Christmas.",
"You were there for the good days and the hard ones. I'm so grateful for you. Merry Christmas.",
"Christmas reminds me what matters most, and you're on that list. Have a wonderful holiday.",
"Thank you for making this year lighter just by being in it. Merry Christmas, my friend.",
"I hope your Christmas is as kind and generous as you are.",
"No matter how busy life gets, I'm glad we always find our way back to each other. Merry Christmas.",
"Wishing you rest, joy and people around you who love you as much as I do.",
"Every year with you as my friend is a gift. Merry Christmas and happy new year.",
"May your Christmas be full of warmth and your new year full of good surprises.",
]),
("Funny Christmas wishes for friends", [
"Merry Christmas! I got you the best gift of all: another year of my friendship. No returns.",
"Wishing you a Christmas with more cookies than calories count.",
"Merry Christmas to my partner in snacking.",
"Santa asked if you'd been good. I said no comment. Merry Christmas!",
"Let's be honest, we're both here for the leftovers. Merry Christmas.",
"Merry Christmas! May your Wi-Fi be strong and your relatives' questions be few.",
"I'd write something deep, but I'm full of mince pies. Merry Christmas!",
"Merry Christmas to the only friend who knows exactly how weird I am and stays anyway.",
"This year I'm giving you the gift of not singing carols at you. You're welcome.",
"Merry Christmas! Let's start our New Year's resolutions sometime in February.",
]),
("Christmas messages for friends far away", [
"Miles apart, but you're always close to my heart at Christmas. Merry Christmas!",
"Wish we could share a hot chocolate this year. Raising one to you from here.",
"Different time zones, same friendship. Merry Christmas, wherever you are.",
"Missing you this Christmas. Let's make next year the one we finally meet up.",
"Sending a virtual hug across the miles and lots of love for the holidays.",
"Distance changes the address, not the friendship. Merry Christmas.",
"I'll be thinking of you when the lights go on. Call me when you're free!",
"Merry Christmas from far away. You're still my first call for good news.",
]),
("Religious Christmas wishes for friends", [
"May the peace of Christ fill your home this Christmas. Merry Christmas, friend.",
"Celebrating the birth of Jesus and thanking God for a friend like you.",
"Praying your Christmas is full of hope, joy and God's blessings.",
"May the light of the Saviour shine on you and your family this season.",
"Wishing you a blessed Christmas and a new year walking close to God.",
"Thank God for faithful friends. Merry Christmas and many blessings.",
"May the joy the shepherds felt that first Christmas be yours today.",
"Merry Christmas! May His love be with you all through the coming year.",
]),
], """## How to write a Christmas message for a friend

1. **Start warm.** Merry Christmas plus their name already feels personal.
2. **Add one memory.** A trip, a long phone call, a joke that only the two of you get.
3. **Look ahead.** Mention a plan for the new year, even a small one like a coffee.
4. **Match the friendship.** Funny for the group chat, heartfelt for your closest friend.

Writing to the whole family too? See our [Christmas wishes for family](/christmas-wishes-for-family/), and for the office try [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/). When the season turns, send [New Year wishes for friends](/new-year-wishes-for-friends/).""")

# ---------- New Year wishes for family ----------
page("new-year-wishes-for-family", '''
---
image: "/images/new-year-wishes-for-family.webp"
imageAlt: "New Year wishes for family: a family raising glasses and sparklers at a festive New Year's Eve table at home"
imageW: 1200
imageH: 675
title: "New Year Wishes for Family: 46 Short, Funny and Heartfelt"
listTitle: "New Year wishes for family"
description: "46 New Year wishes for family: short texts, heartfelt messages for parents and relatives, funny lines for the family group chat and religious blessings."
category: "Holiday wishes"
answer: "A good New Year wish for family thanks them for the past year and wishes them well in the next. For example: Happy New Year to the people who make home feel like home. Thank you for every meal, every call and every bit of patience this year. Here's to health, laughter and more time together in the new year."
faq:
  - q: "What is a good New Year message for family?"
    a: "Thank them for something specific from the past year, wish them health and happiness, and mention something you want to do together in the new year."
  - q: "What do I write in a family group chat at midnight?"
    a: "Keep it short and warm, such as Happy New Year, family! Love you all, here's to a great year together. Add a photo from the year if you have a good one."
  - q: "How do I wish family a happy New Year if we're apart?"
    a: "Send your message before midnight in their time zone, say you miss them, and suggest a date for a call or visit in the new year."
  - q: "Should New Year wishes for family be religious?"
    a: "Only if that fits your family. A blessing works well for relatives who share your faith; otherwise wishes for health, peace and time together suit everyone."
date: DATE
---
''', "The new year is a good moment to tell your family what they mean to you. Pick a message below for the group chat, a card or a midnight call.", [
("Short New Year wishes for family", [
"Happy New Year, family! Love you all.",
"Here's to another year of being lucky to have you.",
"Happy New Year to my favourite people.",
"New year, same wonderful family. Cheers to us!",
"Wishing our family health, laughter and lots of time together.",
"Happy New Year! Thanks for being my home team.",
"Cheers to a year of family dinners and big hugs.",
"May our family's new year be happy, healthy and calm.",
"Happy New Year to the ones who know me best.",
"Love you all. Here's to a great year ahead.",
]),
("Heartfelt New Year messages for family", [
"Happy New Year to the people who make home feel like home. Thank you for every meal, every call and every bit of patience this year. Here's to health, laughter and more time together in the new year.",
"Whatever this year brings, I know I can face it with you behind me. Happy New Year.",
"Looking back on the year, the best moments all had you in them. Happy New Year, family.",
"Thank you for loving me on my good days and my grumpy ones. Wishing you all a wonderful year.",
"May the new year give back to you all the care you give to everyone else.",
"I don't say thank you enough, so here it is: thank you for everything. Happy New Year.",
"Wishing each of you good health, small wins and big reasons to smile this year.",
"Our family isn't perfect, but it's perfectly mine. Happy New Year with all my love.",
"Here's to fewer worries, more visits and plenty of laughter around the table.",
"Starting the new year grateful for every one of you.",
]),
("New Year wishes for parents", [
"Happy New Year, Mum and Dad. Everything good in my year started with you.",
"Wishing you both a year of good health, rest and plenty of fun.",
"Thank you for another year of advice, love and leftovers. Happy New Year!",
"May this year be as kind to you as you have always been to me.",
"Happy New Year to the best parents anyone could ask for.",
"I hope this is the year you finally relax and let us spoil you.",
]),
("Funny New Year wishes for family", [
"Happy New Year! Same family, same jokes, same arguments about the thermostat.",
"New year resolution: answer the family group chat in under three days.",
"Happy New Year to the only people legally required to put up with me.",
"Cheers to another year of pretending we'll start the diet after the leftovers are gone.",
"May this be the year someone in this family finally replies to the photo.",
"Happy New Year! I'm keeping my resolution to love you all. The other ones, not so much.",
"Another year, another round of who gets the last piece of cake. Happy New Year!",
"Happy New Year, family. Let's see who stays awake till midnight this time.",
"Wishing us all a new year with fewer lost remotes and more naps.",
"Happy New Year! Thanks for still inviting me after last year's karaoke.",
]),
("Religious New Year wishes for family", [
"May God bless our family with health, peace and love in the new year.",
"Thanking God for another year together and praying for many more.",
"May the Lord guide our steps and keep our family close this year.",
"Wishing you a blessed New Year full of faith, hope and joy.",
"May God's grace go before each of you in every day of the coming year.",
"Grateful to God for a family like ours. Happy and blessed New Year.",
"Praying the new year brings our family closer to each other and to God.",
"May His peace fill our home all year long. Happy New Year.",
"Wishing my family a new year rooted in faith and full of blessings.",
"May the new year bring answered prayers and joyful days to all of us.",
]),
], """## How to write a New Year message for your family

1. **Thank them for something real.** A visit, a hard week they helped with, a great holiday meal.
2. **Wish for things that matter.** Health, calm and time together beat a long list.
3. **Make a plan.** A trip, a Sunday call, a family dinner you will actually organise.
4. **Send it in time.** For relatives abroad, send before midnight in their time zone.

Still sending Christmas messages? Try [Christmas wishes for family](/christmas-wishes-for-family/). For friends, see [New Year wishes for friends](/new-year-wishes-for-friends/), or browse all our [New Year wishes](/new-year-wishes/).""")

# ---------- Christmas messages for teachers ----------
page("christmas-messages-for-teachers", '''
---
image: "/images/christmas-messages-for-teachers.webp"
imageAlt: "Christmas messages for teachers: a blank Christmas card, red apples and a pencil on a classroom desk in front of a chalkboard"
imageW: 1200
imageH: 675
title: "Christmas Messages for Teachers: 44 Card Ideas from Parents and Kids"
listTitle: "Christmas messages for teachers"
description: "44 Christmas messages for teachers: short card lines, thank you notes from parents, messages kids can write, funny wishes and religious blessings to copy."
category: "Holiday wishes"
answer: "A good Christmas message for a teacher says thank you for something specific. For example: Merry Christmas, Ms. Lee! Thank you for making Sam excited to come to school every day. Your patience and kindness have made such a difference this term. Wishing you a restful holiday and a happy new year."
faq:
  - q: "What do you write in a Christmas card for a teacher?"
    a: "Thank the teacher for one specific thing, such as a subject your child now loves or help through a tricky week, then wish them a restful holiday. Sign it with your child's name so they know who it is from."
  - q: "What can a child write in a teacher's Christmas card?"
    a: "Simple lines work best, such as Merry Christmas, thank you for helping me learn to read. Let younger children draw a picture and add their name."
  - q: "Is it okay to wish a teacher Happy Holidays instead of Merry Christmas?"
    a: "Yes. If you are not sure the teacher celebrates Christmas, Happy holidays and thank you for a great term is warm and fits everyone."
  - q: "Should I send a Christmas message to my child's teacher by email?"
    a: "A handwritten card means the most, but a short email or a note in the school app is fine, especially for secondary school teachers your child sees less often."
date: DATE
---
''', "Teachers keep cards for years, and a few sincere words often mean more than a gift. Pick a message below and add your child's name and one detail from this term.", [
("Short Christmas messages for teachers", [
"Merry Christmas and thank you for a wonderful term.",
"Thank you for all you do. Have a restful Christmas!",
"Wishing my favourite teacher a very merry Christmas.",
"Merry Christmas! Thanks for making learning fun.",
"Happy holidays and thank you for your patience and care.",
"Enjoy a well-earned break. Merry Christmas!",
"Thank you for helping me grow this year. Merry Christmas.",
"Merry Christmas to a teacher who really cares.",
"Wishing you a peaceful holiday and a happy new year.",
"Thanks for a brilliant term. Have a lovely Christmas!",
]),
("Christmas messages for teachers from parents", [
"Merry Christmas! Thank you for making our child excited to come to school every day. Your patience and kindness have made such a difference this term. Wishing you a restful holiday and a happy new year.",
"We've seen so much growth in our child this term, and much of it is down to you. Thank you and merry Christmas.",
"Thank you for the time, energy and heart you put into your class. We hope you get a proper rest this Christmas.",
"Our child talks about your lessons at dinner every night. That says it all. Merry Christmas and thank you.",
"Thank you for seeing the best in our child, even on the tricky days. Have a wonderful holiday.",
"We know how much work goes on behind the scenes. Thank you, and enjoy every minute of the break.",
"Thank you for building our child's confidence this year. Wishing you and your family a merry Christmas.",
"Your encouragement has made a real difference at home and at school. Happy holidays!",
"With thanks for a fantastic first term. Merry Christmas from all of us.",
"Thank you for your care, your humour and your endless patience. Merry Christmas.",
]),
("Christmas messages kids can write to their teacher", [
"Merry Christmas! Thank you for helping me learn to read.",
"You are the best teacher ever. Have a happy Christmas!",
"Thank you for being so kind to me. Merry Christmas.",
"I love being in your class. Merry Christmas!",
"Thank you for teaching me so many new things this year.",
"Merry Christmas! I hope Santa brings you something nice.",
"Thank you for making maths fun. Happy Christmas!",
"Have a great holiday. I will miss you over the break!",
]),
("Funny Christmas messages for teachers", [
"Merry Christmas! You survived a whole term with us. You deserve a medal and a nap.",
"Thank you for staying calm while we all lost our pencils. Again. Merry Christmas!",
"Wishing you a holiday with zero marking and plenty of chocolate.",
"Merry Christmas! Enjoy two weeks without anyone asking if it's home time yet.",
"You taught us so much, and we only forgot half of it. Merry Christmas!",
"Thank you for not giving homework over Christmas. Please?",
"Merry Christmas to the teacher with the patience of a saint and the energy of a reindeer.",
"Have a merry Christmas. You've earned extra mince pies this year.",
]),
("Religious Christmas messages for teachers", [
"May the peace and joy of Christ be with you this Christmas. Thank you for all you do.",
"Thanking God for a teacher who shows such kindness to every child. Merry Christmas.",
"Wishing you a blessed Christmas and a new year full of God's grace.",
"May the light of the Christmas star guide you and your family this season.",
"Praying for rest and joy for you this Christmas. Thank you for being a blessing to our child.",
"May God bless you for the love and care you give your class. Merry Christmas.",
"Celebrating the birth of Jesus and grateful for teachers like you.",
"May the hope of Christmas fill your heart and home. Happy holidays.",
]),
], """## How to write a Christmas card for a teacher

1. **Use their name.** Ms. Lee or Mr. Patel feels more personal than Dear teacher.
2. **Thank them for one thing.** A skill your child learned, a moment they helped, a project your child loved.
3. **Wish them rest.** Teachers end the autumn term tired, so a restful holiday is a welcome wish.
4. **Let your child add something.** A drawing, a signature or a line in their own words.

Thanking the office too? See [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/). For general greetings, browse our [Christmas wishes](/christmas-wishes/) or [Christmas wishes for friends](/christmas-wishes-for-friends/).""")
