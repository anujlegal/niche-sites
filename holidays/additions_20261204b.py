"""4 Dec 2026 scheduled run (second batch of the day): 3 new pages per site plus one expanded page per site.
All messages and prayers are original writing; no dates, figures or scripture quoted. Run once; merges into content JSON."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

def n_items(d): return sum(len(g["items"]) for g in d["groups"])

# ---------------------------------------------------------------- CHRISTMAS
XMAS_LISTS = {
"christmas-wishes-for-aunt-and-uncle": {
 "section": "wishes", "nav": "Aunt and Uncle",
 "title": "Christmas Wishes for Aunt and Uncle 2026: {n} Messages",
 "meta": "Christmas wishes for your aunt and uncle in 2026: warm, funny and grateful messages for a favourite aunt, a fun uncle or both together. Copy into a card or text.",
 "h1": "Christmas Wishes for Your Aunt and Uncle",
 "intro": "<p>The best Christmas wishes for an aunt and uncle thank them for being the grown-ups who were always on your side: the extra presents, the sleepovers, the advice you couldn't take from your parents. Below are messages for an aunt, an uncle, or both of them in one card.</p><p>Choose one that fits, then add a memory: a holiday, a game you always played, a recipe you still ask for. For more card wording, see <a href=\"/christmas-card-messages/\">Christmas card messages</a>.</p>",
 "groups": [
  {"heading": "Christmas wishes for your aunt", "items": [
   "Merry Christmas, Auntie. Thank you for being part parent, part best friend and all heart.",
   "Every family needs an aunt like you, and I'm so glad ours got the best one. Merry Christmas.",
   "Merry Christmas to the aunt who always had biscuits in the tin and time to listen.",
   "Thank you for every pep talk, every secret kept and every Christmas you made special. Love you, Auntie.",
   "Wishing my favourite aunt a Christmas full of rest, laughter and someone else doing the washing up.",
   "You taught me that a cup of tea fixes most things and a good chat fixes the rest. Merry Christmas.",
   "Merry Christmas, Auntie. I hope this year you're spoiled as much as you've always spoiled us.",
   "Some of my happiest childhood Christmases were at your house. Thank you for every one of them."]},
  {"heading": "Christmas wishes for your uncle", "items": [
   "Merry Christmas, Uncle. Thanks for the terrible jokes, the brilliant advice and always being there.",
   "Wishing the coolest uncle in the family a relaxed, happy Christmas.",
   "Merry Christmas to the uncle who taught me to ride a bike, kick a ball and laugh at myself.",
   "Thank you for being someone I've always looked up to. Have a wonderful Christmas, Uncle.",
   "Merry Christmas! Save me a seat next to you at dinner. It's where all the best stories are.",
   "Uncle, you've always made Christmas louder and better. Wishing you a great one this year.",
   "Merry Christmas to my uncle, my unofficial life coach and the best present-wrapper in the family (said nobody).",
   "Hope your Christmas is full of good food, good company and at least one win at cards."]},
  {"heading": "Christmas wishes for an aunt and uncle together", "items": [
   "Merry Christmas to my favourite aunt and uncle. Your home has always felt like a second one to me.",
   "Wishing you both a peaceful, happy Christmas and a healthy year ahead.",
   "Thank you for all the love, lifts and long conversations this year. Merry Christmas, Auntie and Uncle.",
   "Christmas wouldn't be the same without you two at the table. Merry Christmas.",
   "Merry Christmas to the aunt and uncle who never missed a birthday, a school play or a chance to cheer us on.",
   "Sending love and festive cheer to you both. I hope Santa is generous at your house this year.",
   "You two make our family gatherings warmer and much funnier. Merry Christmas.",
   "Wishing you both a Christmas as kind and generous as you've always been to me."]},
  {"heading": "Funny Christmas messages for your aunt and uncle", "items": [
   "Merry Christmas! Thank you for always telling my parents I was the well-behaved one.",
   "To my aunt and uncle: thank you for being the fun relatives. My parents send their apologies for being the strict ones.",
   "Merry Christmas, Uncle. I promise to laugh at your cracker jokes again this year. Probably.",
   "Auntie, this card comes with a request: the recipe for your roast potatoes. I'm asking nicely.",
   "Merry Christmas to my aunt and uncle, who still think I'm twelve and still slip me chocolate. Never change.",
   "Wishing you a Christmas where nobody asks you to fix the Wi-Fi.",
   "Merry Christmas! You're my favourite aunt and uncle. Please don't show this card to the others."]},
  {"heading": "Christmas messages from nieces and nephews", "items": [
   "Merry Christmas from your favourite niece. I'm just assuming that's me.",
   "Merry Christmas from your favourite nephew. Thank you for all the brilliant presents over the years.",
   "Love you lots, Auntie and Uncle. Can we play board games again on Boxing Day?",
   "Thank you for being the best aunt and uncle a kid could ask for. Merry Christmas!",
   "Merry Christmas! You're the reason I believe Christmas is the best time of year.",
   "I can't wait to see you at Christmas. Please bring the dog."]},
  {"heading": "Short Christmas wishes for aunt and uncle", "items": [
   "Merry Christmas, Auntie. Love you lots.",
   "Merry Christmas, Uncle. Have a great one.",
   "Wishing you both a happy, cosy Christmas.",
   "Merry Christmas to my favourite aunt and uncle.",
   "Love and festive hugs to you both.",
   "Merry Christmas and thank you for everything.",
   "Happy Christmas, see you soon!"]}
 ],
 "how": {"h2": "How to write a Christmas message to your aunt and uncle", "html": "<p>Aunts and uncles often play a quiet but important role, and they rarely hear how much it meant. A Christmas card is the perfect moment to tell them.</p><ul><li><strong>Name a memory:</strong> a holiday, a recipe, a game or a piece of advice that stayed with you.</li><li><strong>Address both if they're a couple:</strong> \"Auntie Sue and Uncle Tom\" feels warmer than a card that only names one of them.</li><li><strong>Match the relationship:</strong> a fun uncle will enjoy a joke; a quieter aunt may prefer something heartfelt.</li><li><strong>For young children:</strong> let them write a line or draw a picture. Aunts and uncles keep those for years.</li></ul><p>Writing for the rest of the family too? See <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a> and <a href=\"/christmas-wishes-for-grandparents/\">Christmas wishes for grandparents</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to your aunt and uncle?", "a": "Wish them a merry Christmas, thank them for one specific thing they've done for you, and say you're looking forward to seeing them. For example: \"Merry Christmas, Auntie and Uncle. Thank you for always making me feel at home. See you on Boxing Day.\""},
  {"q": "How do you address a Christmas card to an aunt and uncle?", "a": "Use the names you call them, such as \"Dear Auntie Jo and Uncle Mark\". If they have children, you can add \"and family\" or name your cousins too."},
  {"q": "What is a short Christmas message for an aunt?", "a": "\"Merry Christmas, Auntie. Thank you for everything, love you lots.\" Short messages work well on gift tags and texts."},
  {"q": "What can a child write to an aunt and uncle at Christmas?", "a": "Something simple and personal works best, like \"Merry Christmas! Thank you for my present. I love you\" or a line about something fun they did together."}]
},
"christmas-wishes-for-in-laws": {
 "section": "wishes", "nav": "For In-Laws",
 "title": "Christmas Wishes for In-Laws 2026: {n} Warm Messages",
 "meta": "Christmas wishes for your in-laws in 2026: warm, polite and funny messages for your mother-in-law, father-in-law, sister-in-law and brother-in-law. Copy into a card.",
 "h1": "Christmas Wishes for Your In-Laws",
 "intro": "<p>A good Christmas message for your in-laws is warm, sincere and a little bit grateful: thank them for welcoming you, for raising the person you love, and for the family Christmases you now share. Below are wishes for a mother-in-law, father-in-law, both together, and your partner's siblings.</p><p>If you're still getting to know them, the polite and simple wishes are a safe start. If you're close, add a shared joke. For general card wording, see <a href=\"/what-to-write-in-a-christmas-card/\">what to write in a Christmas card</a>.</p>",
 "groups": [
  {"heading": "Christmas wishes for your mother-in-law", "items": [
   "Merry Christmas to my wonderful mother-in-law. Thank you for welcoming me into your family with open arms.",
   "Thank you for raising the person I love most. Wishing you a joyful, restful Christmas.",
   "Merry Christmas! I didn't just gain a partner, I gained a second mum, and I'm so grateful.",
   "Wishing you a Christmas as warm and generous as your kitchen always is.",
   "Merry Christmas to the woman who makes every family gathering feel like home.",
   "Thank you for your kindness, your advice and your famous Christmas pudding. Merry Christmas.",
   "I hope this Christmas brings you as much happiness as you bring our family.",
   "Merry Christmas, and thank you for always making me feel like one of your own."]},
  {"heading": "Christmas wishes for your father-in-law", "items": [
   "Merry Christmas to a father-in-law who's become a true friend. Have a brilliant day.",
   "Thank you for welcoming me into the family and for all your support this year. Merry Christmas.",
   "Wishing you a relaxing Christmas with plenty of good food and even better company.",
   "Merry Christmas! Thank you for the advice, the help with the car and the endless supply of dad jokes.",
   "I can see where my partner gets their kindness from. Merry Christmas, and thank you.",
   "Wishing you good health and lots of happiness this Christmas and in the year ahead.",
   "Merry Christmas to the best carver of turkeys and teller of stories in the family."]},
  {"heading": "Christmas wishes for both in-laws", "items": [
   "Merry Christmas to my lovely in-laws. Thank you for making me part of your family.",
   "Wishing you both a peaceful, happy Christmas surrounded by the people you love.",
   "Thank you for every Sunday lunch, every lift and every warm welcome this year. Merry Christmas.",
   "Merry Christmas from both of us. We're so lucky to have you in our lives.",
   "Your home is where our Christmas really begins. Thank you for having us again this year.",
   "Wishing you a Christmas full of laughter, rest and grandchildren who behave (mostly).",
   "Merry Christmas to the two people who raised my favourite person. I'll always be grateful.",
   "Here's to many more Christmases together as one big family. Merry Christmas."]},
  {"heading": "Christmas wishes for your sister-in-law and brother-in-law", "items": [
   "Merry Christmas to the best sister-in-law. You're more like a real sister to me.",
   "Merry Christmas, brother-in-law. Thanks for always being up for a game, a walk or a pint.",
   "Wishing you and your family a happy, cosy Christmas. Can't wait to see you all.",
   "Merry Christmas to my sister-in-law, my partner in crime at every family gathering.",
   "To my brother-in-law: thanks for being on my side in every family quiz. Merry Christmas.",
   "Merry Christmas! I'm so glad marrying into this family came with you as a bonus.",
   "Wishing my sister-in-law a Christmas full of joy, rest and plenty of chocolate.",
   "Have a fantastic Christmas, and let's make the rematch at cards happen this year."]},
  {"heading": "Christmas messages for your first Christmas with the in-laws", "items": [
   "Thank you for having me this Christmas. I feel so welcome already.",
   "It means a lot to spend my first Christmas as part of your family. Merry Christmas.",
   "Merry Christmas! Thank you for making a newcomer feel right at home.",
   "Our first Christmas as a married couple, and I'm so happy to share it with you both.",
   "Thank you for the warm welcome, the delicious food and all the patience with my questions about family traditions.",
   "Merry Christmas. I'm looking forward to many more Christmases together."]},
  {"heading": "Short Christmas wishes for in-laws", "items": [
   "Merry Christmas to my wonderful in-laws.",
   "Wishing you both a lovely Christmas.",
   "Merry Christmas, with love from us both.",
   "Thank you for everything. Merry Christmas.",
   "Have a happy and peaceful Christmas.",
   "Merry Christmas and see you soon."]}
 ],
 "how": {"h2": "How to write a Christmas message to your in-laws", "html": "<p>Messages to in-laws work best when they're sincere but not over the top. A little gratitude goes a long way.</p><ul><li><strong>Thank them for something real:</strong> hosting, helping with the children, or simply welcoming you.</li><li><strong>Sign it together:</strong> a card from both you and your partner usually feels right, but adding your own line shows you made the effort.</li><li><strong>Keep humour gentle:</strong> jokes about cooking or football are fine; jokes about family tension are best left out.</li><li><strong>If things are formal:</strong> \"Wishing you a happy Christmas and a healthy New Year\" is always appropriate.</li></ul><p>For your own parents, see <a href=\"/christmas-wishes-for-mom/\">Christmas wishes for Mom</a> and <a href=\"/christmas-wishes-for-dad/\">Christmas wishes for Dad</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to your in-laws?", "a": "Wish them a merry Christmas, thank them for something specific such as hosting or welcoming you, and sign it from both you and your partner. Keep it warm and sincere."},
  {"q": "What is a nice Christmas message for a mother-in-law?", "a": "\"Merry Christmas to my wonderful mother-in-law. Thank you for welcoming me into your family and for raising the person I love.\" Gratitude is the heart of most good messages to a mother-in-law."},
  {"q": "Should I write my own card to my in-laws or sign my partner's?", "a": "Either is fine. A shared card is normal, but adding a short line in your own words shows extra thought, especially early in the relationship."},
  {"q": "What do you write to in-laws you're not close to?", "a": "Keep it simple and polite: \"Wishing you a very happy Christmas and a healthy New Year. Thank you for having us.\" It is warm without assuming a closeness that isn't there yet."}]
},
"merry-christmas-whatsapp-messages": {
 "section": "messages", "nav": "WhatsApp",
 "title": "Merry Christmas WhatsApp Messages 2026: {n} to Send",
 "meta": "Merry Christmas WhatsApp messages for 2026: short texts, family group chat greetings, funny lines and status ideas you can copy and send in seconds.",
 "h1": "Merry Christmas WhatsApp Messages",
 "intro": "<p>The best Merry Christmas WhatsApp messages are short, warm and easy to read on a phone screen. Below you'll find quick texts for friends and family, greetings for busy group chats, funny lines, WhatsApp status ideas and faith-based messages.</p><p>Copy a message, paste it into WhatsApp and add the person's name for a personal touch. For longer card wording, see <a href=\"/christmas-card-messages/\">Christmas card messages</a>, and for one-liners, <a href=\"/short-christmas-wishes/\">short Christmas wishes</a>.</p>",
 "groups": [
  {"heading": "Short Merry Christmas texts for WhatsApp", "items": [
   "Merry Christmas! 🎄 Wishing you a day full of love and good food.",
   "Sending you warm wishes and a big virtual hug this Christmas.",
   "Merry Christmas! Hope Santa found your house. 🎅",
   "Wishing you peace, joy and a very cosy Christmas.",
   "Merry Christmas to you and yours. Enjoy every minute.",
   "Have a wonderful Christmas! Thinking of you today. ❤️",
   "Merry Christmas! Eat, rest, repeat.",
   "Happy Christmas! Hope your day is as lovely as you are.",
   "Merry Christmas from our house to yours. 🏡",
   "Wishing you a Christmas full of laughter and a New Year full of good news."]},
  {"heading": "Christmas messages for the family group chat", "items": [
   "Merry Christmas, everyone! 🎄 Love you all, even the ones who never reply to this chat.",
   "Happy Christmas, family! Who's bringing the crackers this year?",
   "Merry Christmas to the best family group chat in the world. Please send photos of the dinner.",
   "Wishing all of you a beautiful Christmas. Can't wait to see everyone soon. ❤️",
   "Merry Christmas! Grandma, this is the group chat, not a Google search. Love you anyway.",
   "To everyone celebrating at home and away: Merry Christmas. We're raising a glass to you.",
   "Happy Christmas, family! Thank you for another year of chaos, kindness and too many voice notes.",
   "Merry Christmas, all! Reminder: whoever has the remote must share it."]},
  {"heading": "Merry Christmas WhatsApp messages for friends", "items": [
   "Merry Christmas, my friend! Thank you for another year of laughs and late-night chats.",
   "Wishing my favourite person to complain to a very Merry Christmas. 🎄",
   "Happy Christmas! Let's catch up before the year is out, mince pies on me.",
   "Merry Christmas! So grateful to have you in my life.",
   "Christmas is better with friends like you. Have the best day!",
   "Merry Christmas! Missing you today. Let's make plans for January.",
   "Wishing you a stress-free Christmas and a big plate of whatever makes you happiest.",
   "Merry Christmas, bestie. Same time next year for the Christmas jumper photo?"]},
  {"heading": "Funny Christmas WhatsApp messages", "items": [
   "Merry Christmas! This message is calorie-free, unlike everything else today.",
   "Santa saw your search history and decided socks were the safest option. Merry Christmas!",
   "Merry Christmas! I was going to send a card, but then I remembered stamps exist.",
   "Wishing you a Christmas with fewer arguments about Monopoly than last year.",
   "Merry Christmas! My elf on the shelf has been sacked for laziness. 🧝",
   "Today's plan: eat, nap, eat again, deny eating. Merry Christmas!",
   "Merry Christmas! If you need me, I'll be on the sofa until 2027.",
   "Ho ho hope you have a brilliant Christmas! 🎅"]},
  {"heading": "WhatsApp status ideas for Christmas", "items": [
   "Merry Christmas from my sofa to yours. 🛋️🎄",
   "Fairy lights on, phone off (almost). Merry Christmas.",
   "Grateful, full and very festive. Merry Christmas, everyone.",
   "Christmas mode: activated. 🎄",
   "Home for Christmas, and that's the best present.",
   "Wishing everyone a peaceful Christmas. Be kind to yourselves today.",
   "Hot chocolate, old films and the people I love. Merry Christmas.",
   "Merry Christmas! Thank you for every message today. ❤️"]},
  {"heading": "Religious Christmas WhatsApp messages", "items": [
   "Merry Christmas! May the peace and hope of Jesus' birth fill your home today. ✨",
   "Wishing you a blessed Christmas and the joy that comes from knowing God's love.",
   "Celebrating the greatest gift of all today. Merry Christmas and God bless.",
   "May the light of Christmas guide you through the year ahead. Have a blessed day.",
   "Merry Christmas! Praying that you and your family feel God's peace this season.",
   "Joy to the world, and joy to you. Wishing you a blessed Christmas. 🙏"]}
 ],
 "how": {"h2": "How to send Christmas wishes on WhatsApp", "html": "<p>A few small habits make WhatsApp greetings feel personal rather than forwarded.</p><ul><li><strong>Add a name:</strong> \"Merry Christmas, Priya!\" reads very differently from a message with no name.</li><li><strong>Avoid mass forwards:</strong> WhatsApp labels messages that have been forwarded many times, and people notice. Copy and paste instead.</li><li><strong>Use broadcast lists for big groups of contacts:</strong> a broadcast list lets you send one message to many people individually, but recipients only get it if they have your number saved.</li><li><strong>Try a voice note for family:</strong> grandparents in particular often love hearing your voice on Christmas morning.</li><li><strong>Mind the time zones:</strong> friends abroad may be asleep, so schedule a reminder to send at a sensible hour for them.</li></ul><p>For longer messages, see <a href=\"/merry-christmas-wishes/\">Merry Christmas wishes</a> or <a href=\"/funny-christmas-wishes/\">funny Christmas wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a good Merry Christmas message for WhatsApp?", "a": "Short and warm works best: \"Merry Christmas! Wishing you a day full of love and good food.\" Add the person's name to make it feel personal."},
  {"q": "How do I send Christmas wishes to many people on WhatsApp?", "a": "Use a broadcast list, which sends your message to each contact individually. Only people who have saved your number will receive broadcast messages."},
  {"q": "What can I post as a WhatsApp status on Christmas?", "a": "A photo of your tree or table with a short line works well, such as \"Grateful, full and very festive. Merry Christmas, everyone.\""},
  {"q": "What do I write in a family WhatsApp group at Christmas?", "a": "Something warm and a little playful: \"Merry Christmas, everyone! Love you all. Please share photos of your dinner.\" It invites replies and keeps the chat lively."}]
}
}

XMAS_ARTICLES = {}

XMAS_EXPAND = {
"christmas-wishes-for-dad": {
 "title": "Christmas Wishes for Dad 2026: {n} Funny and Heartfelt Messages",
 "groups": [
  {"heading": "Grateful Christmas messages for Dad", "items": [
   "Merry Christmas, Dad. Thank you for every early start, every lift and every \"I'm proud of you\".",
   "You never asked for much at Christmas, but you gave us everything. Merry Christmas, Dad.",
   "The older I get, the more I realise how much you did for us. Thank you, and Merry Christmas.",
   "Merry Christmas to the man who taught me how to fix things, and how to laugh when they stay broken.",
   "Thank you for being my safety net this year, Dad. Have a peaceful, happy Christmas.",
   "Wishing you a Christmas where you finally sit down and let someone else carve the turkey."]},
  {"heading": "Christmas wishes for Dad when you're apart", "items": [
   "Merry Christmas, Dad. I'm far away this year, but I'll be the first call you get.",
   "Missing our Christmas walk today, Dad. Save it for when I'm home.",
   "Different table, same love. Merry Christmas, Dad.",
   "Raising a glass to you from miles away. Merry Christmas, and speak soon.",
   "Merry Christmas, Dad. Put the kettle on later, I'll ring you after dinner.",
   "Not together this Christmas, but you're in every tradition I keep. Love you, Dad."]}
 ],
 "how": {"h2": "How to write a Christmas message to your dad", "html": "<p>Many dads are easier to make laugh than to make emotional, but most quietly treasure a heartfelt card. The trick is to mix the two.</p><ul><li><strong>Start with something specific:</strong> a skill he taught you, a lift he gave you, a moment this year when he came through.</li><li><strong>Add his kind of humour:</strong> a running joke, his questionable taste in music or his famous \"shortcuts\".</li><li><strong>Say the simple thing:</strong> \"I'm proud of you\" or \"thank you\" means more coming from a grown-up child than you might think.</li><li><strong>If he's a stepdad or father-in-law:</strong> the grateful messages above work well for both.</li></ul><p>For the rest of the family, see <a href=\"/christmas-wishes-for-mom/\">Christmas wishes for Mom</a> and <a href=\"/christmas-wishes-for-in-laws/\">Christmas wishes for in-laws</a>.</p>"},
 "faqs": [
  {"q": "What do you write to your dad if you can't be together at Christmas?", "a": "Tell him you miss him, mention a tradition you'd normally share, and say when you'll call or visit. For example: \"Missing our Christmas walk today, Dad. I'll ring you after dinner.\""}]
}
}

# ---------------------------------------------------------------- NEW YEAR
NY_LISTS = {
"new-year-wishes-for-teachers": {
 "section": "wishes", "nav": "For Teachers",
 "title": "New Year Wishes for Teachers 2027: {n} Thank You Messages",
 "meta": "New Year wishes for teachers in 2027: thank you messages from students and parents, funny lines, short texts and wishes for colleagues. Copy into a card or email.",
 "h1": "New Year Wishes for Teachers",
 "intro": "<p>A good New Year wish for a teacher does two things: it thanks them for the term that's just finished and wishes them a restful break before the next one. Below are messages from students, from parents, for a favourite teacher, for teaching colleagues, plus funny and short options.</p><p>A specific detail always lands best: a lesson your child loved, a trip, the patience they showed. Planning a card for the whole class? See our <a href=\"/new-year-card-messages/\">New Year card messages</a> for more ideas.</p>",
 "groups": [
  {"heading": "New Year wishes for teachers from students", "items": [
   "Happy New Year! Thank you for making me actually look forward to your lessons.",
   "Thank you for believing in me this year, even on the days I didn't. Happy New Year.",
   "Happy New Year to my favourite teacher. I've learned more from you than any textbook.",
   "Wishing you a relaxing holiday and a happy 2027. See you next term!",
   "Thank you for your patience, your jokes and all the extra help. Happy New Year.",
   "Happy New Year! You make school feel like a place where I belong.",
   "Thank you for pushing me to try harder. I'm proud of how far I've come, and it's because of you.",
   "Happy New Year, and thank you for every gold star, every second chance and every \"well done\"."]},
  {"heading": "New Year messages for teachers from parents", "items": [
   "Happy New Year! Thank you for everything you've done for our child this term. It shows every day.",
   "Wishing you a restful break and a wonderful 2027. We're so grateful for your care and patience.",
   "Thank you for helping our son grow in confidence this year. Happy New Year from all of us.",
   "Happy New Year! Our daughter talks about your lessons at dinner almost every night.",
   "Thank you for going above and beyond. We hope you have a peaceful holiday and a happy New Year.",
   "Wishing you good health and plenty of rest over the holidays. Thank you for all you do.",
   "Happy New Year! You've made such a difference to our family this year, and we won't forget it.",
   "Thank you for your kindness to our child, especially on the hard days. Happy 2027."]},
  {"heading": "New Year wishes for a favourite teacher", "items": [
   "Happy New Year to the teacher who changed how I see myself. Thank you for everything.",
   "Some teachers teach a subject. You taught me how to think. Happy New Year.",
   "Wishing my favourite teacher a year as inspiring as your lessons.",
   "Happy New Year! I hope 2027 gives back some of the encouragement you give us every day.",
   "Thank you for making a hard year easier. You'll always be my favourite teacher.",
   "Happy New Year to a teacher who never gave up on any of us.",
   "May your 2027 be full of good news, quiet weekends and students who do their homework."]},
  {"heading": "Funny New Year wishes for teachers", "items": [
   "Happy New Year! May 2027 bring you fewer \"the dog ate my homework\" excuses.",
   "Wishing you a New Year with working printers and plenty of whiteboard pens.",
   "Happy New Year! Enjoy the holidays. You've earned a break from us.",
   "My New Year's resolution is to hand in homework on time. Let's see how long it lasts. Happy New Year!",
   "Happy New Year to the only person who can silence our class with one look.",
   "Here's to a 2027 with more snow days and fewer staff meetings. Happy New Year!",
   "Happy New Year! Thank you for surviving us. We promise to be slightly better next term."]},
  {"heading": "New Year wishes for teaching colleagues", "items": [
   "Happy New Year to the best team in the staffroom. Here's to a smooth 2027.",
   "Wishing you a restful break and a happy New Year. We made it through another term!",
   "Happy New Year! Thank you for the coffee, the cover and the laughs this year.",
   "Here's to a new year of great lessons, kind classes and fewer marking piles. Happy 2027.",
   "Happy New Year to a colleague who makes every school day better."]},
  {"heading": "Short New Year wishes for teachers", "items": [
   "Happy New Year! Thank you for everything.",
   "Wishing you a restful break and a happy 2027.",
   "Thank you for a brilliant term. Happy New Year!",
   "Happy New Year to the best teacher.",
   "Enjoy the holidays. Happy New Year!",
   "Thank you for your hard work. Happy 2027.",
   "Happy New Year from your grateful student.",
   "Have a happy and healthy New Year!"]}
 ],
 "how": {"h2": "How to write a New Year message to a teacher", "html": "<p>Teachers receive plenty of end-of-term cards, and the ones they keep are the specific ones.</p><ul><li><strong>Mention one thing:</strong> a topic your child loved, a moment of extra help, a school trip or play.</li><li><strong>Keep it short:</strong> two or three sentences are enough. A handwritten line from the child makes it special.</li><li><strong>Think about timing:</strong> schools usually break up before Christmas, so many parents send New Year wishes with the last day of term card, or by email or the school app in early January.</li><li><strong>Stay professional:</strong> warm and grateful is perfect; avoid anything too personal.</li></ul><p>Sending wishes to friends and family too? Browse <a href=\"/happy-new-year-wishes/\">Happy New Year wishes</a> or <a href=\"/short-new-year-wishes/\">short New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a New Year card for a teacher?", "a": "Thank them for something specific from the term, wish them a restful break and a happy New Year, and sign it from the child (and the family). For example: \"Thank you for helping Sam love reading. Happy New Year!\""},
  {"q": "What is a short New Year message for a teacher?", "a": "\"Thank you for a brilliant term. Happy New Year!\" Short messages work well on cards, in emails or on school messaging apps."},
  {"q": "Can I send New Year wishes to a teacher by email?", "a": "Yes. A short, polite email in early January is perfectly appropriate, especially if your school uses email or an app to communicate with parents."},
  {"q": "What can students write to a teacher for New Year?", "a": "Students can thank the teacher for their help, mention a favourite lesson and wish them a happy holiday. A simple line in the student's own words often means the most."}]
},
"new-year-wishes-for-best-friend": {
 "section": "wishes", "nav": "Best Friend",
 "title": "New Year Wishes for Best Friend 2027: {n} Messages",
 "meta": "New Year wishes for your best friend in 2027: heartfelt, funny and long-distance messages, plus short texts to send at midnight. Original and ready to copy.",
 "h1": "New Year Wishes for Your Best Friend",
 "intro": "<p>The best New Year wishes for a best friend sound like you: a little sentimental, a little ridiculous, and full of plans for the year ahead. Below are heartfelt and funny messages, long-distance wishes, longer notes for a card, and short texts for the stroke of midnight.</p><p>Add an inside joke or a memory from 2026 and it becomes a message only your best friend could receive. For wishes to the wider group, see <a href=\"/new-year-wishes-for-friends/\">New Year wishes for friends</a>.</p>",
 "groups": [
  {"heading": "Heartfelt New Year wishes for your best friend", "items": [
   "Happy New Year to my best friend, my favourite person to share good news and bad takeaways with.",
   "Another year of you being my person. I'm so lucky. Happy New Year.",
   "Thank you for every voice note, every rescue mission and every honest opinion in 2026. Happy New Year.",
   "Whatever 2027 brings, I know I'll have you in my corner. Happy New Year, bestie.",
   "You made the good bits of this year better and the hard bits bearable. Happy New Year.",
   "Happy New Year to the friend who knows me better than I know myself.",
   "I don't say it enough, so here it is: thank you for being my best friend. Happy New Year.",
   "Here's to another year of laughing until we can't breathe. Happy New Year, my love.",
   "May 2027 be as kind to you as you are to everyone else. Happy New Year."]},
  {"heading": "Funny New Year wishes for your best friend", "items": [
   "Happy New Year! Thank you for another year of knowing all my secrets and not selling them.",
   "New year, same us. Let's be honest, we're not changing. Happy New Year!",
   "Happy New Year, bestie. Let's make 2027 the year we finally go on that trip we keep planning.",
   "My resolution is to be a better friend. Just kidding, I'm already brilliant. Happy New Year!",
   "Happy New Year to my partner in crime. Let's keep the evidence to a minimum this year.",
   "Thank you for being the reason my screen time is so high. Happy New Year!",
   "Happy New Year! You're stuck with me for another 365 days. No refunds.",
   "Cheers to another year of terrible decisions we'll laugh about later. Happy New Year!",
   "Happy New Year! Let's both pretend we'll go to the gym in January."]},
  {"heading": "Long-distance New Year wishes for your best friend", "items": [
   "Different cities, same countdown. Happy New Year, bestie. I'm toasting to you.",
   "Happy New Year! The distance is annoying, but our friendship doesn't seem to notice.",
   "Miles apart at midnight, but you're the first person I'm messaging. Happy New Year.",
   "Here's to a 2027 with cheaper flights and more visits. Happy New Year, I miss you.",
   "Happy New Year from my time zone to yours. Call me when you wake up.",
   "Our friendship has survived time zones and dodgy video calls. 2027 doesn't stand a chance. Happy New Year.",
   "Happy New Year! Booking our reunion is my number one resolution."]},
  {"heading": "Longer New Year messages for a best friend's card", "items": [
   "Happy New Year to my best friend. Thank you for every laugh, every late-night chat and every time you told me the truth when I needed to hear it. I can't wait to see what 2027 has in store for us.",
   "As this year ends, I keep thinking about how many of my favourite memories have you in them. Thank you for being my constant. Here's to another year of adventures, big and small.",
   "This year wasn't always easy, but you made it so much lighter. You showed up when it mattered and you never made me feel like a burden. Happy New Year, my dearest friend.",
   "I hope 2027 gives you everything you've been working for: the job, the peace, the trip, the lie-ins. And if it doesn't, I'll be right there with snacks and a plan B. Happy New Year.",
   "We've grown up, moved, changed jobs and changed our minds about almost everything, but we've never changed as friends. Happy New Year to my favourite person."]},
  {"heading": "New Year wishes for a best friend after a hard year", "items": [
   "You got through 2026, and I'm so proud of you. Here's to a gentler 2027. Happy New Year.",
   "New year, fresh start. Whatever you need this year, I'm here. Happy New Year.",
   "I hope 2027 is the year everything finally goes your way. You deserve it more than anyone.",
   "Happy New Year. Leave the heavy stuff in 2026; I'll help you carry anything that comes with you.",
   "You've been so strong this year. May 2027 let you rest a little. Happy New Year.",
   "Here's to new beginnings and better days. I'm with you every step. Happy New Year."]},
  {"heading": "Short New Year texts for your best friend", "items": [
   "Happy New Year, bestie! Love you.",
   "New year, same best friend. Lucky me.",
   "Happy 2027, partner in crime!",
   "Cheers to us! Happy New Year.",
   "You, me, 2027. Let's go.",
   "Happy New Year to my favourite human.",
   "Midnight hug, sent. Happy New Year!",
   "Here's to another year of us."]}
 ],
 "how": {"h2": "How to write a New Year message to your best friend", "html": "<p>Your best friend already knows you love them, so the best messages feel natural rather than formal.</p><ul><li><strong>Bring in a memory:</strong> the concert, the disastrous holiday, the night you laughed until 3am.</li><li><strong>Make a plan:</strong> a trip, a dinner or a challenge for 2027 turns a nice message into something to look forward to.</li><li><strong>Time it right:</strong> sending at midnight is classic, but a longer message on 1 January often gets read properly.</li><li><strong>Go long for a card:</strong> save the short texts for midnight and use one of the longer messages in a card or a voice note.</li></ul><p>Missing them this year? See <a href=\"/long-distance-new-year-wishes/\">long-distance New Year wishes</a>, or for something lighter, <a href=\"/funny-new-year-wishes/\">funny New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What do you text your best friend on New Year?", "a": "Something short and personal at midnight works well, like \"Happy New Year, bestie! Here's to another year of us.\" Follow up with a longer message or a call on 1 January."},
  {"q": "How do I write a heartfelt New Year message to my best friend?", "a": "Thank them for something specific they did this year, mention a favourite memory, and share a hope or plan for the year ahead. Three or four sentences are enough."},
  {"q": "What is a funny New Year wish for a best friend?", "a": "\"Happy New Year! You're stuck with me for another 365 days. No refunds.\" Light teasing works best when it's clearly affectionate."},
  {"q": "What do I write to a best friend who had a hard year?", "a": "Acknowledge it gently, say you're proud of them and that you'll be there in 2027. For example: \"You got through 2026, and I'm so proud of you. Here's to a gentler year.\""}]
},
"new-year-prayers": {
 "section": "prayers", "nav": "Prayers",
 "title": "New Year Prayers 2027: {n} Prayers for Family and Blessings",
 "meta": "New Year prayers for 2027: short and longer Christian prayers for the year ahead, for family, health, work and guidance, plus blessings to send to loved ones.",
 "h1": "New Year Prayers for 2027",
 "intro": "<p>A New Year prayer is a simple way to thank God for the year that has passed and to ask for His guidance, protection and peace in the one to come. Below are original Christian prayers for New Year's Eve and New Year's Day: for the year ahead, for your family, for health, for work and decisions, plus short blessings you can send to others.</p><p>Pray them as they are or use them as a starting point for your own words. If you'd like scripture to read alongside them, see our <a href=\"/new-year-bible-verses/\">New Year Bible verses</a>.</p>",
 "groups": [
  {"heading": "Prayers for the New Year ahead", "items": [
   "Lord, thank You for carrying me through the past year. As 2027 begins, I place every day of it in Your hands. Amen.",
   "Heavenly Father, I don't know what this year will bring, but I know You will be with me in all of it. Give me faith for each new day. Amen.",
   "God of new beginnings, help me leave behind what weighed me down and step into this year with hope. Amen.",
   "Lord, make this a year of growing closer to You: in prayer, in kindness and in trust. Amen.",
   "Father, teach me to number my days and to use them well. Let this year be full of purpose and love. Amen.",
   "Lord, as the calendar turns, renew my heart. Where I have grown tired, give me fresh strength. Amen.",
   "God, I offer You my plans for this year. Bless the ones that honour You and gently close the doors that don't. Amen.",
   "Thank You, Lord, for the gift of another year. Help me receive each morning as a gift and not a guarantee. Amen."]},
  {"heading": "New Year prayers for family", "items": [
   "Lord, bless my family in this new year. Keep us close to You and close to one another. Amen.",
   "Heavenly Father, watch over everyone I love this year: at home, at school, at work and on the road. Amen.",
   "God, fill our home with patience, laughter and forgiveness in 2027. Let love be the first language we speak. Amen.",
   "Lord, for the family members who are far away this New Year, keep them safe and let them feel our love. Amen.",
   "Father, guide the children in our family this year. Give them wisdom, good friends and courage. Amen.",
   "Lord, heal what is broken in our family and strengthen what is good. Help us to begin again with grace. Amen.",
   "God, thank You for the people You've given me. May I love them more generously this year than last. Amen."]},
  {"heading": "Prayers for health and protection in the New Year", "items": [
   "Lord, I ask for health of body, mind and spirit this year. Be my strength when I am weak. Amen.",
   "Heavenly Father, protect my loved ones from harm and danger in the year ahead. Be their shelter. Amen.",
   "God, for those starting this year unwell, bring comfort, healing and people to care for them. Amen.",
   "Lord, quiet my worries about the year ahead. Replace my anxiety with Your peace. Amen.",
   "Father, give rest to the weary and courage to those facing hard news as the year begins. Amen.",
   "Lord, watch over everyone travelling home after the New Year. Bring them safely to their doors. Amen.",
   "God, keep my mind clear and my heart steady through every season of this year. Amen."]},
  {"heading": "New Year prayers for work, decisions and guidance", "items": [
   "Lord, bless the work of my hands this year. Let me work honestly and serve others well. Amen.",
   "Heavenly Father, when I face big decisions in 2027, give me wisdom and the humility to listen. Amen.",
   "God, provide for our needs this year, and help us to be generous with what we have. Amen.",
   "Lord, for anyone starting this year looking for work, open the right doors at the right time. Amen.",
   "Father, help me to rest as well as I work. Teach me when to stop and simply be with You. Amen.",
   "Lord, guide my words this year. Let them build people up and never tear them down. Amen.",
   "God, show me how to use my gifts for good this year, at work, at home and in my community. Amen."]},
  {"heading": "New Year's Eve prayers of thanks", "items": [
   "Lord, as this year ends, thank You for every blessing, the ones I noticed and the ones I didn't. Amen.",
   "Heavenly Father, thank You for being faithful in every month of this year, the easy ones and the hard ones. Amen.",
   "God, forgive me for where I fell short this year, and thank You that Your mercy is new every morning. Amen.",
   "Lord, thank You for the people who loved me well this year. Bless them as we step into the new one. Amen.",
   "Father, for every prayer You answered this year, and every one You answered differently, I thank You. Amen.",
   "God, as midnight comes, I release this year to You with gratitude and I welcome the next with trust. Amen."]},
  {"heading": "Short New Year blessings to send", "items": [
   "May God bless you and keep you throughout 2027. Happy New Year.",
   "Praying for a year of peace, health and joy for you and your family.",
   "May the Lord guide your steps every day of this new year.",
   "Wishing you a blessed New Year, full of God's grace.",
   "May 2027 bring you closer to God and to the people you love.",
   "Happy New Year! Praying God's favour over your home this year.",
   "May His peace go with you into the New Year.",
   "New year, same faithful God. Blessings to you in 2027."]}
 ],
 "how": {"h2": "How to pray at New Year", "html": "<p>There's no set form for a New Year prayer. Many Christians like to pray in three simple movements as one year ends and the next begins.</p><ul><li><strong>Give thanks:</strong> look back over the year and name specific blessings, people and answered prayers.</li><li><strong>Let go:</strong> confess what went wrong, forgive where you need to, and leave regrets with God.</li><li><strong>Ask for the year ahead:</strong> pray for guidance, health and protection for yourself and the people you love.</li></ul><p>Some churches hold a Watchnight service on New Year's Eve, a tradition popular in Methodist churches and in many African American congregations, where people pray as midnight arrives. You can also pray together as a family before the countdown, or write a prayer in a journal to read again next December.</p><p>For more ways to mark the season, see <a href=\"/new-year-traditions-around-the-world/\">New Year traditions around the world</a> and <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What is a good prayer for the New Year?", "a": "A simple prayer thanks God for the past year and asks for His guidance in the next, for example: \"Lord, thank You for carrying me through the past year. As 2027 begins, I place every day of it in Your hands. Amen.\""},
  {"q": "What is a short New Year blessing?", "a": "\"May God bless you and keep you throughout 2027. Happy New Year.\" Short blessings like this suit cards, texts and social media."},
  {"q": "How do you pray on New Year's Eve?", "a": "Many people give thanks for the year's blessings, ask forgiveness for its mistakes and then pray for the year ahead. Some attend a Watchnight service and pray as midnight arrives."},
  {"q": "What is a New Year prayer for family?", "a": "\"Lord, bless my family in this new year. Keep us close to You and close to one another. Amen.\" You can add the names of each family member as you pray."}]
}
}

NY_ARTICLES = {}

NY_EXPAND = {
"new-year-wishes-for-grandparents": {
 "title": "New Year Wishes for Grandparents 2027: {n} Messages",
 "groups": [
  {"heading": "Heartfelt New Year messages for grandparents", "items": [
   "Happy New Year, Grandma and Grandpa. Some of my happiest memories are at your kitchen table.",
   "Thank you for the stories, the sweets and the endless patience. Wishing you a gentle, happy 2027.",
   "Happy New Year to the two people who taught our whole family what love looks like.",
   "May 2027 bring you good health, sunny afternoons and lots of visits from all of us.",
   "Every year with you is a gift. Happy New Year, Nan, and thank you for everything.",
   "Happy New Year, Grandad. I still use the advice you gave me, every single week."]},
  {"heading": "New Year wishes for grandparents far away", "items": [
   "Happy New Year, Grandma! I'll ring you on video tomorrow so you can see how much I've grown.",
   "We're far away this New Year, but we raised a glass to you at midnight. Love you both.",
   "Happy New Year from all of us. Counting the days until we're together again.",
   "Sending the biggest New Year hug across the miles. Happy 2027, Grandpa.",
   "Happy New Year! My first plan for 2027 is a visit to you.",
   "Miles apart but always close in heart. Happy New Year to my wonderful grandparents."]}
 ],
 "how": {"h2": "How to write a New Year message to your grandparents", "html": "<p>Grandparents treasure messages from grandchildren, and they often keep them for years. A few tips make yours extra special.</p><ul><li><strong>Share a memory:</strong> a holiday, a recipe, a game or a story they always tell.</li><li><strong>Say when you'll see them:</strong> a planned visit or video call gives them something to look forward to.</li><li><strong>Think about how they read messages:</strong> some grandparents prefer a card or a phone call to a text, and larger handwriting helps.</li><li><strong>Let little ones join in:</strong> a drawing or a line in their own spelling is often the best part.</li></ul><p>For the rest of the family, see <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a> and <a href=\"/new-year-card-messages/\">New Year card messages</a>.</p>"},
 "faqs": [
  {"q": "How can I send New Year wishes to grandparents who live far away?", "a": "A video call on New Year's Day is often the most loved option, along with a card in the post. Mention when you hope to visit so they have something to look forward to."}]
}
}

def merge(key, new_lists, new_articles, expand):
    lp = os.path.join(ROOT, "content", f"{key}-lists.json"); ap = os.path.join(ROOT, "content", f"{key}-articles.json")
    L = json.load(open(lp, encoding="utf-8")); A = json.load(open(ap, encoding="utf-8"))
    for s, d in new_lists.items():
        assert s not in L["lists"] and s not in A["articles"], s
        d = dict(d); d["title"] = d["title"].format(n=n_items(d)); L["lists"][s] = d
    for s, d in new_articles.items():
        assert s not in L["lists"] and s not in A["articles"], s
        A["articles"][s] = d
    for s, e in expand.items():
        d = L["lists"][s]
        have = {g["heading"] for g in d["groups"]}
        d["groups"] += [g for g in e.get("groups", []) if g["heading"] not in have]
        if e.get("how") and not d.get("how"): d["how"] = e["how"]
        qs = {f["q"] for f in d.get("faqs", [])}
        d["faqs"] = d.get("faqs", []) + [f for f in e.get("faqs", []) if f["q"] not in qs]
        if e.get("title"): d["title"] = e["title"].format(n=n_items(d))
    json.dump(L, open(lp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(A, open(ap, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

if __name__ == "__main__":
    merge("christmas", XMAS_LISTS, XMAS_ARTICLES, XMAS_EXPAND)
    merge("newyear", NY_LISTS, NY_ARTICLES, NY_EXPAND)
    print("20261204b merged")
