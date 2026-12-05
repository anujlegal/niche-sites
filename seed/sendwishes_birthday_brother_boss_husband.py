import html
OUT = "/home/claude/niche-sites/sites/sendwishes/content/"
TODAY = "2026-12-06"

def block(msgs):
    return "\n".join(f'<div class="copy"><p>{html.escape(m)}</p><button type="button">Copy</button></div>' for m in msgs)

def page(slug, fm, intro, sections, outro):
    body = [intro, ""]
    n = 0
    for h, msgs in sections:
        n += len(msgs)
        body += [f"## {h}", "", block(msgs), ""]
    body.append(outro)
    open(OUT + slug + ".md", "w").write(fm.strip().replace("DATE", TODAY) + "\n\n" + "\n".join(body).strip() + "\n")
    print(slug, n)

# ---------- brother ----------
page("birthday-wishes-for-brother", '''
---
image: "/images/birthday-wishes-for-brother.webp"
imageAlt: "Birthday wishes for brother: chocolate birthday cake with candles, a wrapped gift and balloons on a wooden table"
imageW: 1200
imageH: 675
title: "Birthday Wishes for Brother: 48 Funny, Short and Heartfelt"
listTitle: "Birthday wishes for brother"
description: "48 birthday wishes for your brother: short texts, funny sibling jokes, heartfelt card messages, lines for an older or younger brother and religious blessings."
category: "Birthday wishes"
answer: "A good birthday wish for your brother mixes a little teasing with real thanks. For example: Happy birthday to my brother, my oldest teammate and the only person who can annoy me and make me laugh in the same minute. Thanks for always having my back. Have a great year."
faq:
  - q: "What do I write in my brother's birthday card?"
    a: "Wish him happy birthday, add one shared memory or inside joke, and end with a line about what he means to you. Brothers often prefer short and funny over long and sentimental, so keep it to three or four sentences."
  - q: "What is a short birthday message for a brother?"
    a: "Happy birthday, bro. Proud to be your sibling. Lines this short work for a text, a story post or a gift tag."
  - q: "How can I make a birthday wish for my brother funny?"
    a: "Joke about sibling life: who got blamed, who ate the last slice, or who is the better-looking one. Finish with something kind so the joke lands as affection."
  - q: "What do I say to my brother on his birthday if we live far apart?"
    a: "Mention that you miss him, name one thing you want to do together next time you meet, and send a photo of the two of you. A quick call on the day means more than a long text."
date: DATE
---
''', "Brothers rarely want a speech, but they do like knowing you mean it. Pick a message below, then add one memory only the two of you share.", [
("Short birthday wishes for brother", [
"Happy birthday, bro. Proud to be your sibling.",
"Happy birthday to my brother and lifelong teammate.",
"Another year older, still my favourite brother. Happy birthday.",
"Cheers to you, bro. Have a great day.",
"Happy birthday to the best brother around.",
"Wishing my brother a birthday as solid as he is.",
"Happy birthday! Lucky to have you in my corner.",
"Big day for a great guy. Happy birthday, brother.",
"Have a brilliant birthday, bro. You've earned it.",
"Happy birthday, brother. Here's to you.",
]),
("Heartfelt birthday messages for brother", [
"Happy birthday to my brother, my oldest teammate and the only person who can annoy me and make me laugh in the same minute. Thanks for always having my back. Have a great year.",
"You've taught me more than you know, mostly by example. Happy birthday, brother.",
"Whatever changes in life, knowing you are there never does. Happy birthday.",
"I'm proud of the man you've become. Wishing you a year full of good things.",
"Thanks for every lift, every loan and every honest word I didn't want to hear. Happy birthday.",
"Growing up with you made home a lot louder and a lot better. Happy birthday, brother.",
"You're not just my brother, you're one of my best friends. Hope today is great.",
"Wishing you health, happiness and plenty of reasons to celebrate this year.",
"I don't say it often, but I'm grateful for you every day. Happy birthday.",
"May this year bring you everything you've been working so hard for. Happy birthday, bro.",
]),
("Funny birthday wishes for brother", [
"Happy birthday to the brother who still owes me for every time I didn't tell Mum.",
"You're getting older, but don't worry, I'm still the good-looking one. Happy birthday.",
"Happy birthday, bro! I'd give you the last slice today, but let's not get carried away.",
"Congratulations on another year of being almost as cool as me.",
"Happy birthday to the person who taught me how to get away with things.",
"Bro, I got you the best present ever: me as your sibling. You're welcome.",
"Happy birthday! Try not to pull anything while blowing out the candles.",
"Another year wiser? Let's not get our hopes up. Happy birthday, bro.",
"Happy birthday to my brother, my partner in crime and my favourite person to blame.",
"I was going to roast you on your birthday, but there's not enough time in one day.",
]),
("Birthday wishes for older brother", [
"Happy birthday to the big brother who showed me the way, and sometimes how not to do it.",
"You went first so I could follow. Thank you for paving the road. Happy birthday.",
"To my older brother: you were my first hero, and in many ways you still are.",
"Thanks for looking out for me all these years, big bro. Happy birthday.",
"Happy birthday to my older brother. I promise not to mention the grey hairs.",
"Every good piece of advice I give started with you. Happy birthday, big brother.",
]),
("Birthday wishes for younger brother", [
"Happy birthday to my little brother, who somehow got taller than me.",
"Watching you grow up has been one of the best parts of my life. Happy birthday.",
"To my younger brother: I'll always look out for you, even when you don't need it.",
"Happy birthday, little bro. You've become someone I really look up to.",
"You were the annoying kid who followed me everywhere. Now you're one of my favourite people. Happy birthday.",
"Happy birthday to my baby brother. Still the baby, no matter how old you get.",
]),
("Religious birthday blessings for brother", [
"Happy birthday, brother. May God bless you with health, wisdom and peace this year.",
"Praying that this new year of life brings you joy and keeps you close to God.",
"May the Lord guide your steps and fill your days with His grace. Happy birthday.",
"Thanking God for the gift of a brother like you. Happy birthday.",
"May God's blessings follow you today and every day. Happy birthday, bro.",
"Wishing you a birthday full of faith, hope and love.",
]),
], """## How to write a birthday message for your brother

- **Keep it short.** Two or three lines feel natural between brothers.
- **Add one specific memory.** A road trip, a shared joke or a childhood disaster makes any message personal.
- **Balance jokes with thanks.** Tease him, then say one thing you're grateful for.

Writing for the rest of the family too? See [birthday wishes for sister](/birthday-wishes-for-sister/), [birthday wishes for dad](/birthday-wishes-for-dad/) and [birthday wishes for mom](/birthday-wishes-for-mom/).""")

