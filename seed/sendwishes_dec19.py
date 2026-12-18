src=open("/home/claude/niche-sites/seed/sendwishes_dec16.py").read().split('\npage("christmas-messages-for-neighbours')[0]
for a,b in [('"date":"2026-12-16"}','"date":"2026-12-19"}'),('{"christmas-messages-for-neighbours","new-year-messages-for-boss","good-morning-messages"}','{"congratulations-messages","get-well-soon-messages","thank-you-messages-for-teachers"}')]:
    assert src.count(a)==1; src=src.replace(a,b)
exec(src)

page("congratulations-messages","Congratulations messages: a blank white card with gold confetti, yellow flowers and a glass of sparkling wine",
"Congratulations Messages: {n} Ways to Say Well Done","Congratulations messages",
"{n} congratulations messages to copy: short texts, notes for a new job, promotion, graduation, new home, engagement and baby, plus funny lines.",
"Everyday messages",
"A good congratulations message names what the person achieved and says why it matters. For example: Congratulations on the new job! You worked so hard for this, and they're lucky to have you. Keep it short for a text, add a memory or a wish for the future in a card, and sign off warmly.",
[("What is a nice way to say congratulations?","Name the achievement and add something personal, such as: So proud of you for finishing your degree. You earned every bit of this. That feels warmer than the word congratulations on its own."),
("What do you write in a congratulations card for a coworker?","Keep it friendly and professional: Congratulations on your promotion. It's well deserved, and I'm looking forward to working with you in your new role."),
("Is it congratulations or congrats?","Both are fine. Congrats is casual and works for texts and social media. Write congratulations in full for a card, a formal email or someone you don't know well.")],
"Big news deserves more than a thumbs-up emoji. Pick the message that fits the moment, add the person's name or a detail only you would know, and send it while the news is fresh.",[
("Short congratulations messages",[
"Congratulations! You made it happen.",
"So proud of you. Well done!",
"Huge congrats. You earned this.",
"Way to go! Enjoy every minute of it.",
"Congratulations on your big news!",
"You did it! Time to celebrate.",
"Hard work pays off. Congratulations!",
"Cheering you on today and always.",
"This is wonderful news. Congrats!",
"Well deserved and long overdue. Congratulations!"]),
("Congratulations on a new job or promotion",[
"Congratulations on the new job! They picked the right person.",
"A promotion well earned. I can't wait to see what you do with it.",
"New title, same brilliant you. Congratulations!",
"They're lucky to have you. Good luck on your first day!",
"All those late nights paid off. Congratulations on the promotion.",
"Congratulations on your new role. You've worked so hard for this step.",
"Wishing you a great start in your new job and plenty of success ahead.",
"The team is getting a real gem. Congrats on the new position!"]),
("Congratulations on graduating",[
"Congratulations, graduate! The world is ready for you.",
"All those exams, essays and early mornings, and now you've done it. So proud of you.",
"You worked for every page of that diploma. Congratulations!",
"Happy graduation! May this be the first of many big days.",
"Caps off to you. Congratulations on graduating!",
"Your hard work has a certificate now. Well done, graduate."]),
("Congratulations on a new home, engagement or baby",[
"Congratulations on your new home! May it be full of laughter and good dinners.",
"Happy keys day! Wishing you many happy years in your new place.",
"Congratulations on your engagement! I'm so happy for you both.",
"Two hearts, one plan. Congratulations on getting engaged!",
"Congratulations on your little one! Welcome to the world, tiny human.",
"Your family just got bigger and so did our hearts. Congratulations!",
"Wishing you sweet cuddles and some sleep. Congratulations on your baby.",
"A new home for a new chapter. Congratulations, and enjoy settling in."]),
("Funny congratulations messages",[
"Congratulations! I always said you were the smart one. Mostly to your face.",
"Well done! Does this mean you're buying the next round?",
"You did a grown-up thing. I'm impressed and slightly scared.",
"Congrats! Please remember me when you're famous.",
"Look at you, achieving things. Congratulations, show-off.",
"I'd throw you a parade, but here's a text instead. Congrats!",
"Congratulations on adulting at an expert level."]),
("Heartfelt congratulations messages",[
"I've watched you work for this for so long. Seeing it happen makes me so happy.",
"You never gave up, even when it was hard. That's what I admire most. Congratulations.",
"This moment belongs to you. Take it in and be proud of yourself.",
"Nobody deserves this more than you do. I'm so proud to know you.",
"Whatever comes next, I'll be right here cheering. Congratulations, my friend."]),
],"""
## How do I make a congratulations message personal?

- **Name the achievement.** Say "the new job" or "your degree" instead of "your news".
- **Mention the effort.** People remember the hard part, so say you noticed it.
- **Add a wish for what's next**, such as a great first week or a happy home.

For more occasions, see our [retirement wishes](/retirement-wishes/), [good morning messages](/good-morning-messages/) and [Valentine's Day messages](/valentines-day-messages/).
""")

