"""Dec 2026 content push for thechristmas.click: new pages and expansions. Run once; merges into content JSON."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

NEW_LISTS = {
"christmas-eve-wishes": {
 "section": "wishes", "nav": "Christmas Eve",
 "title": "Christmas Eve Wishes 2026: 45 Messages for 24 December",
 "meta": "Christmas Eve wishes and messages for Thursday 24 December 2026: warm texts for family, cosy lines for friends, sweet notes for partners and short captions.",
 "h1": "Christmas Eve Wishes and Messages",
 "intro": "<p>Christmas Eve falls on <strong>Thursday 24 December 2026</strong>. It's the night of last-minute wrapping, carols, church services and phone calls to the people you can't be with tomorrow.</p><p>These Christmas Eve wishes are written for that in-between evening: quieter than Christmas Day, full of anticipation. Copy one as it is, or add a detail only the two of you would know.</p>",
 "groups": [
  {"heading": "Warm Christmas Eve wishes for family", "items": [
   "Happy Christmas Eve! The tree is lit, the house smells like cinnamon, and the best part is that we get to share it together.",
   "Wishing my family a calm, cosy Christmas Eve. Tomorrow is for presents; tonight is for us.",
   "Happy Christmas Eve to the people who make every December feel like home.",
   "May tonight be full of good food, old stories and the kind of laughter that wakes the neighbours. Happy Christmas Eve.",
   "Christmas Eve with you is my favourite night of the whole year. Thank you for keeping our traditions alive.",
   "Sending love on Christmas Eve. Save me a seat at the table and a slice of whatever's left.",
   "Happy Christmas Eve, family. However far apart we are tonight, we're under the same December sky.",
   "Here's to midnight carols, half-wrapped presents and a house full of people I love. Happy Christmas Eve."]},
  {"heading": "Christmas Eve messages for friends", "items": [
   "Happy Christmas Eve! Hope you've finished your wrapping, or at least found the tape.",
   "Wishing you a Christmas Eve full of mulled wine, cheesy films and zero emails.",
   "Tonight's plan: pyjamas, snacks, Home Alone. Happy Christmas Eve, my friend.",
   "Happy Christmas Eve to the friend who makes every year brighter. Can't wait to catch up after the holidays.",
   "May your Christmas Eve be peaceful, your stockings be full and your relatives be in a good mood.",
   "It's officially Christmas Eve, which means it's officially too late to diet. Enjoy every bite.",
   "Merry Christmas Eve! Thank you for being the kind of friend who feels like family.",
   "Raising a glass to you tonight. Happy Christmas Eve, and here's to a brilliant Christmas tomorrow."]},
  {"heading": "Romantic Christmas Eve wishes for your partner", "items": [
   "Happy Christmas Eve, my love. The only thing I want under the tree is more time with you.",
   "Every Christmas Eve with you feels like the start of something magical. I love you.",
   "Tonight I'm grateful for twinkling lights, warm socks and you, mostly you.",
   "Happy Christmas Eve to the person I'd happily wrap presents with until 2am.",
   "If you're reading this far from me tonight, know I'm counting the hours until I'm home. Happy Christmas Eve.",
   "Christmas Eve, a fire, a blanket and you. That's the whole wish list.",
   "Merry Christmas Eve, sweetheart. You're the best gift I've ever been given."]},
  {"heading": "Faith-filled Christmas Eve messages", "items": [
   "On this holy night, may the peace of Christ fill your home and your heart. Blessed Christmas Eve.",
   "Wishing you a Christmas Eve full of wonder as we remember the birth of Jesus.",
   "May the light of the first Christmas shine on you and your family tonight.",
   "Silent night, holy night. Praying that tonight brings you rest and real peace.",
   "As we gather for midnight Mass and candlelit carols, may God bless you and everyone you love.",
   "Blessed Christmas Eve. May the hope of Bethlehem stay with you all year."]},
  {"heading": "Short Christmas Eve texts and captions", "items": [
   "Happy Christmas Eve! ✨",
   "One more sleep.",
   "Cosy, calm and Christmas Eve ready.",
   "Twas the night before Christmas. Love to you all.",
   "Wishing you a magical Christmas Eve.",
   "Lights on, phones off, Christmas Eve mode.",
   "Merry Christmas Eve from our house to yours.",
   "Tonight we wait. Tomorrow we celebrate."]}
 ],
 "how": {"h2": "How to write a Christmas Eve message", "html": "<p>Christmas Eve messages work best when they feel immediate. Mention <em>tonight</em>: what you're doing, who's around the table, the film that's on. That small detail makes a text feel written for one person rather than forwarded to fifty.</p><ul><li><strong>For family far away:</strong> name the tradition you miss (the midnight service, the same pudding every year).</li><li><strong>For friends:</strong> keep it light and send it early in the evening, before everyone gets busy.</li><li><strong>For a partner:</strong> send it even if you're in the same house. A note left on the pillow counts.</li><li><strong>For colleagues and clients:</strong> send your wishes on 23 December or the morning of the 24th, not late at night.</li></ul>"},
 "faqs": [
  {"q": "When is Christmas Eve 2026?", "a": "Christmas Eve 2026 is on Thursday 24 December. Christmas Day follows on Friday 25 December 2026."},
  {"q": "What do you say on Christmas Eve?", "a": "\"Happy Christmas Eve\" or \"Merry Christmas Eve\" are both used. Add a line about tonight, for example \"Hope you're enjoying a cosy evening with the family.\""},
  {"q": "Is it Merry Christmas Eve or Happy Christmas Eve?", "a": "Both are correct. \"Happy Christmas Eve\" is a little more common in the UK and Ireland, while \"Merry Christmas Eve\" is common in the US."},
  {"q": "What time should I send Christmas Eve wishes?", "a": "Late afternoon or early evening on 24 December works well for friends and family. For work contacts, send them on 23 December or the morning of the 24th."}]
},
"christmas-wishes-for-sister": {
 "section": "wishes", "nav": "For Sister",
 "title": "Christmas Wishes for Sister 2026: 40 Sweet and Funny Messages",
 "meta": "Christmas wishes for your sister in 2026: sweet, funny and heartfelt messages for a big sister, little sister or sister far away. Copy or turn into a card.",
 "h1": "Christmas Wishes for Your Sister",
 "intro": "<p>A sister is the one person who remembers every Christmas you've ever had, including the ones you'd rather forget. These Christmas wishes for your sister cover the soppy, the silly and everything in between.</p><p>Pick one that sounds like the two of you, then add a shared memory: the year of the burnt turkey, the matching pyjamas, the present you still fight over.</p>",
 "groups": [
  {"heading": "Sweet Christmas wishes for your sister", "items": [
   "Merry Christmas to my sister, my first friend and my forever partner in crime.",
   "Christmas wouldn't feel like Christmas without you stealing the last mince pie. Love you, sis.",
   "Wishing my wonderful sister a Christmas as warm and generous as she is.",
   "Of all the gifts life has given me, a sister like you is still the best one. Merry Christmas.",
   "Merry Christmas, sis. Thank you for always saving me a seat, a slice and a secret.",
   "May your Christmas be full of the same kindness you give everyone else all year.",
   "You make our family Christmas louder, funnier and better. Merry Christmas, sister.",
   "Here's to another Christmas of matching jumpers we'll pretend to hate. Love you."]},
  {"heading": "Funny Christmas messages for your sister", "items": [
   "Merry Christmas to the sister who still owes me for that thing in 2009. Consider it forgiven. Mostly.",
   "I got you the best gift this year: me, as your sibling. You're welcome.",
   "Merry Christmas! Mum still likes me more, but you're a close second.",
   "Wishing you a Christmas with fewer arguments over the remote than last year. Small goals.",
   "Merry Christmas to my sister, who has my back and also my favourite jumper.",
   "Thanks for being the sister who laughs at my jokes, even the terrible cracker ones.",
   "Merry Christmas, sis. Let's both pretend we didn't regift last year's presents."]},
  {"heading": "Christmas wishes for a big sister", "items": [
   "Merry Christmas to my big sister, who taught me everything from tying laces to surviving family dinners.",
   "Growing up, you were my hero. Now you're my best friend. Merry Christmas, big sis.",
   "Thank you for every time you looked out for me without being asked. Have the happiest Christmas.",
   "Merry Christmas to the big sister who still answers my calls at midnight. I hope this year gives back to you."]},
  {"heading": "Christmas wishes for a little sister", "items": [
   "Merry Christmas to my little sister, who is somehow taller, wiser and cooler than me now.",
   "Watching you grow up has been my favourite present. Merry Christmas, little one.",
   "You'll always be my baby sister, even when you're running the world. Merry Christmas.",
   "Merry Christmas! I promise not to tell the embarrassing story at dinner this year. No guarantees for New Year."]},
  {"heading": "Christmas messages for a sister far away", "items": [
   "Merry Christmas, sis. There's an empty chair at the table this year, and we'll all toast to you.",
   "Miles apart, but still the first person I want to call on Christmas morning.",
   "Sending you the biggest Christmas hug the post will allow. Can't wait to see you in the new year.",
   "Distance can't cancel Christmas. I'll be thinking of you all day, sis.",
   "Merry Christmas to my sister across the miles. Same carols, same jokes, different time zones."]},
  {"heading": "Christmas card messages for a sister", "items": [
   "To my sister: thank you for a year of phone calls, voice notes and saving my sanity. Merry Christmas.",
   "Merry Christmas to you and the whole family. Hope Santa is generous and the kids sleep past 6am.",
   "Wishing you peace, joy and a quiet hour with a cup of tea this Christmas. You deserve it.",
   "Merry Christmas and a happy 2027, sis. Here's to more adventures together."]}
 ],
 "how": {"h2": "What to write in a Christmas card for your sister", "html": "<p>Start with a line from this page, then add one sentence that only applies to her: a moment from this year, something she helped you with, or a plan for next year. Sisters notice when a message could have been sent to anyone, and they notice even more when it couldn't.</p><p>If you're giving a gift too, connect the two: \"I saw this and thought of our trip to Lisbon\" turns a present into a memory.</p>"},
 "faqs": [
  {"q": "What is a short Christmas message for a sister?", "a": "\"Merry Christmas to my first friend and forever partner in crime.\" It's short enough for a text and works in a card too."},
  {"q": "How do I write a heartfelt Christmas message to my sister?", "a": "Thank her for something specific she did this year, mention a shared memory, and tell her you're looking forward to the year ahead together."},
  {"q": "What can I write to a sister I'm not spending Christmas with?", "a": "Acknowledge the distance and make a plan: \"We'll miss you at the table this year. Let's celebrate properly in January.\""}]
},
"christmas-wishes-for-brother": {
 "section": "wishes", "nav": "For Brother",
 "title": "Christmas Wishes for Brother 2026: 35 Funny and Heartfelt Messages",
 "meta": "Christmas wishes for your brother in 2026: funny, heartfelt and short messages for a big brother, little brother or brother far from home.",
 "h1": "Christmas Wishes for Your Brother",
 "intro": "<p>Brothers rarely say the soft stuff out loud, which is exactly why a good Christmas message lands. These Christmas wishes for your brother mix genuine warmth with the kind of teasing he'll expect from you.</p><p>Send one as a text on Christmas morning or write it inside a card. Add a nickname or an inside joke and it's done.</p>",
 "groups": [
  {"heading": "Heartfelt Christmas wishes for your brother", "items": [
   "Merry Christmas to my brother, my first teammate and still my favourite person to argue with.",
   "Wishing you a Christmas as solid and dependable as you are. Love you, bro.",
   "Thanks for having my back every single year. Merry Christmas, brother.",
   "Christmas is better with you at the table. Here's to many more.",
   "Merry Christmas to the brother who makes our family louder and our holidays better.",
   "May this Christmas give you rest, good food and a break from fixing everyone else's problems.",
   "I don't say it enough, so here it is in writing: I'm proud of you. Merry Christmas."]},
  {"heading": "Funny Christmas messages for your brother", "items": [
   "Merry Christmas! Santa called and said you're still on the list. Barely.",
   "Merry Christmas to my brother. Please don't eat all the roast potatoes before I get there.",
   "I got you a great present this year: not telling Mum what really happened to her car in 2015.",
   "Merry Christmas, bro. May your Wi-Fi be strong and your relatives' questions be few.",
   "Wishing you a Christmas full of food, football and someone else doing the washing up.",
   "Merry Christmas to the brother who still thinks he won the board game last year. You didn't.",
   "Have a great Christmas. And yes, I'm still better at Mario Kart."]},
  {"heading": "Christmas wishes for a big brother", "items": [
   "Merry Christmas to my big brother, who taught me how to ride a bike and how to stand up for myself.",
   "You were my first role model and you still are. Have a brilliant Christmas.",
   "Merry Christmas, big bro. Thank you for every time you showed up when it mattered."]},
  {"heading": "Christmas wishes for a little brother", "items": [
   "Merry Christmas to my little brother, who somehow grew up while I wasn't looking.",
   "Wishing my baby brother a Christmas as awesome as he thinks he is.",
   "Merry Christmas, little bro. You'll always be the kid I let win, even now."]},
  {"heading": "Short Christmas texts for your brother", "items": [
   "Merry Christmas, bro. 🎄",
   "Happy Christmas to my favourite brother. (Yes, I know you're my only one.)",
   "Merry Christmas! Save me a plate.",
   "Love you, bro. Have a great Christmas.",
   "Merry Christmas and a happy 2027, brother.",
   "Missing you this Christmas. Call me later."]}
 ],
 "how": {"h2": "Tips for a Christmas message to your brother", "html": "<p>Keep it short. Most brothers would rather get three honest lines than a paragraph. One joke plus one sincere sentence is the classic formula: \"Merry Christmas, you absolute legend. Genuinely glad you're my brother.\"</p><p>If he's spending Christmas with his partner's family, a quick message on the morning of the 25th shows you're thinking of him without pulling him away.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to your brother?", "a": "Combine a light joke with one sincere line, for example: \"Merry Christmas to the brother who still owes me a fiver. Seriously though, I'm proud of you.\""},
  {"q": "What is a short Christmas wish for a brother?", "a": "\"Merry Christmas, bro. Thanks for always having my back.\""},
  {"q": "Can I send a funny Christmas message to my brother?", "a": "Yes. Brothers usually appreciate humour, just pair it with one warm sentence so the message still means something."}]
},
"christmas-wishes-for-grandparents": {
 "section": "wishes", "nav": "For Grandparents",
 "title": "Christmas Wishes for Grandparents 2026: Messages for Grandma and Grandpa",
 "meta": "Christmas wishes for grandparents in 2026: loving messages for grandma and grandpa, card ideas from grandchildren and notes for grandparents far away.",
 "h1": "Christmas Wishes for Grandparents",
 "intro": "<p>Grandparents keep a family's Christmas traditions alive: the recipes, the decorations, the stories told every year. A handwritten card from a grandchild is often the present they keep longest.</p><p>These Christmas wishes for grandma and grandpa are written to be read aloud, printed in large type or copied into a card by young hands.</p>",
 "groups": [
  {"heading": "Christmas wishes for grandma", "items": [
   "Merry Christmas, Grandma. Nobody makes Christmas feel as magical as you do.",
   "Thank you for every recipe, every story and every hug. Merry Christmas to the best grandma in the world.",
   "Merry Christmas, Grandma! Your kitchen will always be my favourite place at Christmas.",
   "Wishing you a Christmas as warm as your hugs and as sweet as your baking.",
   "Grandma, you make every Christmas feel like home. I love you so much.",
   "Merry Christmas to the woman who taught our whole family how to celebrate."]},
  {"heading": "Christmas wishes for grandpa", "items": [
   "Merry Christmas, Grandpa. Thank you for the stories, the jokes and the endless patience.",
   "Wishing my grandpa a peaceful, happy Christmas with everyone he loves.",
   "Merry Christmas, Grandad! Save me a seat next to you at dinner.",
   "To the best grandpa: thank you for teaching me so much. Have a wonderful Christmas.",
   "Merry Christmas, Grandpa. I hope you get the comfiest chair and the biggest slice of pudding."]},
  {"heading": "Christmas wishes for both grandparents", "items": [
   "Merry Christmas, Grandma and Grandpa. You are the heart of our family.",
   "Thank you for all the Christmases you've given us. We hope this one is full of love and rest.",
   "Merry Christmas to the two people who made our family what it is. We love you.",
   "Wishing you both good health, happiness and a house full of grandchildren this Christmas.",
   "Merry Christmas, Nana and Pops. Every tradition we love started with you.",
   "To our wonderful grandparents: thank you for the memories. Here's to many more Christmases together."]},
  {"heading": "Christmas messages for grandparents far away", "items": [
   "We miss you this Christmas, Grandma and Grandpa. We'll call you on Christmas morning.",
   "Sending you all our love across the miles. Merry Christmas, and we'll see you soon.",
   "Even though we can't be together, you'll be in every Christmas tradition we keep this year.",
   "Merry Christmas from all of us. We've saved you a photo of every present opened."]},
  {"heading": "Simple messages from young grandchildren", "items": [
   "Merry Christmas, Grandma! I love you!",
   "Merry Christmas, Grandpa. You're the best!",
   "I drew this card for you. Merry Christmas!",
   "Thank you for my presents. Merry Christmas, love from me.",
   "I can't wait to see you at Christmas!"]}
 ],
 "how": {"h2": "Making a Christmas card for grandparents", "html": "<p>Older relatives often keep cards for years, so it's worth a little extra effort.</p><ul><li><strong>Use large, clear writing</strong> or print the message in a big font.</li><li><strong>Add a photo</strong> of the grandchildren from this year. You can turn any wish on this page into a printable card with our free <a href=\"/games/christmas-card-maker/\">Christmas card maker</a>.</li><li><strong>Let children write their own line</strong>, however wobbly. It matters more than perfect spelling.</li><li><strong>Post early.</strong> If they live abroad, check your postal service's last recommended posting dates.</li></ul>"},
 "faqs": [
  {"q": "What should I write in a Christmas card to my grandparents?", "a": "Thank them for a tradition or memory, tell them you love them, and mention when you'll see or call them next."},
  {"q": "What can a child write in a Christmas card to grandma?", "a": "Short and simple works best: \"Merry Christmas, Grandma! I love you!\" plus a drawing or their name."},
  {"q": "How do I send Christmas wishes to grandparents who live far away?", "a": "Combine a posted card with a video call on Christmas Day. A printed photo of the children opening presents makes a lovely follow-up."}]
},
"christmas-messages-for-employees": {
 "section": "messages", "nav": "For Employees",
 "title": "Christmas Messages for Employees 2026: 35 Thank-You Notes from the Boss",
 "meta": "Christmas messages for employees in 2026: professional, warm and short thank-you notes from managers and business owners, plus a template for a team email.",
 "h1": "Christmas Messages for Employees",
 "intro": "<p>A short, sincere Christmas message from a manager can mean more to a team than the party itself. The best ones thank people for something real from this year and wish them a proper rest.</p><p>These Christmas messages for employees work for cards, team emails, Slack posts and notes with a bonus. Most are inclusive and work for staff who don't celebrate Christmas.</p>",
 "groups": [
  {"heading": "Warm Christmas messages for your team", "items": [
   "Merry Christmas to the best team I've ever worked with. Thank you for everything you gave this year.",
   "This year was only possible because of you. Wishing you and your families a restful, happy Christmas.",
   "Thank you for your hard work, patience and good humour in 2026. Enjoy every minute of the break.",
   "Merry Christmas! Please switch off, rest properly and come back in January ready for a great year.",
   "You made this year a success. Wishing you a joyful Christmas and a healthy, happy 2027.",
   "To the people who make this place what it is: thank you. Have a wonderful Christmas.",
   "Merry Christmas and thank you for the late nights, the early mornings and the brilliant ideas."]},
  {"heading": "Professional Christmas messages for staff", "items": [
   "On behalf of the leadership team, thank you for your dedication this year. Wishing you a merry Christmas and a prosperous New Year.",
   "Season's greetings and sincere thanks for your contribution in 2026. We look forward to working with you in 2027.",
   "Wishing you and your loved ones a peaceful holiday season. Thank you for being part of our team.",
   "Your commitment this year has not gone unnoticed. Merry Christmas and best wishes for the year ahead.",
   "Thank you for another year of excellent work. May the festive season bring you rest and happiness."]},
  {"heading": "Inclusive holiday messages for employees", "items": [
   "Happy holidays! Thank you for everything you've done this year. Enjoy a well-earned break.",
   "Wishing you a restful holiday season, whatever and however you celebrate.",
   "Thank you for a fantastic year. Warm wishes to you and your family for the holidays and the new year.",
   "Season's greetings! We're grateful for your work and hope the break brings you joy and rest.",
   "However you spend the holidays, we hope they're peaceful. Thank you for a great 2026."]},
  {"heading": "Short Christmas card messages for employees", "items": [
   "Thank you for a great year. Merry Christmas!",
   "Merry Christmas and thank you for all your hard work.",
   "Grateful to have you on the team. Happy holidays!",
   "Rest well, you've earned it. Merry Christmas.",
   "Wishing you a merry Christmas and a happy New Year.",
   "Thank you for making 2026 a success."]},
  {"heading": "Messages to include with a Christmas bonus or gift", "items": [
   "A small thank-you for a big year. Merry Christmas.",
   "Please accept this with our gratitude for everything you did this year. Enjoy the holidays.",
   "This doesn't cover how much you've contributed, but we hope it helps make Christmas a little brighter.",
   "Thank you for going above and beyond. Treat yourself this Christmas."]}
 ],
 "how": {"h2": "How to write a Christmas message to employees", "html": "<p>Generic messages feel like admin. Personal ones feel like leadership. A few rules:</p><ol><li><strong>Name one achievement.</strong> A launch, a hard quarter, a client won. One sentence is enough.</li><li><strong>Thank people, not \"resources\".</strong> Say \"you\" and \"the team\", not \"stakeholders\".</li><li><strong>Tell them to switch off.</strong> If you mean it, say no one is expected to check email over the break.</li><li><strong>Be inclusive in team-wide notes.</strong> \"Happy holidays\" or \"season's greetings\" covers everyone; save \"Merry Christmas\" for people you know celebrate it.</li><li><strong>Sign it yourself.</strong> A handwritten signature beats a printed one every time.</li></ol><p><strong>Team email template:</strong> \"Hi everyone, as we close the year I want to say thank you. [One achievement]. None of that happens without you. The office closes on [date] and reopens on [date]. Please rest and enjoy time with the people you love. Merry Christmas and happy holidays, [Name].\"</p>"},
 "faqs": [
  {"q": "What should a boss write in a Christmas card to employees?", "a": "Thank them for a specific contribution this year, wish them a restful break and sign it personally. Two or three sentences is plenty."},
  {"q": "Should I say Merry Christmas or Happy Holidays to employees?", "a": "For team-wide messages, \"Happy holidays\" or \"Season's greetings\" is the safer, inclusive choice. Use \"Merry Christmas\" for people you know celebrate it."},
  {"q": "When should I send Christmas messages to staff?", "a": "In the last working week before the break, ideally before the office party or the final day, so people read it at work rather than on holiday."}]
}
}

NEW_ARTICLES = {
"what-to-write-in-a-christmas-card": {
 "nav": "What to Write",
 "title": "What to Write in a Christmas Card: 2026 Guide with Examples",
 "meta": "What to write in a Christmas card for family, friends, a partner, colleagues, clients and people you barely know, with examples, sign-offs and etiquette.",
 "h1": "What to Write in a Christmas Card",
 "intro": "<p>The short answer: open with a greeting, add one personal line, and close with a warm sign-off. That's it. Three lines beat a paragraph of clichés.</p><p>Below are examples for every kind of person on your list, plus sign-offs and a few etiquette questions people search every December.</p>",
 "sections": [
  {"h2": "The simple three-line formula", "html": "<ol><li><strong>Greeting:</strong> \"Merry Christmas\", \"Happy Christmas\" or \"Season's greetings\".</li><li><strong>Personal line:</strong> something from this year or something you're looking forward to. \"Loved seeing the kids at the summer barbecue\" or \"Hope 2027 brings the new house!\"</li><li><strong>Sign-off:</strong> \"With love\", \"Warmest wishes\", \"All the best\".</li></ol><p>Example: <em>\"Merry Christmas, Sam! Thanks for all the Sunday walks this year, they kept me sane. Love, Priya.\"</em></p>"},
  {"h2": "For family", "html": "<p>Family cards can be warm and specific. Mention a moment from this year or a tradition you share.</p><ul><li>\"Merry Christmas, Mum and Dad. Thank you for always making home feel like home. Can't wait for your roast.\"</li><li>\"Happy Christmas to the whole gang! Hope Santa is kind and the kids sleep past six.\"</li></ul><p>More ideas: <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a>, <a href=\"/christmas-wishes-for-mom/\">for mum</a>, <a href=\"/christmas-wishes-for-dad/\">for dad</a>, <a href=\"/christmas-wishes-for-sister/\">for your sister</a>, <a href=\"/christmas-wishes-for-grandparents/\">for grandparents</a>.</p>"},
  {"h2": "For friends", "html": "<ul><li>\"Merry Christmas! Here's to more mulled wine and terrible karaoke in 2027.\"</li><li>\"Happy Christmas to one of my favourite people. Let's not leave it so long next year.\"</li></ul><p>See <a href=\"/christmas-wishes-for-friends/\">Christmas wishes for friends</a> and <a href=\"/funny-christmas-wishes/\">funny Christmas wishes</a>.</p>"},
  {"h2": "For a partner", "html": "<p>This is the one card where longer is welcome. Write about a moment from this year, what you love about them, and something you're looking forward to together.</p><p>See <a href=\"/christmas-wishes-for-wife/\">for your wife</a>, <a href=\"/christmas-wishes-for-husband/\">for your husband</a>, <a href=\"/christmas-wishes-for-girlfriend/\">for your girlfriend</a> and <a href=\"/christmas-wishes-for-boyfriend/\">for your boyfriend</a>.</p>"},
  {"h2": "For colleagues, your boss and clients", "html": "<p>Keep it friendly, brief and inclusive.</p><ul><li><strong>Colleague:</strong> \"Merry Christmas! Thanks for all the help this year, especially in March. Enjoy the break.\"</li><li><strong>Boss:</strong> \"Wishing you a restful Christmas. Thank you for your support this year.\"</li><li><strong>Client:</strong> \"Season's greetings and thank you for working with us in 2026. We look forward to 2027.\"</li></ul><p>More: <a href=\"/christmas-wishes-for-coworkers/\">for coworkers</a>, <a href=\"/christmas-wishes-for-boss/\">for your boss</a>, <a href=\"/christmas-wishes-for-clients/\">for clients</a>, <a href=\"/christmas-messages-for-employees/\">for employees</a>.</p>"},
  {"h2": "For neighbours and people you don't know well", "html": "<ul><li>\"Merry Christmas from number 12! Wishing you a lovely holiday.\"</li><li>\"Season's greetings and best wishes for the new year.\"</li></ul><p>For the postman, bin crew, teachers or carers, a simple thank-you works: \"Thank you for everything you do. Merry Christmas.\" See <a href=\"/christmas-wishes-for-teachers/\">Christmas messages for teachers</a>.</p>"},
  {"h2": "Christmas card sign-offs", "html": "<table><tr><th>Who it's for</th><th>Sign-off</th></tr><tr><td>Partner, close family</td><td>All my love · Love always · Lots of love</td></tr><tr><td>Friends</td><td>Love · Big hugs · Cheers</td></tr><tr><td>Colleagues</td><td>Warm wishes · Best wishes · All the best</td></tr><tr><td>Clients, formal</td><td>Kind regards · With best wishes for the season</td></tr><tr><td>Religious</td><td>God bless · Blessings this Christmas</td></tr></table>"},
  {"h2": "Etiquette questions", "html": "<p><strong>Merry Christmas or Happy Christmas?</strong> Both are correct. \"Happy Christmas\" is common in the UK and Ireland; \"Merry Christmas\" is standard in the US.</p><p><strong>How do I sign a card from a couple or family?</strong> List names in any order, or use \"Love from the Patel family\". Children can add their own names.</p><p><strong>Is \"Xmas\" rude?</strong> It isn't wrong (the X comes from the Greek letter chi, the first letter of Christ), but write \"Christmas\" in cards to be safe.</p>"}
 ],
 "faqs": [
  {"q": "What is a nice simple Christmas card message?", "a": "\"Wishing you a happy Christmas and a peaceful New Year, with love.\" Add the person's name and one personal line if you can."},
  {"q": "What do you write in a Christmas card to someone you don't know well?", "a": "Keep it short and kind: \"Merry Christmas and best wishes for the new year.\""},
  {"q": "What should I write in a Christmas card to a coworker?", "a": "Thank them for something specific from the year and wish them a good break: \"Merry Christmas! Thanks for all your help this year. Enjoy the time off.\""},
  {"q": "How long should a Christmas card message be?", "a": "Two to four lines for most people. Partners and close family can get more."}]
},
"christmas-bible-verses": {
 "nav": "Bible Verses",
 "title": "Christmas Bible Verses (KJV): 20 Scriptures About the Birth of Jesus",
 "meta": "Christmas Bible verses from the King James Version about the birth of Jesus, peace, hope and joy, with references, ideal for cards, captions and church readings.",
 "h1": "Christmas Bible Verses",
 "intro": "<p>These are the Christmas Bible verses most often read at carol services and written in cards, grouped by theme. All quotations are from the <strong>King James Version (KJV)</strong>, which is in the public domain, with the book, chapter and verse so you can look them up.</p>",
 "sections": [
  {"h2": "The birth of Jesus", "html": "<blockquote><p>\"For unto you is born this day in the city of David a Saviour, which is Christ the Lord.\"</p><p>Luke 2:11</p></blockquote><blockquote><p>\"And she brought forth her firstborn son, and wrapped him in swaddling clothes, and laid him in a manger; because there was no room for them in the inn.\"</p><p>Luke 2:7</p></blockquote><blockquote><p>\"Behold, a virgin shall be with child, and shall bring forth a son, and they shall call his name Emmanuel, which being interpreted is, God with us.\"</p><p>Matthew 1:23</p></blockquote><blockquote><p>\"And the Word was made flesh, and dwelt among us, (and we beheld his glory, the glory as of the only begotten of the Father,) full of grace and truth.\"</p><p>John 1:14</p></blockquote>"},
  {"h2": "Prophecies of the Messiah", "html": "<blockquote><p>\"For unto us a child is born, unto us a son is given: and the government shall be upon his shoulder: and his name shall be called Wonderful, Counsellor, The mighty God, The everlasting Father, The Prince of Peace.\"</p><p>Isaiah 9:6</p></blockquote><blockquote><p>\"Therefore the Lord himself shall give you a sign; Behold, a virgin shall conceive, and bear a son, and shall call his name Immanuel.\"</p><p>Isaiah 7:14</p></blockquote><blockquote><p>\"But thou, Bethlehem Ephratah, though thou be little among the thousands of Judah, yet out of thee shall he come forth unto me that is to be ruler in Israel.\"</p><p>Micah 5:2</p></blockquote><blockquote><p>\"The people that walked in darkness have seen a great light.\"</p><p>Isaiah 9:2</p></blockquote>"},
  {"h2": "The angels and the shepherds", "html": "<blockquote><p>\"And the angel said unto them, Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people.\"</p><p>Luke 2:10</p></blockquote><blockquote><p>\"Glory to God in the highest, and on earth peace, good will toward men.\"</p><p>Luke 2:14</p></blockquote><blockquote><p>\"And the shepherds returned, glorifying and praising God for all the things that they had heard and seen.\"</p><p>Luke 2:20</p></blockquote>"},
  {"h2": "The wise men", "html": "<blockquote><p>\"Where is he that is born King of the Jews? for we have seen his star in the east, and are come to worship him.\"</p><p>Matthew 2:2</p></blockquote><blockquote><p>\"When they saw the star, they rejoiced with exceeding great joy.\"</p><p>Matthew 2:10</p></blockquote><p>Read the full account in <a href=\"/the-nativity-story/\">the Nativity story</a>.</p>"},
  {"h2": "Verses about God's love and gift", "html": "<blockquote><p>\"For God so loved the world, that he gave his only begotten Son, that whosoever believeth in him should not perish, but have everlasting life.\"</p><p>John 3:16</p></blockquote><blockquote><p>\"Thanks be unto God for his unspeakable gift.\"</p><p>2 Corinthians 9:15</p></blockquote><blockquote><p>\"In this was manifested the love of God toward us, because that God sent his only begotten Son into the world, that we might live through him.\"</p><p>1 John 4:9</p></blockquote>"},
  {"h2": "Short verses for Christmas cards", "html": "<ul><li>\"Glory to God in the highest.\" Luke 2:14</li><li>\"Good tidings of great joy.\" Luke 2:10</li><li>\"God with us.\" Matthew 1:23</li><li>\"The Prince of Peace.\" Isaiah 9:6</li><li>\"Thanks be unto God for his unspeakable gift.\" 2 Corinthians 9:15</li></ul><p>Pair a verse with one of our <a href=\"/religious-christmas-wishes/\">religious Christmas wishes</a> for a complete card message.</p>"}
 ],
 "faqs": [
  {"q": "What is the main Christmas Bible verse?", "a": "Luke 2:11 is the verse most associated with Christmas: \"For unto you is born this day in the city of David a Saviour, which is Christ the Lord.\" (KJV)"},
  {"q": "Where is the Christmas story in the Bible?", "a": "The birth of Jesus is told in Matthew 1:18 to 2:12 and Luke 1:26 to 2:20. Luke includes the shepherds and angels; Matthew includes the wise men."},
  {"q": "What Bible verse is good for a Christmas card?", "a": "Short verses work best in cards, such as Luke 2:14, \"Glory to God in the highest, and on earth peace, good will toward men.\""},
  {"q": "Which translation are these verses from?", "a": "All verses on this page are quoted from the King James Version (KJV), which is in the public domain."}]
},
"merry-christmas-in-different-languages": {
 "nav": "In Other Languages",
 "title": "Merry Christmas in Different Languages: 30 Ways to Say It",
 "meta": "How to say Merry Christmas in 30 languages, from Spanish and French to Arabic, Hindi, Japanese and Tagalog, with pronunciation tips for greetings and cards.",
 "h1": "How to Say Merry Christmas in Different Languages",
 "intro": "<p>Want to greet a colleague, neighbour or friend in their own language this Christmas? Here's how to say Merry Christmas in 30 languages, with a simple pronunciation guide for the trickier ones.</p>",
 "sections": [
  {"h2": "European languages", "html": "<table><tr><th>Language</th><th>Merry Christmas</th><th>Say it like</th></tr><tr><td>Spanish</td><td>Feliz Navidad</td><td>feh-LEES nah-vee-DAHD</td></tr><tr><td>French</td><td>Joyeux Noël</td><td>zhwah-YUH no-EL</td></tr><tr><td>German</td><td>Frohe Weihnachten</td><td>FROH-uh VY-nahkh-ten</td></tr><tr><td>Italian</td><td>Buon Natale</td><td>bwon nah-TAH-leh</td></tr><tr><td>Portuguese</td><td>Feliz Natal</td><td>feh-LEEZ nah-TAHL</td></tr><tr><td>Dutch</td><td>Vrolijk kerstfeest</td><td>VROH-luk KAIRST-fayst</td></tr><tr><td>Polish</td><td>Wesołych Świąt</td><td>veh-SOH-wikh SHVYONT</td></tr><tr><td>Swedish</td><td>God jul</td><td>good yool</td></tr><tr><td>Norwegian</td><td>God jul</td><td>good yool</td></tr><tr><td>Danish</td><td>Glædelig jul</td><td>GLEH-the-lee yool</td></tr><tr><td>Finnish</td><td>Hyvää joulua</td><td>HUE-vaa YOH-loo-ah</td></tr><tr><td>Greek</td><td>Kala Christougenna (Καλά Χριστούγεννα)</td><td>kah-LAH khree-STOO-yeh-nah</td></tr><tr><td>Russian</td><td>S Rozhdestvom (С Рождеством)</td><td>s rahzh-dest-VOM</td></tr><tr><td>Irish</td><td>Nollaig Shona Duit</td><td>NUL-ig HUN-a ditch</td></tr><tr><td>Welsh</td><td>Nadolig Llawen</td><td>na-DOL-ig HLAH-wen</td></tr><tr><td>Turkish</td><td>Mutlu Noeller</td><td>moot-LOO no-el-LER</td></tr></table>"},
  {"h2": "Asian and Middle Eastern languages", "html": "<table><tr><th>Language</th><th>Merry Christmas</th><th>Say it like</th></tr><tr><td>Mandarin Chinese</td><td>Shèngdàn kuàilè (圣诞快乐)</td><td>shung-dahn kwai-luh</td></tr><tr><td>Japanese</td><td>Merī Kurisumasu (メリークリスマス)</td><td>meh-ree koo-ree-soo-mah-soo</td></tr><tr><td>Korean</td><td>Meri Keuriseumaseu (메리 크리스마스)</td><td>meh-ree keu-ree-seu-mah-seu</td></tr><tr><td>Hindi</td><td>Christmas ki shubhkamnayein (क्रिसमस की शुभकामनाएं)</td><td>krismas kee shubh-kaam-nah-yen</td></tr><tr><td>Tagalog (Filipino)</td><td>Maligayang Pasko</td><td>mah-lee-GAH-yang PAHS-koh</td></tr><tr><td>Arabic</td><td>Eid Milad Majid (عيد ميلاد مجيد)</td><td>eed mee-LAD mah-JEED</td></tr><tr><td>Hebrew</td><td>Chag Molad Sameach (חג מולד שמח)</td><td>khag mo-LAD sah-MEH-akh</td></tr><tr><td>Vietnamese</td><td>Giáng sinh vui vẻ</td><td>yahng sing voo-ee veh</td></tr><tr><td>Indonesian</td><td>Selamat Natal</td><td>seh-LAH-mat NAH-tal</td></tr></table>"},
  {"h2": "Other languages", "html": "<table><tr><th>Language</th><th>Merry Christmas</th></tr><tr><td>Hawaiian</td><td>Mele Kalikimaka</td></tr><tr><td>Swahili</td><td>Krismasi Njema</td></tr><tr><td>Afrikaans</td><td>Geseënde Kersfees</td></tr><tr><td>Latin</td><td>Felix Dies Nativitatis</td></tr><tr><td>Esperanto</td><td>Feliĉan Kristnaskon</td></tr></table>"},
  {"h2": "Using these greetings", "html": "<p>A greeting in someone's own language is a lovely gesture in a card or message, especially for colleagues and friends who live far from home. Pair it with an English line so the meaning is clear, for example: <em>\"Feliz Navidad, Carlos! Wishing you and your family a wonderful Christmas.\"</em></p><p>Find full messages to go with it in our <a href=\"/merry-christmas-wishes/\">Merry Christmas wishes</a> and see how different countries celebrate in <a href=\"/christmas-traditions-around-the-world/\">Christmas traditions around the world</a>.</p>"}
 ],
 "faqs": [
  {"q": "How do you say Merry Christmas in Spanish?", "a": "Feliz Navidad, pronounced feh-LEES nah-vee-DAHD."},
  {"q": "How do you say Merry Christmas in French?", "a": "Joyeux Noël, pronounced zhwah-YUH no-EL."},
  {"q": "How do you say Merry Christmas in German?", "a": "Frohe Weihnachten, pronounced FROH-uh VY-nahkh-ten."},
  {"q": "How do you say Merry Christmas in Hawaiian?", "a": "Mele Kalikimaka, made famous by the 1949 song of the same name."}]
}
}

# Expansions to pages that already had Google impressions or are top searches
EXPAND = {
"christmas-wishes-for-girlfriend": {
 "groups": [
  {"heading": "Christmas card messages for your girlfriend", "items": [
   "To my girlfriend: you make every December brighter. Merry Christmas, and thank you for this year.",
   "Merry Christmas, beautiful. This card can't hold everything I feel, so I'll tell you the rest in person.",
   "Our first Christmas together and already my favourite. Merry Christmas, my love.",
   "Merry Christmas to the girl who makes ordinary days feel like holidays.",
   "I didn't know what to write, so here's the truth: I'm so lucky it's you. Merry Christmas.",
   "This Christmas I'm grateful for coffee, fairy lights and you. Mostly you."]},
  {"heading": "Love messages for your girlfriend at Christmas", "items": [
   "All I want for Christmas is to keep making memories with you.",
   "You're the best part of my year and the first thing I'm grateful for this Christmas.",
   "Merry Christmas to the person who turned my 2026 into the best year yet.",
   "If kisses were snowflakes, I'd send you a blizzard. Merry Christmas, babe.",
   "Wherever you are this Christmas, you're the first person I'm thinking of."]}],
 "how": {"h2": "What to write in a Christmas card for your girlfriend", "html": "<p>Three ingredients make a Christmas card message for your girlfriend feel personal: <strong>a memory from this year</strong> (a trip, a joke, the night you met her friends), <strong>what you love about her</strong> in plain words, and <strong>something you're looking forward to</strong> in 2027.</p><p>Example: <em>\"Merry Christmas, Anna. This year I loved the road trip, your awful singing and every lazy Sunday. Next year: Paris, finally. Love you.\"</em></p><p>If it's your first Christmas together, keep it warm but not overwhelming. If you've been together for years, the specific details matter even more.</p>"},
 "faqs": [{"q": "What do I write in a Christmas card to my girlfriend?", "a": "Mention a favourite memory from this year, tell her what you love about her, and name something you're excited to do together in 2027."},
          {"q": "What is a cute Christmas message for a girlfriend?", "a": "\"All I want for Christmas is to keep making memories with you.\" It's short, sweet and works as a text or in a card."}]
},
"christmas-wishes-for-wife": {
 "groups": [
  {"heading": "Christmas card messages for your wife", "items": [
   "To my wife: you make our house a home and every Christmas a memory. I love you.",
   "Merry Christmas to the woman who remembers every present, every tradition and every person. Thank you for all of it.",
   "Another Christmas with you, and I still can't believe my luck. Merry Christmas, my love.",
   "Merry Christmas to my wife, my best friend and the best decision I ever made.",
   "You give so much at Christmas. This year I hope you get to sit down, put your feet up and be looked after."]},
  {"heading": "Short Christmas texts for your wife", "items": [
   "Merry Christmas, my love. ❤️",
   "You're my favourite gift, every year.",
   "Merry Christmas to the love of my life.",
   "Still choosing you. Merry Christmas.",
   "Christmas with you is the best tradition we have."]}],
 "how": {"h2": "Making your Christmas message to your wife count", "html": "<p>Most wives do a large share of the invisible work of Christmas: the lists, the cards, the presents for everyone else's family. The most romantic thing you can write is to notice it. Name one thing she did this year, thank her for it, and promise one thing in return, even if it's just doing all the washing up on Boxing Day.</p>"}
},
"christmas-wishes-for-husband": {
 "groups": [
  {"heading": "Christmas card messages for your husband", "items": [
   "To my husband: thank you for another year of laughter, patience and terrible dad jokes. Merry Christmas.",
   "Merry Christmas to the man who makes every year better than the last.",
   "You're my favourite person to spend Christmas with, and every other day too. I love you.",
   "Merry Christmas, darling. Thank you for building this life with me.",
   "Here's to our Christmas traditions, old and new. Love you always."]},
  {"heading": "Short Christmas texts for your husband", "items": [
   "Merry Christmas, handsome.",
   "Best present? You. Every year.",
   "Merry Christmas to my favourite human.",
   "Love you more than Christmas pudding. And that's a lot.",
   "Merry Christmas, my love. Here's to us."]}]
},
"christmas-wishes-for-boss": {
 "groups": [
  {"heading": "Christmas card messages for your boss", "items": [
   "Thank you for your guidance and support this year. Wishing you a merry Christmas and a restful break.",
   "Merry Christmas! It's been a pleasure working for you in 2026. Enjoy the holidays with your family.",
   "Wishing you a peaceful Christmas and a successful New Year. Thank you for being such a supportive manager.",
   "Season's greetings and thank you for everything you've taught me this year.",
   "Merry Christmas. I hope the break gives you the rest you've definitely earned."]}],
 "how": {"h2": "Christmas message etiquette for your boss", "html": "<p>Keep it brief, positive and professional. Thank them for something concrete (support on a project, flexibility, mentoring) and wish them a good break. Avoid jokes about workload or pay, and if you're unsure whether they celebrate Christmas, \"Season's greetings\" or \"Happy holidays\" works for everyone.</p>"}
}
}

def merge():
    lp = os.path.join(ROOT, "content", "christmas-lists.json"); ap = os.path.join(ROOT, "content", "christmas-articles.json")
    L = json.load(open(lp, encoding="utf-8")); A = json.load(open(ap, encoding="utf-8"))
    for s, d in NEW_LISTS.items(): L["lists"][s] = d
    for s, d in NEW_ARTICLES.items(): A["articles"][s] = d
    for s, e in EXPAND.items():
        d = L["lists"][s]
        have = {g["heading"] for g in d["groups"]}
        d["groups"] += [g for g in e.get("groups", []) if g["heading"] not in have]
        if e.get("how"): d["how"] = e["how"]
        qs = {f["q"] for f in d.get("faqs", [])}
        d["faqs"] = d.get("faqs", []) + [f for f in e.get("faqs", []) if f["q"] not in qs]
    json.dump(L, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(A, open(ap, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    merge(); print("christmas merged")
