import html, glob, re
OUT = "/home/claude/niche-sites/sites/sendwishes/content/"
TODAY = "2026-12-08"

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


# ---------- Christmas wishes for husband ----------
page("christmas-wishes-for-husband", '''
---
image: "/images/christmas-wishes-for-husband.webp"
imageAlt: "Christmas wishes for husband: two mugs of hot cocoa, a blank card with a red envelope, wrapped gifts and a knit blanket by a Christmas tree"
imageW: 1200
imageH: 675
title: "Christmas Wishes for Husband: 48 Romantic, Funny and Sweet"
listTitle: "Christmas wishes for husband"
description: "48 Christmas wishes for your husband: short texts, romantic card messages, funny lines, wishes for when he is away and Christmas blessings, ready to copy."
category: "Holiday wishes"
answer: "A good Christmas wish for your husband is personal and loving. For example: Merry Christmas to my husband, my best friend and my favourite gift every single year. Thank you for the love, the laughter and the way you make our house a home. Add one memory from this year to make it his."
faq:
  - q: "What do I write in a Christmas card to my husband?"
    a: "Thank him for one specific thing he did this year, tell him what you love about your life together, and end with something you are looking forward to next year. Sign it the way you always do."
  - q: "What is a short Christmas message for my husband?"
    a: "Merry Christmas to the man who still gives me butterflies. A short line like this fits a gift tag, a text or a sticky note on the coffee machine."
  - q: "How do I wish my husband merry Christmas when he is away?"
    a: "Send a message he can read first thing on Christmas morning, mention a tradition you will keep for him, and set a time to call. The section for husbands away from home has lines you can use."
  - q: "Should a Christmas message to my husband be romantic or funny?"
    a: "Either works, and many couples mix both: a funny line on the gift tag and a heartfelt note inside the card."
date: DATE
---
''', "Your husband probably hears merry Christmas from everyone. Make yours the one he keeps. Pick a line below and add a memory only the two of you share.", [
("Short Christmas wishes for husband", [
"Merry Christmas to the man who still gives me butterflies.",
"You are my favourite gift, every year. Merry Christmas, love.",
"Merry Christmas, husband. Lucky me.",
"Home is wherever you are, especially at Christmas.",
"Merry Christmas to my partner in everything.",
"Cosy nights, twinkly lights and you. Perfect Christmas.",
"All I want for Christmas is already sitting next to me.",
"Merry Christmas to my best friend and my forever.",
"Thank you for another year of us. Merry Christmas.",
"Merry Christmas, my love. Mistletoe is in the kitchen.",
]),
("Romantic Christmas messages for husband", [
"Merry Christmas to my husband, my best friend and my favourite gift every single year. Thank you for the love, the laughter and the way you make our house a home.",
"Every Christmas with you feels like the first one, full of wonder and warmth. I love you more than all the lights on the tree.",
"Of all the gifts under the tree, the one I treasure most is the life we have built together. Merry Christmas, my love.",
"You turn ordinary December evenings into my favourite memories. Thank you for being mine. Merry Christmas.",
"When I count my blessings this Christmas, you are at the top of the list, every year, without fail.",
"I fell for you once and I keep falling a little more each Christmas. Here is to many more together.",
"Thank you for holding my hand through every season this year. Christmas is brighter because you are in it.",
"No present could match the feeling of waking up next to you on Christmas morning. I love you.",
"You are my calm in the holiday chaos and my favourite person to share it all with. Merry Christmas, husband.",
"Wishing my wonderful husband a Christmas as warm and generous as his heart.",
]),
("Funny Christmas wishes for husband", [
"Merry Christmas to the man who untangles the lights so I don't have to. That's true love.",
"I checked Santa's list. You're on the nice one, mostly because I vouched for you.",
"Merry Christmas! Your gift this year is me, again. You're welcome.",
"Thanks for pretending to love every gift I've ever bought you. Merry Christmas.",
"To my husband: the only person I'd share my last Christmas cookie with. Probably.",
"Merry Christmas to the man who says he doesn't want anything and then gets excited about socks.",
"You carve the turkey, I'll eat the chocolates. A perfect Christmas partnership.",
"Merry Christmas, honey. Please don't try to assemble the toys without the instructions this year.",
"I love you more than Christmas dinner, and that is saying a lot.",
"Merry Christmas to my favourite person to nap with on the sofa after lunch.",
]),
("Christmas messages for husband far away", [
"Merry Christmas, my love. The tree is up and your stocking is waiting. Counting the days until you're home.",
"Miles apart this Christmas, but you're in every carol and every candle I light. I love you.",
"I'll save you a slice of everything and a long hug at the door. Merry Christmas from home.",
"It doesn't feel like Christmas without you here, but knowing you're coming back keeps me smiling.",
"Wherever you are tonight, look up and know I'm thinking of you. Merry Christmas, husband.",
"We'll have our own Christmas when you're back, with all the trimmings. Merry Christmas until then.",
]),
("Religious Christmas wishes for husband", [
"May the peace of Christ fill your heart this Christmas. I thank God for you every day.",
"Thank you, Lord, for the gift of Jesus and the gift of my husband. Merry Christmas, love.",
"May God bless our marriage and our home this Christmas and through the year ahead.",
"Celebrating the birth of our Saviour with you is one of my greatest joys. Merry Christmas.",
"May the love that came down at Christmas keep growing in our home. God bless you, my husband.",
"Praying that this Christmas brings you rest, hope and the joy only Jesus gives.",
]),
("Christmas wishes for new husband", [
"Our first Christmas as husband and wife. I'd marry you all over again tomorrow.",
"First Christmas married and already my favourite one. Here's to a lifetime of them.",
"Merry Christmas to my new husband. New name, same favourite person.",
"Starting our own traditions with you is the best gift I could ask for. Merry first Christmas, husband.",
"One Christmas down, forever to go. I love you.",
"This year I got the best gift early: I got you, for life.",
]),
], """## How to write a Christmas message for your husband

1. **Start with what's true**: one thing he did this year that you noticed.
2. **Keep it in your voice**: if you joke together, a funny line is just as loving.
3. **Look ahead**: end with a plan or hope for next year, even a small one.

Need more? See [birthday wishes for husband](/birthday-wishes-for-husband/), [Christmas wishes for family](/christmas-wishes-for-family/) and [New Year wishes for family](/new-year-wishes-for-family/).""")