page("get-well-soon-messages","Get well soon messages: a breakfast tray in bed with tea, chicken soup, oranges and yellow tulips",
"Get Well Soon Messages: {n} Kind Words for Cards and Texts","Get well soon messages",
"{n} get well soon messages to copy: short texts, warm card wishes, funny lines, words after surgery, notes for a coworker and prayers for healing.",
"Everyday messages",
"A good get well soon message is short, warm and puts no pressure on the person to reply. For example: Thinking of you and hoping each day feels a little easier. No need to reply, just rest. If you mean it, add a practical offer, such as dropping off a meal or walking the dog.",
[("What do you write in a get well soon card?","Say you're thinking of them, wish them an easy recovery, and offer something specific if you can, like a meal or a lift. Avoid asking for medical details."),
("What should you not say to someone who is sick?","Avoid comparing illnesses, giving medical advice or saying you know how they feel. Skip phrases like 'at least it's not worse'. Simple kindness works better."),
("Is it okay to send a funny get well message?","Yes, if you know the person well and the illness is not serious. Light humour can lift someone's mood, but keep it gentle and skip jokes about the illness itself.")],
"Being unwell is lonely, and a few kind words help more than you might think. Choose a message, make it sound like you, and remember that no reply is needed.",[
("Short get well soon messages",[
"Get well soon. Thinking of you.",
"Sending you a big hug and lots of rest.",
"Hope you're feeling better every day.",
"Wishing you a quick and easy recovery.",
"Rest up. We miss you.",
"Take all the time you need to heal.",
"Feel better soon. You're in my thoughts.",
"Sending soup, blankets and good vibes.",
"Hoping today is a little easier than yesterday.",
"Get well soon. The world's quieter without you."]),
("Warm get well wishes for a card",[
"Thinking of you and wishing you strength, comfort and plenty of rest.",
"I hope you're surrounded by people who love you and the comfiest pillows.",
"Wishing you gentle days and a recovery that feels quicker than expected.",
"Just a note to say I care, and I'm here whenever you need anything.",
"Take it one day at a time. I'll be cheering for every good one.",
"May each morning bring you a little more energy and a lot more comfort.",
"Sending love your way and hoping you're back on your feet soon.",
"Please don't rush. Get better at your own pace, and let us spoil you a bit."]),
("Get well messages after surgery",[
"Glad the surgery is behind you. Now the only job is resting.",
"Wishing you a smooth recovery after your operation. Let others do the lifting.",
"The hard part is done. Here's to healing well and feeling stronger every day.",
"Thinking of you after surgery and sending all the patience you'll need.",
"Rest, follow the doctor's orders, and let me know when you fancy a visitor.",
"Recovery takes time, but you've got this. Sending love."]),
("Get well messages for a coworker",[
"Get well soon! Your desk misses you, and so do we.",
"Wishing you a speedy recovery. Don't think about work, we've got it covered.",
"Hope you're feeling better soon. The team sends its best.",
"Take care of yourself first. Everything here can wait.",
"Sending good wishes from all of us. Rest up and come back when you're ready.",
"Meetings are much less fun without you. Feel better soon."]),
("Funny get well soon messages",[
"Get well soon, or at least well enough to watch bad TV with me.",
"I heard rest is the best medicine. You finally have a doctor's note to nap.",
"Hurry up and feel better. I'm running out of people to complain to.",
"Being sick is no excuse to miss all the gossip. Recover fast.",
"Get well soon. Your plants and I are both wilting without you.",
"I'd bring chicken soup, but you've tasted my cooking. Here are good wishes instead."]),
("Get well prayers and blessings",[
"Praying for your healing and for peace while you rest.",
"May God give you strength for each day and comfort through each night.",
"Holding you in my prayers and asking for a full and gentle recovery.",
"Wishing you healing, hope and the comfort of knowing you're loved.",
"May you feel God's care in every kind hand that helps you get well."]),
],"""
## How do I offer help without being pushy?

Make the offer specific and easy to accept: "I'm making lasagne on Thursday, can I drop some off?" works better than "let me know if you need anything". Then leave it with them.

You might also like our [good morning messages](/good-morning-messages/) and [thank you messages for Christmas gifts](/thank-you-messages-for-christmas-gifts/).
""")

