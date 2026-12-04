import html, sys
OUT = "/home/claude/niche-sites/sites/sendwishes/content/"

def block(msgs):
    return "\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in msgs)

def page(slug, fm, intro, sections, outro):
    body = [intro, ""]
    n = 0
    for h, msgs in sections:
        n += len(msgs)
        body += [f"## {h}", "", block(msgs), ""]
    body.append(outro)
    open(OUT + slug + ".md", "w").write(fm.strip() + "\n\n" + "\n".join(body).strip() + "\n")
    print(slug, n)

# ---------- clients ----------
page("happy-holidays-messages-for-clients", '''
---
image: "/images/happy-holidays-messages-for-clients.webp"
imageAlt: "Happy holidays messages for clients: blank greeting cards, envelopes and a small gift on an office desk"
imageW: 1200
imageH: 675
title: "Happy Holidays Messages for Clients: 48 Professional Wishes"
listTitle: "Happy holidays messages for clients"
description: "48 happy holidays messages for clients and customers: professional card wishes, short email sign-offs, thank-you notes and warm New Year lines for business."
category: "Holiday wishes"
answer: "A good happy holidays message for a client thanks them for their business, wishes them a restful season and looks ahead to the new year, in two or three sentences. For example: Thank you for your trust and partnership this year. Wishing you and your team a happy holiday season and a successful new year."
faq:
  - q: "What do you write in a holiday card to clients?"
    a: "Thank them for working with you, wish them a good holiday season and mention the year ahead. Add one personal line if you know them well, and sign it by hand rather than with a printed name only."
  - q: "Should I say Merry Christmas or Happy Holidays to clients?"
    a: "Happy holidays or season's greetings is the safe choice for clients, because you may not know which holidays they celebrate. Use Merry Christmas only when you know the client celebrates it."
  - q: "When should I send holiday messages to clients?"
    a: "Aim for the first two weeks of December, before people go on leave. Cards sent in the last days before the break often sit unread until January."
  - q: "Is it OK to send a holiday email instead of a card to clients?"
    a: "Yes. A short personal email is fine, especially for clients you mainly speak to online. Write each one individually rather than sending one mass message with everyone in copy."
date: 2026-12-05
---
''', "Client messages work best when they are short, sincere and free of sales talk. Pick a message, then add one line about the work you did together.", [
("Professional holiday messages for clients", [
"Thank you for your trust and partnership this year. Wishing you and your team a happy holiday season and a successful new year.",
"It has been a pleasure working with you this year. Warm wishes for a restful holiday season.",
"Season's greetings from all of us. We are grateful for your business and look forward to working together in the new year.",
"Wishing you a joyful holiday season and a prosperous year ahead. Thank you for choosing to work with us.",
"Thank you for a great year of collaboration. May the holidays bring you rest and time with the people who matter most.",
"Our whole team sends warm wishes for the holidays and our sincere thanks for your continued support.",
"Happy holidays! Working with you has been one of the highlights of our year.",
"We appreciate your loyalty and confidence in us. Wishing you peace and happiness this holiday season.",
"Thank you for being such a valued client. We wish you a wonderful holiday and every success in the coming year.",
"As the year comes to a close, we want to say thank you. Happy holidays to you and your family.",
"Wishing you a holiday season full of warmth and a new year full of good news.",
"Thank you for your partnership in a busy and rewarding year. Enjoy a well-earned break.",
]),
("Short holiday wishes for client emails", [
"Happy holidays, and thank you for a great year.",
"Warm wishes for the season.",
"Wishing you a restful break and a strong start to the new year.",
"Season's greetings and thanks for your business.",
"Happy holidays from all of us.",
"Thanks for a wonderful year together. Enjoy the holidays.",
"Wishing you and your team a happy and healthy holiday season.",
"Best wishes for the holidays and the year ahead.",
"Have a peaceful holiday season.",
"Thank you for working with us. Happy holidays!",
]),
("Thank-you messages for loyal clients", [
"You have been with us for years now, and we never take that for granted. Thank you, and happy holidays.",
"Clients like you are the reason we love what we do. Wishing you a very happy holiday season.",
"Thank you for every referral, every kind word and every project this year. Happy holidays.",
"Your feedback helped us improve this year. We are grateful, and we wish you a wonderful season.",
"Thank you for growing with us. Here is to another year of working together. Happy holidays.",
"We could not ask for a better client to work with. Warmest wishes for the holidays.",
"Thank you for your patience, trust and good humour all year. Enjoy the holidays.",
"It means a lot that you keep choosing us. Wishing you a joyful season and a bright new year.",
]),
("Holiday messages for new clients", [
"Welcome aboard, and happy holidays! We are excited about everything we will do together next year.",
"Thank you for choosing us this year. We look forward to a long partnership. Season's greetings.",
"It has been a great start working with you. Wishing you a happy holiday season.",
"We are glad you joined us this year. Have a restful holiday and we will see you in the new year.",
"Thank you for giving us the chance to work with you. Warm wishes for the season.",
"Happy holidays! We are already looking forward to our first full year together.",
]),
("New Year messages for clients", [
"Wishing you a happy new year and a year of growth and good results.",
"Thank you for a great year. We look forward to doing even more for you next year.",
"Here is to a successful new year for you and your business.",
"May the new year bring you new opportunities, steady success and good health.",
"Happy new year! We are ready to help you reach your goals in the year ahead.",
"Wishing you a bright and prosperous new year. Thank you for being our client.",
]),
("Holiday messages for customers", [
"Thank you for shopping with us this year. Happy holidays from our family to yours.",
"Every order this year meant a lot to our small team. Thank you, and season's greetings.",
"Happy holidays to the customers who made our year. We are grateful for every one of you.",
"Wishing you a cosy holiday season and thank you for supporting our business.",
"Thank you for choosing us again and again. Enjoy the holidays.",
"From all of us behind the counter, happy holidays and a happy new year.",
]),
], '''## Tips for writing holiday messages to clients

- **Skip the sales pitch:** no discounts or offers in the card itself.
- **Personalise one line:** mention a project, a milestone or a meeting you enjoyed.
- **Use an inclusive greeting** unless you know which holiday the client celebrates.
- **Sign by hand:** a real signature from the person they deal with matters more than a logo.

For your own team, see our [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/). For more seasonal ideas, browse [Christmas wishes](/christmas-wishes/) and [New Year wishes](/new-year-wishes/).''')

