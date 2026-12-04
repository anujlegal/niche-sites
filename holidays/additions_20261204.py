"""4 Dec 2026 daily push: 3 new pages per site plus one expanded page per site. Run once; merges into content JSON.
Facts checked 4 Dec 2026: gov.uk/bank-holidays.json (UK dates), opm.gov federal holidays (US), The National 12 Aug 2026 and MoHRE 12 Dec 2025 (UAE)."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

def n_items(d): return sum(len(g["items"]) for g in d["groups"])

# ---------------------------------------------------------------- CHRISTMAS
XMAS_LISTS = {
"christmas-wishes-for-son": {
 "section": "wishes", "nav": "For Son",
 "title": "Christmas Wishes for Son 2026: {n} Messages from Parents",
 "meta": "Christmas wishes for your son in 2026: proud, funny and heartfelt messages for a little boy, a teenage son or a grown-up son far from home. Copy or add to a card.",
 "h1": "Christmas Wishes for Your Son",
 "intro": "<p>The best Christmas wishes for a son say two things at once: that you're proud of him, and that home is always there. Below are short, funny and heartfelt messages for every age, from a toddler opening his first stocking to a grown man spending Christmas in another city.</p><p>Pick the one that sounds like you, then add one detail from this year: a match he played, an exam he passed, a job he started. For more ideas on card wording, see <a href=\"/what-to-write-in-a-christmas-card/\">what to write in a Christmas card</a>.</p>",
 "groups": [
  {"heading": "Heartfelt Christmas wishes for your son", "items": [
   "Merry Christmas, son. Watching you grow up has been the best gift your dad and I have ever had.",
   "Of all the things under our tree, you're still the one we're most thankful for. Merry Christmas.",
   "Merry Christmas to my son, who makes me proud in small ways every single day.",
   "You were the reason Christmas felt magical again when you were little. You still are. Love you, son.",
   "However tall you get, you'll always be the boy who woke us at 5am to see if Santa had been. Merry Christmas.",
   "This year asked a lot of you, and you showed up every time. Merry Christmas, son. I'm so proud of you.",
   "Wishing my son a Christmas full of rest, good food and the people who love him most.",
   "Merry Christmas, my boy. Thank you for your kindness, your jokes and every hug you still let me have."]},
  {"heading": "Christmas messages for a young son", "items": [
   "Merry Christmas, little man! I hope Santa remembered the extra carrots for the reindeer.",
   "You've been so kind and so brave this year. Merry Christmas, superstar.",
   "Merry Christmas to my favourite builder of Lego towers and eater of chocolate coins.",
   "I love you more than all the presents in the North Pole. Merry Christmas, sweetheart.",
   "Christmas is extra fun because I get to spend it with you. Let's build a snowman (or a puddle man).",
   "Merry Christmas! You make our house the noisiest, happiest place on the street.",
   "Santa told me you're on the nice list. I already knew. Merry Christmas, darling."]},
  {"heading": "Christmas wishes for a teenage son", "items": [
   "Merry Christmas, son. I know you're too cool for a soppy card, so I'll keep it short: love you, proud of you.",
   "Hope your Christmas has more sleep, more food and fewer chores than the rest of the year.",
   "Merry Christmas to the son who taught me what half the words on the internet mean.",
   "You've grown into someone I genuinely like spending time with. Merry Christmas, mate.",
   "Phone down for an hour on Christmas Day? Just one hour. That's my only wish. Love you.",
   "Merry Christmas! Watching you become your own person this year has been brilliant."]},
  {"heading": "Christmas wishes for an adult son", "items": [
   "Merry Christmas, son. You've built a life you can be proud of, and we couldn't be prouder.",
   "Your room is still here and the fridge is still full. Merry Christmas, come home whenever you like.",
   "Wishing you and your family a peaceful, happy Christmas. Give the little ones a squeeze from us.",
   "It doesn't matter how old you are, Christmas isn't complete until you walk through the door.",
   "Merry Christmas to my son and the wonderful person he's chosen to share his life with.",
   "Thank you for the calls, the visits and the patience with our technology questions. Merry Christmas.",
   "I hope this Christmas gives you a proper break. You work hard, and you deserve it.",
   "If you can't be with us this year, know there's a cracker on the table with your name on it. Merry Christmas."]},
  {"heading": "Funny Christmas wishes for your son", "items": [
   "Merry Christmas to the son who eats like three people and still asks what's for pudding.",
   "Your present is under the tree. The washing up is in the kitchen. Merry Christmas!",
   "I gave you life, so the least you can do is help me untangle the lights. Merry Christmas, son.",
   "Merry Christmas! Yes, you're still getting socks. No, you can't swap them.",
   "Merry Christmas to my favourite son. (Don't tell your brother.)",
   "Santa called. He said your room still counts against you. Merry Christmas anyway."]},
  {"heading": "Short Christmas texts for your son", "items": [
   "Merry Christmas, son. Love you lots.",
   "Proud of you. Merry Christmas.",
   "Home isn't home without you. Merry Christmas.",
   "Merry Christmas to my favourite boy.",
   "Love you to the North Pole and back.",
   "Have the best Christmas, son."]}
 ],
 "how": {"h2": "How to write a Christmas message to your son", "html": "<p>Sons often hear \"well done\" more than \"I love you\". Christmas is the easiest time of year to say both without it feeling awkward.</p><ul><li><strong>Be specific about the year:</strong> name one thing he did that made you proud, even a small one.</li><li><strong>Match his age:</strong> young boys love Santa and silliness; teenagers prefer short and dry; grown sons appreciate a line about their own family or work.</li><li><strong>Keep the door open:</strong> if he's far away, tell him when you'll call or when the next visit is.</li><li><strong>Add humour if that's your way:</strong> a joke you've shared for years can say more than a long paragraph.</li></ul><p>If you're writing to more than one child, browse our <a href=\"/christmas-wishes-for-kids/\">Christmas wishes for kids</a> and <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a> for matching messages.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to your son?", "a": "Start with \"Merry Christmas\", then add one line about why you're proud of him this year and end with \"Love, Mum and Dad\" or your usual sign-off. A specific detail makes it feel personal."},
  {"q": "How do I send Christmas wishes to an adult son?", "a": "Keep it warm and simple: wish him and his family a happy Christmas, mention when you'll see or call him, and tell him you're proud of him. A text on Christmas morning works well if you can't be together."},
  {"q": "What is a short Christmas message for a son?", "a": "\"Merry Christmas, son. Proud of you and love you lots.\" Short messages work best by text or on a gift tag."},
  {"q": "What do you say to a teenage son at Christmas?", "a": "Teenagers tend to prefer short, low-fuss messages. Try \"Merry Christmas. Love you, proud of you\" or a light joke you both share."}]
},
"christmas-wishes-for-daughter": {
 "section": "wishes", "nav": "For Daughter",
 "title": "Christmas Wishes for Daughter 2026: {n} Loving Messages",
 "meta": "Christmas wishes for your daughter in 2026: loving, funny and proud messages for a little girl, a teenage daughter or a grown-up daughter. Ready to copy or write in a card.",
 "h1": "Christmas Wishes for Your Daughter",
 "intro": "<p>A Christmas message to your daughter is a chance to tell her what you notice all year: how kind she is, how hard she works, how much brighter the house is when she's in it. These wishes cover every stage, from first Christmases to grown daughters with homes of their own.</p><p>Copy one as it is or add a memory only the two of you share. If you're writing cards for the whole family, our <a href=\"/christmas-card-messages/\">Christmas card messages</a> have more ideas.</p>",
 "groups": [
  {"heading": "Loving Christmas wishes for your daughter", "items": [
   "Merry Christmas, darling. You fill our home with more light than any tree ever could.",
   "Of all the blessings in my life, you're the one I count first. Merry Christmas, my girl.",
   "Merry Christmas to my daughter, who is kinder, braver and funnier than she knows.",
   "Every Christmas with you is my favourite one. Thank you for being exactly who you are.",
   "You've grown so much this year, and I've loved watching every bit of it. Merry Christmas, sweetheart.",
   "Wishing my daughter a Christmas as warm and generous as her heart.",
   "My wish for you this Christmas: rest, laughter and the certainty that you're loved beyond words.",
   "Merry Christmas to the girl who made me a parent and taught me what really matters."]},
  {"heading": "Christmas messages for a little girl", "items": [
   "Merry Christmas, princess! I hope your stocking is full of everything that makes you giggle.",
   "You've been so kind to everyone this year. Santa noticed, and so did I.",
   "Merry Christmas to my favourite elf, carol singer and cookie decorator.",
   "I love you bigger than the tallest Christmas tree in the world.",
   "Let's leave the best mince pie for Santa and keep the second best for us. Merry Christmas, sweetie.",
   "You make every Christmas sparkle. Merry Christmas, little star."]},
  {"heading": "Christmas wishes for a teenage daughter", "items": [
   "Merry Christmas, love. I'm so proud of the young woman you're becoming.",
   "Hope your Christmas is full of lie-ins, good films and zero homework.",
   "Merry Christmas to the daughter who has better taste in music than me (I'm admitting it, just this once).",
   "This year wasn't always easy, and you handled it with so much grace. Merry Christmas.",
   "You can borrow my jumper for Christmas Day. You were going to anyway. Love you.",
   "Merry Christmas! Thank you for still decorating the tree with me, even when you pretend it's for my sake."]},
  {"heading": "Christmas wishes for an adult daughter", "items": [
   "Merry Christmas, sweetheart. Watching you build your own life has been one of my greatest joys.",
   "However busy life gets, there's always a seat for you at our table. Merry Christmas.",
   "Wishing you, your partner and the little ones a beautiful Christmas together.",
   "You were my little girl, and now you're one of my best friends. Merry Christmas, darling.",
   "I hope this Christmas you take a moment for yourself. You look after everyone else so well.",
   "Merry Christmas to my daughter and the family she's made. You make me so proud.",
   "Far away this year but never far from my thoughts. Merry Christmas, love. Call when you can.",
   "Thank you for all the help this year, from fixing my phone to listening when I needed it. Merry Christmas."]},
  {"heading": "Funny Christmas wishes for your daughter", "items": [
   "Merry Christmas to my favourite daughter. Yes, you're my only daughter. Still counts.",
   "I gave you my looks and my sense of humour. Your Christmas present is a bonus.",
   "Merry Christmas! Please remember I'm the one who taught you to wrap presents, so be gentle with your reviews.",
   "Hope Santa brings you everything you asked for and nothing you'll make me return in January.",
   "Merry Christmas to the girl who always finds the chocolate I hide. Every. Single. Year."]},
  {"heading": "Short Christmas texts for your daughter", "items": [
   "Merry Christmas, darling. Love you always.",
   "So proud of you. Merry Christmas.",
   "Merry Christmas to my favourite girl.",
   "Christmas is better with you in it.",
   "Love you more than tinsel."]}
 ],
 "how": {"h2": "How to write a Christmas message to your daughter", "html": "<p>The most treasured cards are usually the ones that notice something. Instead of a general \"love you\", tell her what you saw in her this year.</p><ul><li><strong>Mention one moment:</strong> a performance, a new job, the way she looked after a sibling.</li><li><strong>Write for her age:</strong> little girls love Santa and sparkle; teenagers like short and genuine; adult daughters value a line about their partner, children or work.</li><li><strong>Say the thing you don't often say:</strong> \"I'm proud of you\" or \"I admire you\" lands differently in handwriting.</li><li><strong>Keep the card:</strong> many families tuck each year's card into a memory box. It becomes a record of her growing up.</li></ul><p>Writing for the whole household? See <a href=\"/christmas-wishes-for-son/\">Christmas wishes for son</a> and <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to your daughter?", "a": "Wish her a Merry Christmas, add one sentence about something she did this year that made you proud, and finish with love. For example: \"Merry Christmas, darling. Watching you start your new job this year made me so proud.\""},
  {"q": "How do I wish my grown-up daughter a happy Christmas?", "a": "Wish her and her household a lovely Christmas, tell her she's welcome home anytime and mention a plan to see or call her. Adult daughters often value being treated as a friend as well as a child."},
  {"q": "What is a short Christmas message for a daughter?", "a": "\"Merry Christmas, darling. So proud of you and love you always.\" It fits a text, a gift tag or the inside of a card."},
  {"q": "What can I write for my daughter's first Christmas?", "a": "Something she can read when she's older works well: \"Your first Christmas, and already the best one. We love you more than words. Merry Christmas, little one.\""}]
}
}

XMAS_ARTICLES = {
"boxing-day-2026": {
 "title": "Boxing Day 2026: Date, Bank Holiday and Meaning",
 "meta": "Boxing Day 2026 is Saturday 26 December, so the UK bank holiday moves to Monday 28 December. Here's what Boxing Day means, where it's a holiday and its traditions.",
 "h1": "Boxing Day 2026: Date, Bank Holiday and Meaning",
 "nav": "Boxing Day 2026",
 "intro": "<p>Boxing Day 2026 is on <strong>Saturday 26 December 2026</strong>. Because it falls on a weekend, the official bank holiday in England, Wales, Scotland and Northern Ireland moves to the substitute day, <strong>Monday 28 December 2026</strong>.</p><p>Boxing Day is the day after Christmas, traditionally a holiday in Britain and Commonwealth countries. Below are the dates, where it's a public holiday, where the name comes from and how people spend it.</p>",
 "sections": [
  {"h2": "Boxing Day 2026 at a glance", "html": "<ul><li><strong>Boxing Day:</strong> Saturday 26 December 2026</li><li><strong>UK bank holiday (substitute day):</strong> Monday 28 December 2026, in England and Wales, Scotland and Northern Ireland</li><li><strong>Christmas Day:</strong> Friday 25 December 2026 (also a UK bank holiday)</li><li><strong>St Stephen's Day:</strong> 26 December, the same date, marked in Ireland and many other countries</li><li><strong>Next UK bank holiday:</strong> New Year's Day, Friday 1 January 2027</li></ul><p>The UK dates above come from the official GOV.UK bank holidays list. See <a href=\"/when-is-christmas-2026/\">when is Christmas 2026</a> for the full run of seasonal dates.</p>"},
  {"h2": "Why is the Boxing Day bank holiday on 28 December in 2026?", "html": "<p>In the UK, when a bank holiday falls on a Saturday or Sunday, a weekday \"substitute day\" is given instead. In 2026 Christmas Day is a Friday, so it stays put, but Boxing Day lands on Saturday 26 December. The substitute day is the next working day, Monday 28 December.</p><p>That gives most UK workers a four-day break from Friday 25 to Monday 28 December. Banks, many offices and some public services close on the Monday. Shops are generally free to open, though hours vary, so check before you travel.</p><p>Your entitlement to a paid day off depends on your contract. There is no automatic legal right to bank holidays off in the UK; they can count towards your statutory holiday allowance.</p>"},
  {"h2": "Where is Boxing Day a public holiday?", "html": "<p>Boxing Day is a public holiday in the <strong>United Kingdom</strong> and is widely observed in Commonwealth countries, including <strong>Australia</strong>, <strong>New Zealand</strong> and parts of <strong>Canada</strong>. When 26 December falls on a weekend, substitute arrangements differ by country and, in Australia and Canada, by state or province, so check your local government's holiday list.</p><p>In <strong>Ireland</strong> the same day is <strong>St Stephen's Day</strong>, a public holiday. Many European countries, including Germany, Austria, Poland and the Netherlands, treat 26 December as a \"second Christmas Day\" holiday.</p><p>Boxing Day is <strong>not</strong> a federal holiday in the <strong>United States</strong>, where most businesses reopen on 26 December.</p>"},
  {"h2": "Why is it called Boxing Day?", "html": "<p>The name has nothing to do with the sport. The most widely accepted explanation is that it comes from the \"Christmas box\", a gift of money or goods given to servants, tradespeople and workers in Britain around Christmas. Households that had servants working on Christmas Day often gave them the next day off, with a box to take home to their own families.</p><p>A second strand links it to church alms boxes, where money collected during Advent was shared out among the poor on the day after Christmas. Both ideas point to the same spirit: 26 December as a day for giving to the people who serve you through the year.</p><p>The day became an official bank holiday in England, Wales and Ireland under the Bank Holidays Act 1871. Scotland added Boxing Day as a bank holiday later, in 1974.</p>"},
  {"h2": "St Stephen's Day and the Feast of Stephen", "html": "<p>26 December is also the feast of <strong>St Stephen</strong>, traditionally regarded as the first Christian martyr. The carol <em>Good King Wenceslas</em>, published in 1853, begins on this day: \"Good King Wenceslas looked out, on the Feast of Stephen\". In the carol the king goes out in the snow to help a poor man, which fits neatly with the charitable roots of Boxing Day.</p><p>In Ireland, St Stephen's Day is associated with <strong>Wren Day</strong>, when groups of \"wren boys\" in costume go from house to house with music. The tradition is still kept in some towns, especially in the west and south.</p>"},
  {"h2": "Boxing Day traditions", "html": "<ul><li><strong>Leftovers:</strong> cold turkey, bubble and squeak, and sandwiches made from whatever survived Christmas dinner.</li><li><strong>Boxing Day sales:</strong> for decades one of the busiest shopping days of the year in the UK, Australia and Canada, though much of it has moved online.</li><li><strong>Sport:</strong> a full programme of football matches in England is a long-running Boxing Day tradition, along with horse racing meetings. In Australia, Boxing Day brings the start of the Melbourne Test match and the Sydney to Hobart yacht race.</li><li><strong>Walks:</strong> a long family walk to shake off Christmas dinner, sometimes ending at a pub.</li><li><strong>Visiting:</strong> Boxing Day is often the day for seeing the other side of the family.</li><li><strong>Charity swims:</strong> fancy-dress dips in the sea or a lake, raising money for local causes.</li></ul><p>For more customs, read <a href=\"/christmas-traditions-around-the-world/\">Christmas traditions around the world</a>.</p>"},
  {"h2": "Boxing Day wishes and messages", "html": "<p>A short message is all you need: \"Happy Boxing Day! Hope you're enjoying the leftovers and a well-earned rest.\" If you're thanking someone who works through the holidays, such as a carer, nurse or delivery driver, Boxing Day is the traditional day to do it. Our <a href=\"/merry-christmas-wishes/\">Merry Christmas wishes</a> include messages you can adapt.</p>"}
 ],
 "faqs": [
  {"q": "What date is Boxing Day 2026?", "a": "Boxing Day 2026 is on Saturday 26 December. Because it falls on a Saturday, the UK bank holiday is moved to Monday 28 December 2026."},
  {"q": "Is 28 December 2026 a bank holiday?", "a": "Yes. Monday 28 December 2026 is the substitute bank holiday for Boxing Day in England and Wales, Scotland and Northern Ireland, according to GOV.UK."},
  {"q": "Why is it called Boxing Day?", "a": "It most likely comes from the \"Christmas box\" of money or gifts given to servants and tradespeople on the day after Christmas. Church alms boxes shared with the poor are another suggested origin."},
  {"q": "Is Boxing Day a holiday in the US?", "a": "No. Boxing Day is not a federal holiday in the United States, and most American businesses are open as normal on 26 December."},
  {"q": "Is Boxing Day the same as St Stephen's Day?", "a": "They fall on the same date, 26 December. In Ireland the public holiday is called St Stephen's Day, while in the UK it is called Boxing Day."}]
}
}

XMAS_EXPAND = {
"christmas-wishes-for-mom": {
 "groups": [
  {"heading": "Christmas wishes for Mom from a son", "items": [
   "Merry Christmas, Mom. Everything decent about me, I learned in your kitchen.",
   "You never missed a match, a play or a parents' evening. Merry Christmas to my biggest supporter.",
   "I'm a grown man and I still want your roast potatoes more than any present. Merry Christmas, Mom.",
   "Thanks for putting up with me, Mom. I know it wasn't always easy. Merry Christmas and all my love."]},
  {"heading": "Christmas wishes for Mom from a daughter", "items": [
   "Merry Christmas, Mom. The older I get, the more I realise how much you did for us.",
   "You're my first call for good news and bad news. Merry Christmas to my best friend.",
   "Every Christmas tradition I keep in my own home started with you. Thank you, Mom.",
   "Merry Christmas to the woman I'm slowly turning into, and I couldn't be happier about it."]},
  {"heading": "Christmas messages for a new mom or a mom-to-be", "items": [
   "Merry Christmas to the newest mom I know. This little one is so lucky to have you.",
   "Your first Christmas as a mom! Wishing you a day of cuddles, rest and someone else doing the cooking.",
   "Merry Christmas, Mom-to-be. Next year there'll be a tiny stocking on the mantelpiece.",
   "Thank you for making our baby's first Christmas so full of love. Merry Christmas, Mom."]}
 ],
 "how": {"h2": "How to write a Christmas message to your mom", "html": "<p>Mums tend to keep cards, so a few handwritten lines go a long way. Thank her for something specific, mention a Christmas memory she made for you, and finish with when you'll see her next.</p><ul><li><strong>Name a tradition:</strong> the advent calendar, the same breakfast every Christmas morning, the carols in the car.</li><li><strong>Thank her for this year:</strong> help with the kids, a lift to the station, a long phone call when you needed it.</li><li><strong>If you're apart:</strong> tell her exactly when you'll call on Christmas Day so she can look forward to it.</li><li><strong>For a stepmum or mother-in-law:</strong> keep the warmth and leave out the \"first memory\" lines.</li></ul><p>Writing for Dad too? See <a href=\"/christmas-wishes-for-dad/\">Christmas wishes for Dad</a> and <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What do I write in my mom's Christmas card?", "a": "Wish her a Merry Christmas, thank her for one specific thing from this year and add a favourite Christmas memory. End with love and when you'll next see her."}]
}
}

# ---------------------------------------------------------------- NEW YEAR
NY_LISTS = {
"new-year-wishes-for-son": {
 "section": "wishes", "nav": "For Son",
 "title": "New Year Wishes for Son 2027: {n} Messages from Parents",
 "meta": "New Year wishes for your son for 2027: proud, encouraging and funny messages for a young son, a teenager or an adult son starting a new chapter. Copy and send.",
 "h1": "New Year Wishes for Your Son",
 "intro": "<p>A New Year message to your son is part wish, part pep talk. It's the moment to tell him you're proud of what he did in 2026 and that you believe in whatever he takes on in 2027.</p><p>These wishes cover young sons, teenagers and grown men with jobs and families of their own. Send one at midnight or first thing on 1 January, and add a line about a goal he's mentioned. For more family messages, see <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>",
 "groups": [
  {"heading": "Proud New Year wishes for your son", "items": [
   "Happy New Year, son. I watched you grow so much in 2026. I can't wait to see what 2027 brings you.",
   "Happy New Year to the son who makes me proud without even trying.",
   "Whatever 2027 throws at you, remember you've already handled more than you think. Happy New Year.",
   "You worked hard this year and it showed. Here's to a 2027 that pays you back. Happy New Year, son.",
   "Happy New Year! Being your parent is still the best job I've ever had.",
   "May 2027 bring you good health, good friends and the confidence to go after what you want.",
   "New year, same truth: I'm in your corner, always. Happy New Year, son.",
   "Happy New Year to my boy. Keep your kindness, keep your humour and keep calling home."]},
  {"heading": "Encouraging New Year messages for a son starting something new", "items": [
   "New job, new city, new year. You've got this, son. Happy New Year and good luck.",
   "Exams, interviews, big decisions: 2027 is yours to shape. We're so proud of you already.",
   "Every big thing starts with one brave step. Wishing you a brave and brilliant 2027.",
   "Don't worry about getting it all right this year. Just keep going. Happy New Year, son.",
   "Wherever 2027 takes you, home is one phone call away. Happy New Year.",
   "Happy New Year! I hope this is the year you start believing in yourself as much as we believe in you."]},
  {"heading": "New Year wishes for a young son", "items": [
   "Happy New Year, buddy! You stayed up late, you saw the fireworks, and you're officially one year bigger.",
   "Happy New Year to my favourite little explorer. Let's find lots of new adventures in 2027.",
   "You make every year more fun. Happy New Year, sweetheart.",
   "In 2027 I hope you learn lots, laugh lots and eat at least one vegetable. Happy New Year!",
   "Happy New Year, little man. I love you more than all the fireworks in the sky."]},
  {"heading": "New Year wishes for a teenage son", "items": [
   "Happy New Year, son. No speech, just this: proud of you, love you, here if you need me.",
   "Here's to a 2027 with good grades, good mates and a bedroom floor we can actually see.",
   "Happy New Year! Hope 2027 is the year you finally beat me at something. (It won't be cards.)",
   "Happy New Year. Keep being the person who sticks up for others. It matters more than you know.",
   "New year, new start. Proud of how you handled 2026. Happy New Year, son."]},
  {"heading": "New Year wishes for an adult son", "items": [
   "Happy New Year, son. Wishing you, your partner and the whole family a healthy, happy 2027.",
   "You've turned into a man I admire. Happy New Year, and here's to the next chapter.",
   "Hope 2027 gives you more time off, more sleep and more Sunday lunches at ours.",
   "Happy New Year! Thank you for all the help in 2026. Your dad and I couldn't have managed without you.",
   "However far away you are, we raised a glass to you at midnight. Happy New Year, son.",
   "Happy New Year to my son and the lovely family he's built. You make us very proud."]},
  {"heading": "Short and funny New Year texts for your son", "items": [
   "Happy New Year, son! Love you.",
   "2027 is yours. Go get it.",
   "Proud of you. Happy New Year.",
   "Happy New Year! Same rules apply: text when you get home.",
   "New year, same mum who still worries about you. Happy New Year!",
   "Happy New Year! Your resolution should be calling your parents more. Just a suggestion."]}
 ],
 "how": {"h2": "How to write a New Year message to your son", "html": "<p>New Year is about the future, so the best messages to a son look forward. Mention one thing you were proud of in 2026, then one thing you're excited for him to do in 2027.</p><ul><li><strong>Look back briefly:</strong> one achievement or one hard time he got through.</li><li><strong>Look ahead:</strong> wish him luck with a specific plan, such as a new job, a move or exams.</li><li><strong>Remind him he's supported:</strong> \"we're always here\" means more than a long list of wishes.</li><li><strong>Time it right:</strong> teenagers out celebrating may prefer a short text on the morning of 1 January.</li></ul><p>Also see <a href=\"/new-years-eve-wishes/\">New Year's Eve wishes</a> if you want to send something before midnight.</p>"},
 "faqs": [
  {"q": "What should I write to my son for New Year?", "a": "Tell him one thing you were proud of in 2026 and wish him luck with something he's planning for 2027. For example: \"Proud of how hard you worked this year. Wishing you the best of luck with the new job in 2027.\""},
  {"q": "What is a short New Year message for a son?", "a": "\"Happy New Year, son. Proud of you and love you.\" It works as a text or a message on social media."},
  {"q": "How do I wish my adult son a Happy New Year?", "a": "Wish him and his household a happy, healthy 2027, thank him for anything he helped with this year and suggest a time to get together soon."}]
},
"new-year-wishes-for-daughter": {
 "section": "wishes", "nav": "For Daughter",
 "title": "New Year Wishes for Daughter 2027: {n} Loving Messages",
 "meta": "New Year wishes for your daughter for 2027: loving, encouraging and funny messages for a little girl, a teenage daughter or a grown-up daughter. Copy and send.",
 "h1": "New Year Wishes for Your Daughter",
 "intro": "<p>New Year wishes for a daughter work best when they mix pride and hope: pride in the year she's just had and hope for everything she's planning next. Below are messages for every age, ready to text at midnight or write in a card.</p><p>Add one detail that's hers alone, like the course she started or the friend she made. For wishes for the rest of the household, browse <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>",
 "groups": [
  {"heading": "Loving New Year wishes for your daughter", "items": [
   "Happy New Year, darling. Watching you grow this year has been the best part of 2026.",
   "May 2027 be as kind to you as you are to everyone else. Happy New Year, sweetheart.",
   "Happy New Year to my daughter, my pride and my favourite person to celebrate with.",
   "Every year with you is a gift. Here's to another one. Happy New Year, my girl.",
   "Happy New Year! I hope 2027 brings you closer to every dream you've told me about.",
   "Whatever this year holds, you'll never face it alone. Happy New Year, love.",
   "Happy New Year to the daughter who makes our family laugh harder and love better.",
   "My only New Year wish is for you to see yourself the way we see you. Happy 2027."]},
  {"heading": "Encouraging New Year messages for your daughter", "items": [
   "New year, new chances. Go after them, darling. We're cheering you on.",
   "Be brave in 2027. Say yes to the things that scare you a little. Happy New Year.",
   "You don't have to have everything figured out. You just have to take the next step. Happy New Year.",
   "Happy New Year! I can't wait to watch you shine in whatever you choose next.",
   "Wishing you a 2027 full of good decisions, good people and good luck when you need it.",
   "You've already proved you can do hard things. 2027 is going to be your year."]},
  {"heading": "New Year wishes for a little girl", "items": [
   "Happy New Year, sweetie! You were the brightest sparkle in our fireworks.",
   "Happy New Year to my favourite dancer, artist and bedtime-story critic.",
   "This year let's go on more adventures, bake more cakes and read more books. Happy New Year!",
   "I love you more than every star in the New Year sky. Happy New Year, princess.",
   "You're one year bigger and one year more wonderful. Happy New Year, darling."]},
  {"heading": "New Year wishes for a teenage daughter", "items": [
   "Happy New Year, love. Proud of you, always, even when you roll your eyes at me.",
   "Here's to a 2027 with good friends, fewer exams and much less drama. Happy New Year.",
   "Happy New Year! Remember: you can tell me anything this year. Anything.",
   "New year, same rule: text me when you get there. Love you. Happy New Year.",
   "Happy New Year to the girl who handled 2026 like a pro. Can't wait to see your 2027."]},
  {"heading": "New Year wishes for an adult daughter", "items": [
   "Happy New Year, darling. Wishing you, your partner and the little ones a joyful 2027.",
   "You've become such a strong, kind woman. Happy New Year, and here's to your best year yet.",
   "Hope 2027 brings you rest, success at work and more time for the things you love.",
   "Happy New Year! Thank you for being my daughter and, these days, my good friend.",
   "Wherever you rang in the New Year, know we were thinking of you at midnight. Happy 2027.",
   "Happy New Year to my daughter and her wonderful family. Come home soon."]},
  {"heading": "Short and funny New Year texts for your daughter", "items": [
   "Happy New Year, darling! Love you lots.",
   "2027 looks good on you.",
   "So proud of you. Happy New Year.",
   "Happy New Year! Your resolution: borrow fewer of my clothes.",
   "Happy New Year to the only person allowed to steal my chips."]}
 ],
 "how": {"h2": "How to write a New Year message to your daughter", "html": "<p>Keep it short, warm and pointed towards the year ahead. One sentence about 2026, one about 2027 and a line of love is the classic shape.</p><ul><li><strong>Celebrate her year:</strong> a promotion, a new school, a hard thing she got through.</li><li><strong>Back her plans:</strong> if she's mentioned a goal, name it and say you believe in it.</li><li><strong>Keep it age-appropriate:</strong> sparkle and stars for little girls, short and sincere for teenagers, friend-to-friend for adult daughters.</li><li><strong>Send it when she'll see it:</strong> a midnight text may get lost in the noise, so a morning message on 1 January often lands better.</li></ul><p>Sending to both children? Pair this with <a href=\"/new-year-wishes-for-son/\">New Year wishes for son</a>.</p>"},
 "faqs": [
  {"q": "What should I write to my daughter for New Year?", "a": "Say you're proud of her, mention something she did in 2026 and wish her well for a plan she has in 2027. End with love, for example: \"Happy New Year, darling. Can't wait to see what you do next.\""},
  {"q": "What is a short New Year wish for a daughter?", "a": "\"Happy New Year, darling. So proud of you and love you always.\" It suits a text, a card or a social media post."},
  {"q": "How can I wish my daughter a Happy New Year if we're apart?", "a": "Send a message at midnight in her time zone or first thing on 1 January, tell her you raised a glass to her and set a date for a call or visit."}]
}
}

NY_ARTICLES = {
"new-years-day-2027-bank-holiday": {
 "title": "New Year's Day 2027 Bank Holiday: UK, US and UAE Dates",
 "meta": "New Year's Day 2027 is Friday 1 January, a bank holiday in the UK, a US federal holiday and a public holiday in the UAE. See Scotland's 4 January substitute day.",
 "h1": "New Year's Day 2027 Bank Holiday: UK, US and UAE",
 "nav": "Bank Holiday 2027",
 "intro": "<p>New Year's Day 2027 is on <strong>Friday 1 January 2027</strong>. It is a bank holiday across the UK, a federal holiday in the United States and a public holiday in the United Arab Emirates, so in all three countries most office workers get a three-day weekend from Friday 1 to Sunday 3 January.</p><p>Scotland gets an extra day: the 2 January bank holiday falls on a Saturday in 2027, so it moves to <strong>Monday 4 January 2027</strong>. Here are the official dates, what's usually open and closed, and how to make the most of the break.</p>",
 "sections": [
  {"h2": "New Year's Day 2027 at a glance", "html": "<ul><li><strong>New Year's Eve:</strong> Thursday 31 December 2026 (not a public holiday in the UK, US or UAE)</li><li><strong>New Year's Day:</strong> Friday 1 January 2027</li><li><strong>UK:</strong> bank holiday on Friday 1 January in England and Wales, Scotland and Northern Ireland</li><li><strong>Scotland only:</strong> substitute bank holiday for 2 January on Monday 4 January 2027</li><li><strong>US:</strong> federal holiday on Friday 1 January 2027</li><li><strong>UAE:</strong> public holiday on Friday 1 January 2027; first working day Monday 4 January</li></ul><p>For time zones and the first places to celebrate, see <a href=\"/when-is-new-year-2027/\">when is New Year 2027</a>.</p>"},
  {"h2": "UK bank holidays over New Year 2027", "html": "<p>According to the official GOV.UK bank holidays list, New Year's Day, <strong>Friday 1 January 2027</strong>, is a bank holiday in England and Wales, Scotland and Northern Ireland.</p><p><strong>Scotland</strong> also has a bank holiday on 2 January. In 2027 that date is a Saturday, so the substitute day is <strong>Monday 4 January 2027</strong>. In England, Wales and Northern Ireland, Monday 4 January is a normal working day.</p><p>Just before New Year, the Christmas bank holidays are Friday 25 December 2026 (Christmas Day) and Monday 28 December 2026 (the substitute day for Boxing Day, which falls on a Saturday). That means taking three days of annual leave, 29 to 31 December, turns the whole period from 25 December to 3 January into a ten-day break for many workers in England and Wales.</p><p>Bank holidays are not an automatic legal right to a day off in the UK. Whether you get 1 January off, and whether it's paid, depends on your contract.</p>"},
  {"h2": "Is New Year's Day 2027 a federal holiday in the US?", "html": "<p>Yes. New Year's Day is one of the US federal holidays listed by the Office of Personnel Management (OPM), and in 2027 it falls on <strong>Friday 1 January</strong>. No substitute day is needed because it's already a weekday.</p><p>On a federal holiday you can generally expect federal government offices and most banks to be closed, and the US Postal Service does not make regular deliveries. Stock markets are normally closed on New Year's Day too. Many shops and restaurants open, often with shorter hours, so it's worth checking before you go.</p><p>New Year's Eve, Thursday 31 December 2026, is not a federal holiday. Private employers in the US decide their own holiday policies, so not every worker gets 1 January off.</p>"},
  {"h2": "UAE public holiday for New Year 2027", "html": "<p>In the UAE, New Year's Day is one of the official public holidays. The holiday dates for 2027 reported in August 2026 list <strong>Friday 1 January 2027</strong> as a public holiday, which gives UAE residents a three-day weekend, with the first working day of the year on <strong>Monday 4 January</strong>. Since 2022 the UAE federal government's weekend has been Saturday and Sunday.</p><p>For the private sector, the Ministry of Human Resources and Emiratisation (MoHRE) usually confirms the New Year holiday in December. For 2026, MoHRE announced on 12 December 2025 that Thursday 1 January 2026 would be an official paid holiday for all private-sector employees. Check MoHRE or your employer for the final confirmation for 2027.</p><p>New Year's Eve fireworks in Dubai and Abu Dhabi make 31 December one of the busiest nights of the year, so expect heavy traffic and plan transport early.</p>"},
  {"h2": "What's usually open and closed on New Year's Day", "html": "<ul><li><strong>Usually closed:</strong> government offices, most banks, post offices, schools and many offices.</li><li><strong>Often open with reduced hours:</strong> supermarkets, pharmacies, cafés, restaurants, cinemas and many shopping centres.</li><li><strong>Public transport:</strong> often runs a Sunday or holiday timetable. In London, Transport for London typically runs extra late services after the fireworks on New Year's Eve, so check the network's own announcements.</li><li><strong>Online services:</strong> bank transfers and deliveries may not process until the next working day, which is Monday 4 January 2027 in most places.</li></ul><p>Opening hours change each year, so check the shop or service directly before you set off.</p>"},
  {"h2": "Ideas for the New Year's Day long weekend", "html": "<p>A Friday holiday makes 1 to 3 January a natural long weekend. A few ways to use it:</p><ul><li><strong>A New Year's Day walk:</strong> fresh air after a late night is a tradition in many families.</li><li><strong>Set up your year:</strong> start your 2027 calendar, book leave for the year's bank holidays and pick a resolution. Our guide on <a href=\"/how-to-keep-new-year-resolutions/\">how to keep New Year resolutions</a> can help.</li><li><strong>A slow brunch:</strong> many countries have a lucky dish for the first day of the year. See our <a href=\"/lucky-new-year-foods/\">lucky New Year foods</a>.</li><li><strong>Send your wishes:</strong> if you missed people at midnight, the morning of 1 January is the perfect time. Browse <a href=\"/happy-new-year-wishes/\">Happy New Year wishes</a>.</li></ul>"}
 ],
 "faqs": [
  {"q": "Is 1 January 2027 a bank holiday?", "a": "Yes. Friday 1 January 2027 is a bank holiday in England and Wales, Scotland and Northern Ireland, a federal holiday in the US and a public holiday in the UAE."},
  {"q": "Is 4 January 2027 a bank holiday?", "a": "Only in Scotland. Monday 4 January 2027 is Scotland's substitute bank holiday for 2 January, which falls on a Saturday. In the rest of the UK it is a normal working day."},
  {"q": "Is New Year's Eve 2026 a public holiday?", "a": "No. Thursday 31 December 2026 is not a public holiday in the UK, the US or the UAE, although many businesses close early."},
  {"q": "Do banks close on New Year's Day 2027?", "a": "Most bank branches are closed on Friday 1 January 2027 in the UK and US, and payments may not process until the next working day, Monday 4 January."},
  {"q": "Is New Year's Day a holiday for the private sector in the UAE?", "a": "Yes, in recent years MoHRE has confirmed New Year's Day as a paid holiday for private-sector workers, usually in December. Check MoHRE's announcement for 2027."}]
}
}

NY_EXPAND = {
"new-year-wishes-for-mom": {
 "title": "New Year Wishes for Mom 2027: {n} Heartfelt Messages",
 "groups": [
  {"heading": "Grateful New Year messages for Mom", "items": [
   "Happy New Year, Mom. Thank you for every phone call, every lift and every pep talk in 2026.",
   "The older I get, the more I understand everything you did for us. Happy New Year, Mom.",
   "Happy New Year to the woman who makes every family gathering happen. Let us do the dishes in 2027.",
   "Thank you for being my calm in a busy year. Wishing you a peaceful, healthy 2027, Mom."]},
  {"heading": "New Year wishes for Mom when you're far away", "items": [
   "Happy New Year, Mom. Different time zones, same love. I'll call as soon as you're awake.",
   "I raised a glass to you at midnight, Mom. Counting down to our next visit in 2027.",
   "Miles away, but you're the first person I wanted to wish a Happy New Year. Love you.",
   "Happy New Year, Mom. Put the kettle on in your head, I'll be home before you know it."]},
  {"heading": "New Year wishes for Mom's health and happiness", "items": [
   "Wishing you good health, long walks and plenty of rest in 2027, Mom. You've earned it.",
   "May 2027 give you as much care as you've given everyone else. Happy New Year, Mom.",
   "Here's to a year of fewer worries and more time for yourself. Happy New Year, Mom.",
   "Happy New Year, Mom. My wish for 2027 is simple: you, happy and healthy, at the head of the table."]}
 ],
 "how": {"h2": "How to write a New Year message to your mom", "html": "<p>Mums remember the details, so give her one. Thank her for something she did in 2026, then wish her something she'd actually want in 2027: more rest, a trip she's been planning, time with the grandchildren.</p><ul><li><strong>Keep it personal:</strong> one real memory beats three generic lines.</li><li><strong>If you live apart:</strong> say when you'll call or visit, so the message comes with a plan.</li><li><strong>Time it well:</strong> many mums go to bed before midnight, so a message on the morning of 1 January may be the one she reads first.</li><li><strong>For a mother-in-law or stepmum:</strong> the grateful and health wishes above work especially well.</li></ul><p>For the rest of the family, see <a href=\"/new-year-wishes-for-dad/\">New Year wishes for Dad</a> and <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What do I write to my mom for New Year?", "a": "Thank her for one specific thing from 2026 and wish her something meaningful for 2027, such as good health or a trip she's planning. Add when you'll see or call her next."}]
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
    print("20261204 merged")

# Also applied on 4 Dec 2026 (one-off fix, already in content JSON): shortened the christmas-wishes-for-grandparents
# title to "Christmas Wishes for Grandparents 2026: 26 Messages for Grandma" (was 72 characters).