# ---------- Christmas wishes for wife ----------
page("christmas-wishes-for-wife", '''
---
image: "/images/christmas-wishes-for-wife.webp"
imageAlt: "Christmas wishes for wife: a blank Christmas card and red envelope beside a gift box with gold ribbon, red roses, candles and pine branches"
imageW: 1200
imageH: 675
title: "Christmas Wishes for Wife: 48 Romantic, Sweet and Funny"
listTitle: "Christmas wishes for wife"
description: "48 Christmas wishes for your wife: short texts, romantic card messages, funny lines, wishes for when you are apart and Christmas blessings, ready to copy."
category: "Holiday wishes"
answer: "A good Christmas wish for your wife thanks her and tells her what she means to you. For example: Merry Christmas to my wife, the heart of our home and the best part of every day. Thank you for the love you put into everything. Add one memory from this year to make the message hers."
faq:
  - q: "What do I write in a Christmas card to my wife?"
    a: "Name one thing she did this year that you are grateful for, say what you love about her right now, and end with something you want to do together next year."
  - q: "What is a short romantic Christmas message for my wife?"
    a: "You're the best gift I'll ever get. Merry Christmas, beautiful. It fits a gift tag, a text or a note on her pillow."
  - q: "What do you say to your wife on your first Christmas married?"
    a: "Mark the moment: tell her it is your first Christmas as husband and wife and that you can't wait to build traditions together. The new wife section has ready-made lines."
  - q: "Can I send a funny Christmas message to my wife?"
    a: "Yes, if humour is part of how you talk to each other. Pair a funny line with one sincere sentence so she knows you mean it."
date: DATE
---
''', "Your wife probably makes a lot of Christmas happen. Your card is the place to notice it. Pick a line below and add one detail from your year together.", [
("Short Christmas wishes for wife", [
"You're the best gift I'll ever get. Merry Christmas, beautiful.",
"Merry Christmas to the love of my life.",
"Christmas is brighter with you in it. I love you.",
"Merry Christmas, wife. I'd pick you every year.",
"To my favourite person under the mistletoe: Merry Christmas.",
"You make every Christmas feel like magic.",
"Merry Christmas to my home, my heart and my best friend.",
"Lucky to spend another Christmas with you.",
"Merry Christmas, my love. Thank you for everything.",
"You are my favourite Christmas tradition.",
]),
("Romantic Christmas messages for wife", [
"Merry Christmas to my wife, the heart of our home and the best part of every day. Thank you for the love you put into everything.",
"You make our house glow brighter than any string of lights. I'm so grateful to share another Christmas with you.",
"Every year I think I can't love you more, and every Christmas you prove me wrong.",
"Thank you for the cosy evenings, the patience and the laughter this year. You are my greatest blessing.",
"Of all the Christmas mornings I can remember, the ones with you are the ones I'd keep.",
"You turn every season into something worth celebrating. Merry Christmas to my beautiful wife.",
"If I could wrap up a feeling and give it to you, it would be how safe and happy you make me.",
"This Christmas I'm thankful for one thing above all: that I get to come home to you.",
"You still take my breath away, even in your Christmas pyjamas. Especially in your Christmas pyjamas.",
"Wishing my amazing wife a Christmas full of rest, joy and everything she gives to everyone else.",
]),
("Funny Christmas wishes for wife", [
"Merry Christmas to the woman who knows exactly which gifts I forgot to buy. Thanks for covering for me.",
"I love you more than you love Christmas music in November, and that's a lot.",
"Merry Christmas! I promise to help with the dishes. Starting next year.",
"You're the reason our tree looks good and I'm the reason it leans. Teamwork.",
"Merry Christmas to my wife, my boss and the keeper of the wrapping paper.",
"Santa called. He said you're too good for me, but he'll allow it.",
"Thanks for marrying me even though I still can't wrap a present properly.",
"Merry Christmas to the one who hides the good chocolates. I know where they are.",
"I asked Santa for the perfect wife. Turns out he delivered years ago.",
"Merry Christmas, love. Let's eat cookies for breakfast and call it tradition.",
]),
("Christmas messages for wife far away", [
"Merry Christmas, my love. Not being with you today is hard, but our next Christmas together will be worth the wait.",
"I'm hanging your ornament on the tree and saving the best seat on the sofa for you.",
"Distance can't dim what I feel for you. Merry Christmas, wherever you are tonight.",
"Close your eyes at midnight and imagine my arms around you. I'll be imagining the same.",
"We'll open our gifts together on video, and I'll still make you laugh. Merry Christmas.",
"Counting down to the day I can hug you again. Until then, Merry Christmas from home.",
]),
("Religious Christmas wishes for wife", [
"I thank God for you every day, and even more at Christmas. Merry Christmas, my love.",
"May the joy of Jesus' birth fill your heart and our home this Christmas.",
"God gave the world His Son and gave me you. Two gifts I'll never stop being thankful for.",
"Praying for peace, health and blessings over you this Christmas and in the year ahead.",
"May Christ's light guide our marriage and our family through every season.",
"Celebrating the miracle of Christmas with you beside me is a blessing I treasure.",
]),
("Christmas wishes for new wife", [
"Our first Christmas as husband and wife, and already my favourite.",
"First Christmas married. I'm still not over the fact that you said yes.",
"Merry Christmas to my new wife. Let's make every tradition our own.",
"This is the first of a lifetime of Christmases with you, and I can't wait for the rest.",
"New ring, new name on the card, same love that keeps growing. Merry Christmas.",
"I used to love Christmas. Now I love it with you, and that's better.",
]),
], """## How to write a Christmas message for your wife

1. **Notice something**: thank her for one specific thing she did this year.
2. **Be sincere first, funny second**: a joke lands best after one honest sentence.
3. **End with "us"**: a plan, a hope or a tradition for next year.

Looking for more? See [anniversary wishes for wife](/anniversary-wishes-for-wife/), [Christmas wishes for family](/christmas-wishes-for-family/) and [New Year wishes](/new-year-wishes/).""")