# ---------- boss ----------
page("birthday-wishes-for-boss", '''
---
image: "/images/birthday-wishes-for-boss.webp"
imageAlt: "Birthday wishes for boss: a cupcake with a candle and a blank greeting card on an office desk beside a laptop"
imageW: 1200
imageH: 675
title: "Birthday Wishes for Boss: 44 Professional and Warm Messages"
listTitle: "Birthday wishes for boss"
description: "44 birthday wishes for your boss: professional card messages, short lines for email or Slack, warm thank-you notes, light funny wishes and team card ideas."
category: "Birthday wishes"
answer: "A good birthday wish for your boss is warm, short and professional. Wish them a happy birthday, thank them for one specific thing, and wish them a good year. For example: Happy birthday! Thank you for your guidance and for making this such a good team to work in. Wishing you a great year ahead."
faq:
  - q: "What should I write in a birthday card for my boss?"
    a: "Keep it to two or three sentences: happy birthday, a specific thank you (their support, advice or patience) and a good wish for the year. Avoid anything too personal or anything that sounds like flattery."
  - q: "Is it OK to wish my boss happy birthday on Slack or Teams?"
    a: "Yes, if your team usually does it. A short public message in the team channel is normal. Keep jokes light, since others will read it."
  - q: "Can I write a funny birthday message to my boss?"
    a: "A gentle joke about meetings, coffee or deadlines is usually fine if your boss has a relaxed style. Avoid age jokes and anything about their personal life."
  - q: "What do I write in a group birthday card for my boss?"
    a: "Each person adds one short line. If you sign for the team, use something like: Happy birthday from all of us. Thank you for leading us through a busy year."
date: DATE
---
''', "Birthday messages for a boss should be friendly but professional. These work for cards, emails and team chats. Add a specific thank you to make yours stand out.", [
("Professional birthday wishes for boss", [
"Happy birthday! Thank you for your guidance and for making this such a good team to work in. Wishing you a great year ahead.",
"Wishing you a very happy birthday and a year of success, health and well-deserved rest.",
"Happy birthday. Your leadership makes a real difference to all of us, and we're grateful.",
"Best wishes on your birthday. Thank you for your support and the example you set every day.",
"Happy birthday! I hope you take some time today to celebrate all you've achieved.",
"Wishing you a wonderful birthday and continued success in the year ahead.",
"Many happy returns. It's a pleasure working for someone who leads with such fairness.",
"Happy birthday! Thank you for trusting me with new challenges this year.",
"Wishing you a joyful birthday and a year that brings you as much success as you bring this team.",
"Happy birthday. I've learned a lot from you, and I appreciate it more than I say.",
]),
("Short birthday wishes for boss (email, Slack, Teams)", [
"Happy birthday! Hope you have a great day.",
"Wishing you a happy birthday and a relaxing evening.",
"Happy birthday from the whole team!",
"Have a fantastic birthday. Enjoy the day.",
"Many happy returns of the day!",
"Happy birthday! Hope it's a meeting-free one.",
"Best wishes on your birthday.",
"Happy birthday, and thanks for everything you do.",
"Wishing you a wonderful day and a great year ahead.",
"Happy birthday! Enjoy the cake.",
]),
("Thank-you birthday messages for a great boss", [
"Happy birthday to a boss who listens, supports and always gives credit where it's due.",
"Thank you for believing in me and helping me grow. Wishing you a brilliant birthday.",
"You've made coming to work easier and more rewarding. Happy birthday and thank you.",
"A great boss is hard to find. We're lucky to have you. Happy birthday.",
"Thank you for your patience, your advice and your good humour on the busy days. Happy birthday.",
"Your support this year meant a lot to me. I hope your birthday is as kind to you as you've been to the team.",
"Happy birthday to someone who makes leadership look easy, even when we know it isn't.",
"Thanks for being a mentor as well as a manager. Have a wonderful birthday.",
]),
("Funny birthday wishes for boss", [
"Happy birthday! As a gift, I promise to read the whole email before replying.",
"Wishing you a birthday with more cake than calendar invites.",
"Happy birthday to the only person who can make a Monday meeting bearable.",
"Happy birthday, boss. Take the afternoon off. We'll pretend we're working.",
"Here's to another year of great ideas and slightly too many action points. Happy birthday!",
"Happy birthday! May your inbox be empty and your coffee be strong.",
]),
("Birthday messages for boss from the team", [
"Happy birthday from all of us. Thank you for leading us through a busy and successful year.",
"From the whole team: happy birthday to the person who keeps us on track and smiling.",
"We may not say it often, but we appreciate you. Happy birthday from your team.",
"Happy birthday! Thank you for making this a team we're proud to be part of.",
"Wishing our fearless leader a very happy birthday. Cake is on us today.",
"Happy birthday from your team. Here's to another great year working together.",
]),
("Respectful religious birthday wishes for boss", [
"Happy birthday. May God bless you with good health and a peaceful year ahead.",
"Wishing you a blessed birthday and a year filled with joy and success.",
"May this new year bring you wisdom, strength and many reasons to be thankful. Happy birthday.",
"Praying for a year of good health and blessings for you and your family. Happy birthday.",
]),
], """## Tips for writing to your boss

- **Be specific.** "Thanks for backing my project in March" beats "thanks for everything".
- **Keep it professional.** Skip age jokes and personal comments, especially in group chats.
- **Match the channel.** Short lines for Slack or Teams, two or three sentences for a card.

More work and family messages: [Christmas messages for coworkers and boss](/christmas-messages-for-coworkers-and-boss/), [happy holidays messages for clients](/happy-holidays-messages-for-clients/) and [funny birthday wishes for friends](/funny-birthday-wishes-for-friends/).""")

