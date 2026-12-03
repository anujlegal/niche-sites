import html
def page(slug,fm,intro,sections,outro=""):
    body=intro+"\n\n"
    for h,items in sections:
        body+=f"## {h}\n\n"+"".join(f'<div class="copy"><p>{html.escape(i)}</p><button type="button">Copy</button></div>\n' for i in items)+"\n"
    body+=outro+'\n\n<script src="/copy.js" defer></script>\n'
    open(f"sites/sendwishes/content/{slug}.md","w").write("---\n"+fm.strip()+"\ndate: 2026-12-01\n---\n\n"+body)

page("christmas-wishes","""
title: "Christmas Wishes 2026: 40 Messages for Family, Friends and Work"
listTitle: "Christmas wishes"
description: "40 Christmas wishes to copy into a card or text: warm messages for family, short lines for friends, professional wishes for colleagues and clients."
category: Holiday wishes
featured: true
answer: "A good Christmas message wishes the person something specific for the season, such as rest, time with family or a good start to the new year, for example: Merry Christmas. I hope your days are slow, your table is full and the people you love are close by."
faq:
  - q: "What do you write in a Christmas card to a colleague?"
    a: "Keep it warm and simple: thank them for the year and wish them a restful break, for example: Thank you for a great year working together. Wishing you a restful Christmas and a happy New Year."
  - q: "What is a non-religious Christmas message?"
    a: "Wish them peace, rest and time with loved ones, or use Season's greetings or Happy holidays."
""","""Copy a message and add a name or one line about the year you shared. Personal details matter more than long sentences.""",[
("Christmas wishes for family",[
"Merry Christmas. I hope your days are slow, your table is full and the people you love are close by.",
"Christmas always feels like home because of you. Wishing our whole family a peaceful, happy season.",
"Merry Christmas to the family who knows all my stories and still laughs at them.",
"Wishing you warm mornings, long dinners and plenty of time together this Christmas.",
"Of all the gifts this year, having you as family is still the best one. Merry Christmas.",
"May this Christmas bring rest to tired hearts and joy to every corner of our home.",
"Merry Christmas, Mom and Dad. Thank you for every tradition you gave us.",
"To my brother and sister: Merry Christmas. Same jokes, same arguments, same love.",
"Wishing you a Christmas full of small, perfect moments.",
"Merry Christmas from our home to yours, with love.",
]),
("Short Christmas messages for friends",[
"Merry Christmas! Thanks for making this year better.",
"Wishing you cosy nights and good company this Christmas.",
"Merry Christmas, friend. Eat well, rest well, laugh a lot.",
"Happy holidays! Let's make next year even better.",
"Merry Christmas to my favourite person to complain about everything with.",
"Cheers to good friends and too many cookies. Merry Christmas.",
"Season's greetings! Can't wait to catch up in the new year.",
"Merry Christmas. You are one of my favourite gifts.",
"Wishing you a holiday as fun as our worst ideas.",
"Merry Christmas and a very happy New Year to you and yours.",
]),
("Professional Christmas wishes for colleagues and clients",[
"Thank you for a great year of working together. Wishing you a restful Christmas and a happy New Year.",
"Season's greetings and our sincere thanks for your trust this year.",
"Wishing you and your team a peaceful holiday season and a successful year ahead.",
"Thank you for your partnership this year. We look forward to working together again in the new year.",
"Happy holidays from all of us. Enjoy a well-earned break.",
"Merry Christmas and thank you for everything you brought to the team this year.",
"Wishing you a relaxing holiday season and a bright start to the new year.",
"Warm wishes for the holidays and every success in the year ahead.",
"It has been a pleasure working with you. Merry Christmas and happy New Year.",
"Thank you for your support this year. Wishing you health and happiness this season.",
]),
("Funny Christmas wishes",[
"Merry Christmas. May your gifts be thoughtful and your relatives be brief.",
"I was going to get you something amazing, but then I remembered I am the gift. Merry Christmas.",
"Merry Christmas! Remember, calories do not count in December.",
"Wishing you a Christmas with fewer tangled lights and more naps.",
"Merry Christmas. Let's pretend we will start the diet in January.",
"Hope Santa brings you everything on your list, and someone to assemble it.",
"Merry Christmas! Our elf on the shelf has seen things. Let's leave it there.",
"Wishing you a Christmas where the Wi-Fi is strong and the family debates are short.",
"Merry Christmas from someone who has already eaten half the chocolate advent calendar.",
"May your coffee be strong and your Christmas jumper be loud.",
]),
])

page("new-year-wishes","""
title: "Happy New Year Wishes 2027: 30 Messages to Send at Midnight"
listTitle: "New Year wishes 2027"
description: "30 Happy New Year 2027 wishes for friends, family and colleagues: hopeful messages, short texts for midnight and funny resolutions to share."
category: Holiday wishes
featured: false
answer: "A Happy New Year message works best when it looks forward: wish the person something specific for 2027, such as good health, new adventures or more time together, for example: Happy New Year. Here's to a 2027 full of good news, good food and good people."
""","""Copy one of these for your midnight text, then add a memory from 2026 you are glad you shared.""",[
("Happy New Year wishes for friends and family",[
"Happy New Year. Here's to a 2027 full of good news, good food and good people.",
"Thank you for being part of my 2026. I can't wait to see what we get up to in 2027.",
"Happy New Year! May this year be kind to you and generous with good surprises.",
"Wishing you health, calm and a little more time for the things you love in 2027.",
"New year, same us. Happy New Year to my favourite people.",
"May 2027 bring you everything you worked so hard for this year. Happy New Year.",
"Happy New Year to the people who make every year better.",
"Here's to fresh starts, old friends and a year we will talk about for a long time.",
"Wishing you twelve months of good luck and fifty-two weeks of fun. Happy New Year.",
"Happy New Year! Let's make 2027 the year we finally take that trip.",
]),
("Short New Year texts for midnight",[
"Happy New Year! 2027, here we go.",
"Cheers to a brilliant 2027!",
"Happy New Year. So glad you're in my life.",
"New year, new memories. Happy 2027!",
"Wishing you the best year yet.",
"Happy New Year from my sofa to yours.",
"May 2027 be your year. Happy New Year!",
"Happy New Year! Thanks for everything in 2026.",
"Here's to 365 new chances. Happy New Year.",
"Happy New Year, friend. Big things ahead.",
]),
("Professional New Year wishes",[
"Happy New Year. Thank you for your support in 2026; we look forward to working with you in 2027.",
"Wishing you and your team a healthy and successful 2027.",
"Happy New Year! Here's to new goals and shared success in the year ahead.",
"Thank you for a great year together. Wishing you every success in 2027.",
"Warm wishes for a prosperous New Year from all of us.",
"Happy New Year. We are grateful for your partnership and excited for what's next.",
"May 2027 bring you growth, good health and great results.",
"Happy New Year and thank you for being a valued part of our year.",
"Here's to a productive, rewarding 2027. Happy New Year.",
"Season's greetings and best wishes for the New Year.",
]),
])
print("ok")