# ---------- New Year wishes for coworkers ----------
page("new-year-wishes-for-coworkers", '''
---
image: "/images/new-year-wishes-for-coworkers.webp"
imageAlt: "New Year wishes for coworkers: an office desk with a laptop, coffee mug, blank cards, gold confetti and a small tree"
imageW: 1200
imageH: 675
title: "New Year Wishes for Coworkers: 42 Professional and Fun"
listTitle: "New Year wishes for coworkers"
description: "42 New Year wishes for coworkers: short messages for Slack or email, professional notes, funny lines and wishes for your team or a colleague leaving."
category: "Holiday wishes"
answer: "A good New Year wish for a coworker is short, warm and professional. For example: Happy New Year! Thanks for being such a great teammate this year. Wishing you health, success and a few quieter Mondays in the year ahead. Mention one project you worked on together to make it personal."
faq:
  - q: "What do you write to coworkers for New Year?"
    a: "Thank them for something specific from the past year, wish them well, and keep it to two or three sentences. Leave out anything too personal."
  - q: "Is it OK to send a funny New Year message to a coworker?"
    a: "Yes, if you already joke together and the humour is about work in general, not about a person. Avoid jokes about politics, religion, drinking or appearance."
  - q: "How do I wish my whole team a happy New Year?"
    a: "Post one message in the team channel or send one email that thanks everyone for the year and names a shared win. The team section has examples."
  - q: "When should I send New Year wishes at work?"
    a: "Send them on your last working day before the break or on the first working day of January. Messages on January 1 itself are fine by text if you are close."
date: DATE
---
''', "A short New Year note to a coworker builds goodwill for the whole year ahead. Pick a message for Slack, Teams, email or a card, and add one thing you worked on together.", [
("Short New Year wishes for coworkers", [
"Happy New Year! Great working with you this year.",
"Wishing you a happy, healthy and successful new year.",
"Happy New Year! Here's to another year of good teamwork.",
"Cheers to new goals and fewer meetings. Happy New Year!",
"Thanks for a great year. Happy New Year to you and yours.",
"Happy New Year! Looking forward to what we build next.",
"New year, fresh inbox, same great teammate. Happy New Year!",
"Wishing you a restful break and a strong start to the year.",
"Happy New Year! Thanks for always having my back.",
"May your new year be full of wins, big and small.",
]),
("Professional New Year messages for colleagues", [
"Happy New Year! Thanks for being such a great teammate this year. Wishing you health, success and a few quieter Mondays in the year ahead.",
"Thank you for your hard work and support over the past year. Wishing you every success in the new one.",
"It's been a pleasure working alongside you. Here's to a productive and rewarding new year.",
"Your ideas made a real difference to our work this year. I'm looking forward to the next chapter together.",
"Wishing you and your family a peaceful holiday and a happy, prosperous new year.",
"Thank you for your patience, your expertise and your good humour. Happy New Year.",
"As we close the year, I wanted to say thank you. You made the hard projects easier. All the best for the year ahead.",
"May the new year bring you new opportunities, steady progress and time to enjoy your successes.",
"I've learned a lot from you this year. Wishing you a happy and successful new year.",
"Best wishes for the new year. I'm glad to be on the same team.",
]),
("Funny New Year wishes for coworkers", [
"Happy New Year! May your inbox be small and your coffee strong.",
"New year, same desk, same excellent coworker. Lucky me.",
"Here's to a year of meetings that could actually have been emails. Happy New Year!",
"May your Wi-Fi be fast and your deadlines be reasonable in the new year.",
"Happy New Year! Let's pretend we'll keep our desks this tidy all year.",
"Wishing you a year with zero reply-all disasters.",
"Happy New Year to my favourite person to complain about the printer with.",
"May your new year have more snacks in the break room and fewer passwords to reset.",
"Cheers to another year of pretending we understand the new software.",
"Happy New Year! I promise to mute myself on calls this year. Mostly.",
]),
("New Year messages for your team", [
"Happy New Year, team! Thank you for everything you gave this year. I'm proud of what we achieved together.",
"To the best team I could ask for: rest well over the break and come back ready for a great year.",
"Thank you all for the effort, the ideas and the support for each other. Happy New Year!",
"We hit some big milestones this year because of each of you. Here's to an even better one ahead.",
"Wishing every one of you a happy, healthy new year. It's a privilege to work with this team.",
"Happy New Year, everyone. Enjoy the break, and see you in January for another strong year.",
]),
("New Year wishes for a colleague leaving or remote", [
"Happy New Year! We'll miss you on the team, but I'm excited to see what you do next.",
"Wishing you a great start to the year and lots of success in your new role.",
"Happy New Year from across the miles. It's great working with you, even on video.",
"Different time zones, same team. Happy New Year, and thanks for everything this year.",
"Here's to a fresh start in a new job and a brilliant year ahead. Stay in touch.",
"Happy New Year! Thanks for making remote work feel like real teamwork.",
]),
], """## How to write a New Year message for a coworker

1. **Keep it short**: two or three sentences is right for work.
2. **Name one thing**: a project, a save, a laugh in a long meeting.
3. **Stay professional**: no comments on looks, drinking, religion or politics.

More work messages: [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/), [happy holidays messages for clients](/happy-holidays-messages-for-clients/) and [birthday wishes for boss](/birthday-wishes-for-boss/).""")