page("thank-you-messages-for-teachers","Thank you messages for teachers: red apples, a blank card, a succulent and coloured pencils on a desk in front of a chalkboard",
"Thank You Messages for Teachers: {n} Notes From Students and Parents","Thank you messages for teachers",
"{n} thank you messages for teachers: short notes, words from parents and students, end of year cards, messages for teaching assistants and funny lines.",
"Everyday messages",
"A good thank you message for a teacher names one specific thing they did. For example: Thank you for helping Maya love reading this year. She talks about your class every night. Short notes work for a card or gift tag. A sentence about real progress means more to a teacher than any present.",
[("What do you write in a thank you card for a teacher?","Thank them for one specific thing, such as patience with spelling or making maths fun, and say what difference it made. Sign with your child's name and yours if you're a parent."),
("When should you thank a teacher?","Any time, but the end of the school year, the holidays before Christmas and Teacher Appreciation Week are popular moments. A note after a good parent meeting is also welcome."),
("Should students write their own thank you note?","Yes, if they can. Even a single line or a drawing from a child means a lot. A parent can add a sentence underneath.")],
"A few honest lines from a parent or student can stay pinned above a teacher's desk for years. Pick a message, add your child's name or one moment from the year, and it will be read more than once.",[
("Short thank you messages for teachers",[
"Thank you for a wonderful year!",
"Thank you for helping me grow.",
"Best teacher ever. Thank you!",
"Thank you for your patience and kindness.",
"You made learning fun. Thank you!",
"Thanks for believing in me.",
"Thank you for everything you do for our class.",
"Lucky to have had you as my teacher.",
"Thank you for making school a happy place.",
"With thanks for a year we won't forget."]),
("Thank you messages from parents",[
"Thank you for the care you've shown our child this year. It made such a difference at home.",
"Our son started the year nervous and ends it confident. Thank you for that.",
"We've watched her love of reading grow so much this year. Thank you for lighting that spark.",
"Thank you for every extra minute you gave, and for always replying to our questions.",
"Your patience and encouragement have meant the world to our family.",
"Thank you for seeing the best in our child, even on the tricky days.",
"We'll remember this year as the one where everything clicked. Thank you so much.",
"Thank you for teaching with such heart. Our daughter adores you."]),
("Thank you messages from students",[
"Thank you for helping me when I didn't understand. You never made me feel silly.",
"Your class was my favourite part of the day.",
"You made me believe I could do hard things. Thank you.",
"Thanks for all the stories, the jokes and the extra help.",
"I'm going to miss your class so much next year.",
"Thank you for pushing me to do my best. I'm proud of how far I came.",
"You're the reason I like maths now. That's a big deal!"]),
("End of year thank you messages",[
"Thank you for a brilliant year. Enjoy a very well deserved summer break!",
"As this year ends, thank you for all the learning, laughter and patience.",
"Wishing you a restful holiday. Thank you for everything this year.",
"Another year done, and so much learned. Thank you for being amazing.",
"Thank you for making this year one to remember. Have a lovely summer."]),
("Thank you messages for teaching assistants",[
"Thank you for all the quiet help that made the biggest difference.",
"You were always there with a smile and a helping hand. Thank you.",
"Thank you for supporting our child every single day. We noticed, and we're grateful.",
"The classroom wouldn't be the same without you. Thank you for everything.",
"Thank you for the patience, the encouragement and the spare pencils.",
"You helped our child feel safe and settled at school. We can't thank you enough."]),
("Funny thank you messages for teachers",[
"Thank you for teaching my child. I know it wasn't always easy. I live with them.",
"You deserve a medal, a holiday and a very large coffee. Thank you!",
"Thank you for not giving up on us, even during the noisy weeks.",
"Here's to you: you survived another year of us. Thank you!",
"Thanks for being the teacher who made Mondays bearable."]),
],"""
## What can I give a teacher with the card?

A heartfelt note is often the part that gets kept. If your class is collecting for a group gift, a gift card or a book for the classroom library is usually welcome. Check your school's policy on gifts first.

For holiday cards, see our [Christmas messages for teachers](/christmas-messages-for-teachers/). You might also like our [congratulations messages](/congratulations-messages/) and [retirement wishes](/retirement-wishes/).
""")