# ---------- dad ----------
page("birthday-wishes-for-dad", '''
---
image: "/images/birthday-wishes-for-dad.webp"
imageAlt: "Birthday wishes for dad: a birthday cake with lit candles next to a blank card, a wrapped gift and a coffee mug"
imageW: 1200
imageH: 675
title: "Birthday Wishes for Dad: 52 Messages from Son and Daughter"
listTitle: "Birthday wishes for dad"
description: "52 birthday wishes for dad: short card messages, heartfelt thank-yous, funny dad jokes, wishes from a son or daughter, and messages for milestone birthdays."
category: "Birthday wishes"
answer: "A good birthday wish for your dad thanks him for something real and wishes him a great year. For example: Happy birthday, Dad. Thank you for always being there, for every lift, every bit of advice and every bad joke. I hope this year gives you everything you have given us."
faq:
  - q: "What should I write in my dad's birthday card?"
    a: "Start with happy birthday, then name one thing you are grateful for, such as a lesson he taught you or a memory you share. Finish with a wish for his year and sign off with love."
  - q: "How do I write a funny birthday message for my dad?"
    a: "Tease him about something he is known for, like his dad jokes, his music or the thermostat, then end with a warm line so it still feels loving."
  - q: "What is a short birthday wish for dad?"
    a: "Happy birthday, Dad. Thanks for everything, always. Short wishes work well for texts and social media posts."
  - q: "What do you write for a dad's 60th or 70th birthday?"
    a: "Celebrate the years and what he has done with them: Happy 60th, Dad. Sixty years of hard work, good advice and better stories. Here is to many more."
date: 2026-12-05
---
''', "Dads rarely ask for much on their birthday, so a few honest words go a long way. Here are messages you can copy as they are or make your own.", [
("Short birthday wishes for dad", [
"Happy birthday, Dad. Thanks for everything, always.",
"Happy birthday to my first hero.",
"Wishing the best dad a really great birthday.",
"Happy birthday, Dad. You are one of a kind.",
"Cheers to you, Dad. Have a brilliant birthday.",
"Happy birthday to the man who taught me how to do almost everything.",
"Hope your day is as great as you are, Dad.",
"Happy birthday, Dad. Love you more than I say.",
"Another year wiser and still the best. Happy birthday, Dad.",
"Happy birthday to my favourite person to call for advice.",
]),
("Heartfelt birthday messages for dad", [
"Happy birthday, Dad. Thank you for always being there, for every lift, every bit of advice and every bad joke. I hope this year gives you everything you have given us.",
"Dad, you showed me what hard work and kindness look like without ever needing to say it. Happy birthday.",
"Everything good in me has a little bit of you in it. Happy birthday, Dad.",
"Thank you for the sacrifices I only understood once I grew up. I hope today you feel how much you are loved.",
"You never missed the moments that mattered to me. Today I want to make sure yours is special. Happy birthday.",
"Happy birthday to the man who stayed calm when I panicked and proud when I doubted myself.",
"Dad, you are my example, my safety net and my friend. Have the happiest birthday.",
"I am lucky to have a dad who listens, laughs and always turns up. Happy birthday.",
"Thank you for teaching me that it is OK to fail, as long as I try again. Happy birthday, Dad.",
"Wishing you good health, slow mornings and lots of time doing what you love this year. Happy birthday, Dad.",
]),
("Funny birthday wishes for dad", [
"Happy birthday, Dad. I got you the best present ever: me. You're welcome.",
"Happy birthday to the man who still thinks the thermostat is a family heirloom.",
"Dad, your jokes are getting older, but at least you're aging better than them. Happy birthday.",
"Happy birthday! Don't worry about getting older, you've been an expert at dad things for years.",
"Thanks for passing on your good looks. Shame about the dance moves. Happy birthday, Dad.",
"Happy birthday to the only person who can fall asleep during a movie he chose.",
"Dad, you're not old. You're vintage. Happy birthday.",
"Happy birthday! I'd make you a cake, but we both know you'd rather tell me how to make it.",
"Happy birthday to the king of the grill, the remote and the five-minute nap that lasts an hour.",
"Another year of you saying you don't want anything for your birthday. Happy birthday, Dad. I got you something anyway.",
]),
("Birthday wishes for dad from a daughter", [
"Happy birthday, Dad. No matter how old I get, I will always be your little girl.",
"You were my first dance partner and you're still my biggest fan. Happy birthday, Dad.",
"Thank you for making me feel brave and believing I could do anything. Happy birthday.",
"Every guy gets measured against you, Dad, and the bar is very high. Happy birthday.",
"Happy birthday to the man who fixed my bike, my car and my bad days.",
"I hope you know how proud I am to be your daughter. Happy birthday, Dad.",
]),
("Birthday wishes for dad from a son", [
"Happy birthday, Dad. The older I get, the more I realise how right you were.",
"You taught me how to be a man by showing me, not telling me. Happy birthday.",
"Happy birthday to my coach, my mentor and the reason I can change a tyre.",
"If I turn out to be half the dad you are, I'll be doing well. Happy birthday.",
"Thanks for every game you watched and every lesson you never lectured. Happy birthday, Dad.",
"Happy birthday, Dad. Let me get the bill this time.",
]),
("Milestone birthday wishes for dad", [
"Happy 50th, Dad. Half a century of good advice and questionable jokes. Here's to the next 50.",
"Happy 60th, Dad. Sixty years of hard work, good advice and better stories. Here is to many more.",
"Happy 70th birthday, Dad. Seventy years young and still the one we all turn to.",
"Happy 80th, Dad. Thank you for eighty years of love, patience and wisdom shared with all of us.",
"Cheers to a big birthday, Dad. The best years are the ones still to come.",
]),
("Religious birthday wishes for dad", [
"Happy birthday, Dad. I thank God every day for giving me a father like you.",
"May God bless you with health, peace and joy in the year ahead. Happy birthday, Dad.",
"Praying that this new year of your life is filled with God's grace and many happy days.",
]),
], '''## Tips for writing a birthday message for dad

- **Name one real thing:** a trip, a lesson, a phrase he always says.
- **Funny is fine,** but end with one warm line so he knows you mean it.
- **Keep it short for texts** and save the longer message for the card.

Writing for the rest of the family? See [birthday wishes for mom](/birthday-wishes-for-mom/), [birthday wishes for sister](/birthday-wishes-for-sister/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).''')