# ---------- husband ----------
page("birthday-wishes-for-husband", '''
---
image: "/images/birthday-wishes-for-husband.webp"
imageAlt: "Birthday wishes for husband: a small birthday cake with candles, red roses, a gift and a blank card in warm evening light"
imageW: 1200
imageH: 675
title: "Birthday Wishes for Husband: 50 Romantic, Funny and Short"
listTitle: "Birthday wishes for husband"
description: "50 birthday wishes for your husband: romantic card messages, short texts, funny lines, heartfelt notes from wife and kids, and religious blessings to copy."
category: "Birthday wishes"
answer: "A good birthday wish for your husband tells him why you love him and looks forward to the year ahead together. For example: Happy birthday to my husband, my best friend and my favourite person to come home to. Thank you for every laugh and every quiet act of love. I can't wait for another year with you."
faq:
  - q: "What do I write in my husband's birthday card?"
    a: "Wish him happy birthday, name one thing you love about him or a moment from this year, and end with something you're looking forward to together. Specific details make it feel personal."
  - q: "What is a short romantic birthday message for a husband?"
    a: "Happy birthday to the love of my life. Every year with you is my favourite. Short lines like this suit a text, a sticky note or a gift tag."
  - q: "How can I make my husband's birthday message funny?"
    a: "Tease him about his habits, like losing the remote or his love of naps, then close with a sweet line so it reads as affection."
  - q: "What should I post for my husband's birthday on social media?"
    a: "Choose a favourite photo of the two of you and a short caption, such as: Happy birthday to my husband and my favourite adventure partner. Save the longer, private words for the card."
date: DATE
---
''', "Your husband hears plenty from the world. On his birthday, he wants to hear it from you. Pick a message, then add a memory or plan that is just yours.", [
("Short birthday wishes for husband", [
"Happy birthday to the love of my life. Every year with you is my favourite.",
"Happy birthday, my love. Lucky to call you mine.",
"Happy birthday to my husband and best friend.",
"Cheers to you, handsome. Happy birthday.",
"Happy birthday to my favourite person in the world.",
"Another year of loving you. Happy birthday.",
"Happy birthday, babe. You make every day better.",
"To my husband: happy birthday and thank you for everything.",
"Happy birthday to my forever date.",
"Wishing my wonderful husband the happiest birthday.",
]),
("Romantic birthday messages for husband", [
"Happy birthday to my husband, my best friend and my favourite person to come home to. Thank you for every laugh and every quiet act of love. I can't wait for another year with you.",
"Marrying you was the best decision I ever made, and I'd make it again every day. Happy birthday, my love.",
"You still give me butterflies after all this time. Happy birthday to the man who holds my heart.",
"Every adventure is better because I'm sharing it with you. Happy birthday, husband.",
"Thank you for loving me on my best days and my hardest ones. Happy birthday.",
"I fall for you a little more every year. Happy birthday to my one and only.",
"With you, home is a feeling, not a place. Happy birthday, my love.",
"Today I celebrate you: your kindness, your laugh and the way you look at me. Happy birthday.",
"Here's to growing older together and staying silly together. Happy birthday, darling.",
"You are my calm, my fun and my favourite plan. Happy birthday.",
]),
("Funny birthday wishes for husband", [
"Happy birthday to the man who can find anything except the thing he's looking for.",
"You're not getting older, you're just getting more experienced at napping. Happy birthday.",
"Happy birthday, love. Today you get full control of the remote. Enjoy it.",
"Thank you for putting up with me. Your birthday present is that I'll keep doing it.",
"Happy birthday to my husband, who still thinks he's a better driver than me.",
"You're officially old enough to complain about the thermostat. Happy birthday!",
"Happy birthday! I love you more than you love snacks, and that's saying something.",
"Another year of me being right and you being handsome. Happy birthday, babe.",
"Happy birthday to the man who says he's 'nearly ready' 20 minutes before he is.",
"Don't worry about the candles. I've got the fire extinguisher ready. Happy birthday!",
]),
("Heartfelt birthday messages for husband", [
"You work so hard for our family, and I see it every day. Happy birthday, and thank you.",
"I'm so proud of the man you are and the life we've built. Happy birthday.",
"Thank you for being my partner in every sense of the word. Happy birthday, my love.",
"You make the hard days easier and the good days brilliant. Happy birthday.",
"Wishing you a year of good health, big wins and plenty of rest. You deserve all of it.",
"I hope today you feel as loved and appreciated as you make me feel. Happy birthday.",
]),
("Birthday wishes for husband from wife and kids", [
"Happy birthday to the best husband and the best dad. We love you more than words.",
"From all of us: happy birthday to the man who keeps our family laughing.",
"The kids made the card, but the love is from all of us. Happy birthday, Dad and husband.",
"Happy birthday to our hero, our coach and our favourite storyteller.",
"Watching you be a dad makes me love you even more. Happy birthday.",
"Happy birthday from your biggest fans. We're so lucky you're ours.",
"Thank you for every school run, every bedtime story and every hug. Happy birthday from all of us.",
]),
("Religious birthday blessings for husband", [
"Happy birthday, my love. I thank God every day for bringing you into my life.",
"May God bless you with health, strength and joy in this new year. Happy birthday, husband.",
"Praying that God's love surrounds you today and always. Happy birthday.",
"You are a blessing to me and to our family. May God keep you in His care this year.",
"May the Lord guide our marriage and fill your year with peace. Happy birthday.",
"Thanking God for another year of you. Happy birthday, my husband.",
"May your birthday be full of God's grace and your year full of His blessings.",
]),
], """## How to write a birthday message for your husband

- **Be specific.** Mention a moment from this year, a trip, or a small thing he does that you love.
- **Look ahead.** Name something you're excited to do together in the coming year.
- **Mix sweet and funny.** A playful line followed by a heartfelt one feels natural.

More love and family messages: [anniversary wishes for wife](/anniversary-wishes-for-wife/), [birthday wishes for brother](/birthday-wishes-for-brother/) and [birthday wishes for dad](/birthday-wishes-for-dad/).""")