# ---------- sister ----------
page("birthday-wishes-for-sister", '''
---
image: "/images/birthday-wishes-for-sister.webp"
imageAlt: "Birthday wishes for sister: cupcakes, flowers, balloons and a blank greeting card on a pastel table"
imageW: 1200
imageH: 675
title: "Birthday Wishes for Sister: 52 Sweet, Funny and Short Messages"
listTitle: "Birthday wishes for sister"
description: "52 birthday wishes for your sister: short texts, heartfelt card messages, funny sibling jokes, wishes for an older or younger sister, and religious blessings."
category: "Birthday wishes"
answer: "A good birthday wish for your sister mixes love with a little sibling humour. For example: Happy birthday to my sister, my first best friend and the only person who remembers all my embarrassing stories. Thank you for always having my back. I hope this year is your best one yet."
faq:
  - q: "What do I write in my sister's birthday card?"
    a: "Say happy birthday, add one memory or inside joke only the two of you share, and tell her what she means to you. A short, specific message feels more personal than a long general one."
  - q: "What is a short birthday message for a sister?"
    a: "Happy birthday, sis. Lucky to have you. Short lines like this work well for texts, Instagram stories and gift tags."
  - q: "How do I make a birthday wish for my sister funny?"
    a: "Joke about sibling life: stolen clothes, who was the favourite, or fights over the front seat. Finish with a loving line so the teasing lands well."
  - q: "What should I write for my sister on social media?"
    a: "Keep it short, add a photo of the two of you, and use a line like: Happy birthday to my sister and forever partner in crime."
date: 2026-12-05
---
''', "A sister is part best friend, part rival and part second mum. These messages cover all three. Copy one, then add a memory only she will get.", [
("Short birthday wishes for sister", [
"Happy birthday, sis. Lucky to have you.",
"Happy birthday to my sister and forever partner in crime.",
"Cheers to you, sis. Have the best day.",
"Happy birthday to the best sister anyone could ask for.",
"Sister by birth, friend by choice. Happy birthday.",
"Happy birthday! You make life a lot more fun.",
"Love you, sis. Have a beautiful birthday.",
"Happy birthday to my favourite person to text at midnight.",
"Wishing my sister a day as amazing as she is.",
"Happy birthday, sis. Here's to you.",
]),
("Heartfelt birthday messages for sister", [
"Happy birthday to my sister, my first best friend and the only person who remembers all my embarrassing stories. Thank you for always having my back. I hope this year is your best one yet.",
"No matter where life takes us, you are always home to me. Happy birthday, sis.",
"You have been my cheerleader, my advisor and my shoulder to cry on. I hope today you feel as loved as you make me feel.",
"Growing up with you was the best part of growing up. Happy birthday.",
"Thank you for every secret kept, every borrowed outfit returned and every late-night talk. Happy birthday, sister.",
"I am so proud of the woman you have become. Wishing you a year full of happiness.",
"Some people have to search for a best friend. I was born with mine. Happy birthday.",
"You make every family gathering better just by being there. Happy birthday, sis.",
"Wishing you love, laughter and a year where everything goes your way.",
"I don't say it enough, but I'd be lost without you. Happy birthday, sister.",
]),
("Funny birthday wishes for sister", [
"Happy birthday to the sister who still owes me a sweater from 2015.",
"Let's be honest, I'm the favourite. But it's your birthday, so you can pretend today.",
"Happy birthday, sis! Thanks for taking the blame for most of the things I did.",
"You're another year older, but don't worry, I'll always be older at heart. Happy birthday.",
"Happy birthday to the only person allowed to insult me and still get a present.",
"I'd give you the front seat today, but only because it's your birthday.",
"Happy birthday! We share the same genes, which explains why you're so good-looking.",
"Sis, I promise not to tell anyone your real age. For a small fee. Happy birthday.",
"Happy birthday to my sister, who knows all my secrets and luckily keeps most of them.",
"Thanks for being my sister. You were the only one who could stand me growing up.",
]),
("Birthday wishes for older sister", [
"Happy birthday to the big sister who paved the way and let me make my own mistakes.",
"You always looked out for me, even when I didn't want you to. Thank you, and happy birthday.",
"Big sister, you are still the person I want to be like. Happy birthday.",
"Thanks for teaching me everything Mum and Dad didn't. Happy birthday, sis.",
"Happy birthday to my big sister, my first role model and my forever protector.",
"You'll always be older, but you'll never stop being cool. Happy birthday.",
]),
("Birthday wishes for younger sister", [
"Happy birthday to my little sister, who isn't so little anymore.",
"I used to look after you. Now I look up to you. Happy birthday, sis.",
"Happy birthday to the baby of the family. You'll always be the baby to me.",
"Watching you grow up has been one of the best things in my life. Happy birthday.",
"Little sis, I'm so proud of you. Have the most amazing birthday.",
"Happy birthday! You were annoying as a kid, but you turned out brilliant.",
]),
("Religious birthday wishes for sister", [
"Happy birthday, sister. I thank God for the gift of you in my life.",
"May God bless you with good health, joy and peace this year and always.",
"Praying that this new year of your life is full of God's love and answered prayers. Happy birthday.",
"May the Lord guide your steps and fill your heart with happiness. Happy birthday, sis.",
]),
], '''## Tips for writing a birthday message for your sister

- **Use an inside joke:** a nickname, a holiday mishap or a song you both know.
- **Balance teasing with love:** one joke, one sincere line.
- **Add a photo** if you are posting on social media.

More family wishes: [birthday wishes for mom](/birthday-wishes-for-mom/), [birthday wishes for dad](/birthday-wishes-for-dad/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).''')
