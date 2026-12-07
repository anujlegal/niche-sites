"""7 Dec 2026 scheduled run: 3 new pages per site plus one expanded page per site.
All messages are original writing. Decorations history checked against English Heritage; resolution
statistics from Oscarsson et al. (2020, PLOS ONE) and Norcross, Mrykalo and Blagys (2002, Journal of
Clinical Psychology) as reported in the PLOS ONE paper. Weekdays computed with Python. Run once; merges into content JSON."""
import json, os
from additions_20261206 import merge

# ---------------------------------------------------------------- CHRISTMAS
XMAS_LISTS = {
"christmas-wishes-for-grandchildren": {
 "section": "wishes", "nav": "For Grandchildren",
 "title": "Christmas Wishes for Grandchildren 2026: {n} Messages",
 "meta": "Christmas wishes for grandchildren in 2026: loving card messages from Grandma and Grandpa, notes for little ones, teens and grandkids far away, plus short lines.",
 "h1": "Christmas Wishes for Grandchildren",
 "intro": "<p>A lovely Christmas message for a grandchild tells them how much they are loved, mentions something you're proud of or enjoyed together this year and wishes them a happy, exciting Christmas. Below are messages for little ones, older children, teenagers, grown-up grandchildren and grandkids who live far away, plus short lines for cards and gift tags.</p><p>Grandchildren often keep cards from their grandparents for years, so a few warm, personal words really count. Writing to the rest of the family too? Try our <a href=\"/christmas-wishes-for-family/\">Christmas wishes for family</a> and <a href=\"/christmas-wishes-for-kids/\">Christmas wishes for kids</a>.</p>",
 "groups": [
  {"heading": "Loving Christmas wishes for grandchildren", "items": [
   "Merry Christmas to my wonderful grandchild. You make every Christmas brighter just by being here.",
   "Being your grandma is the best present I've ever had. Have the merriest Christmas, sweetheart.",
   "Merry Christmas! Grandpa and I are so proud of the kind, funny person you are.",
   "Of all the lights on the tree, you are still the one that shines the most. Merry Christmas.",
   "Every Christmas with you is my favourite Christmas. Love you to the North Pole and back.",
   "Wishing my precious grandchild a Christmas full of surprises, giggles and far too many sweets.",
   "You've grown so much this year, but you'll always be my little Christmas angel. Merry Christmas.",
   "Merry Christmas to the grandchild who fills our house with noise, joy and wrapping paper."]},
  {"heading": "Christmas messages for little grandchildren", "items": [
   "Merry Christmas, little one! I hope Santa brings everything on your list and a few surprises too.",
   "Have you been good this year? Grandma thinks you've been the very best. Merry Christmas!",
   "Happy first Christmas, darling baby. You are the best gift our family has ever been given.",
   "I can't wait to see your face when you open your presents. Merry Christmas, my little star.",
   "Leave an extra carrot for Rudolph from Grandpa. Merry Christmas, sweet pea!",
   "Merry Christmas to my favourite snowman builder and cookie decorator.",
   "Sending you a giant Christmas hug and a sleigh full of kisses. Love, Grandma and Grandpa."]},
  {"heading": "Christmas wishes for teenage and grown-up grandchildren", "items": [
   "Merry Christmas! I know you're far too cool for soppy cards, but I'm proud of you anyway.",
   "Watching you grow into such a thoughtful young person has been a joy. Have a wonderful Christmas.",
   "Merry Christmas to my grandchild, my tech support and my favourite person to chat with.",
   "Good luck with your exams in the new year. For now, rest, eat well and enjoy Christmas.",
   "You'll always be welcome at our table, however grown-up you get. Merry Christmas, love.",
   "Merry Christmas to my grown-up grandchild. Thank you for still making time for your old grandparents.",
   "Seeing you build your own life makes me so proud. Wishing you a joyful Christmas and a brilliant new year."]},
  {"heading": "Christmas wishes for grandchildren far away", "items": [
   "Miles may be between us this Christmas, but you're right at the centre of my heart. Merry Christmas.",
   "I'll be thinking of you when we light the candles on Christmas Eve. Can't wait for our video call!",
   "This parcel has travelled a long way, just like my love. Merry Christmas, darling.",
   "Our tree has your handmade decoration right at the front. Merry Christmas from far away.",
   "Counting the days until I can hug you again. Until then, have the happiest Christmas.",
   "Merry Christmas! Save me a slice of cake and a big hug for next time we're together."]},
  {"heading": "Christian Christmas blessings for grandchildren", "items": [
   "May the love of baby Jesus fill your heart this Christmas and always. God bless you, sweetheart.",
   "I thank God for you every day, and especially at Christmas. Merry Christmas, my precious grandchild.",
   "Praying that you grow in wisdom, kindness and faith in the year ahead. Merry Christmas.",
   "May the star that guided the wise men guide you through every year of your life. Merry Christmas.",
   "You are one of God's greatest gifts to our family. Wishing you a blessed Christmas."]},
  {"heading": "Short Christmas messages for grandkids' cards and tags", "items": [
   "Merry Christmas, my darling grandchild!",
   "Love you lots. Merry Christmas! Grandma x",
   "To my favourite elf. Love, Grandpa.",
   "Have a magical Christmas, sweetheart.",
   "So proud of you. Merry Christmas!",
   "Big hugs and Christmas kisses.",
   "Merry Christmas from your biggest fans."]}
 ],
 "how": {"h2": "How to write a Christmas card to your grandchild", "html": "<p>Children treasure cards from grandparents, and older grandchildren often keep them for years. A few simple ideas help yours stand out.</p><ul><li><strong>Match the age:</strong> young children love a mention of Santa, reindeer or a funny drawing, while teens prefer a short, sincere line that isn't too soppy.</li><li><strong>Mention a memory:</strong> baking together, a holiday or a football match makes the card personal.</li><li><strong>Say you're proud:</strong> name one thing they did this year, such as learning to swim or starting a new school.</li><li><strong>Write clearly for early readers:</strong> use short words and big handwriting so they can read it themselves.</li><li><strong>Add a family tradition:</strong> a sticker, a pound coin taped inside or a little poem each year becomes something they look forward to.</li></ul><p>Writing to your own children as well? See <a href=\"/christmas-wishes-for-son/\">Christmas wishes for son</a> and <a href=\"/christmas-wishes-for-daughter/\">Christmas wishes for daughter</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to a grandchild?", "a": "Tell them you love them, mention something you're proud of and wish them a happy Christmas. For example: \"Merry Christmas, sweetheart. Grandpa and I are so proud of the kind, funny person you are.\""},
  {"q": "What is a short Christmas message for grandkids?", "a": "\"Love you lots. Merry Christmas! Grandma x\" or \"To my favourite elf, Merry Christmas!\" Short lines like these fit easily on gift tags."},
  {"q": "What do you write to a grandchild who lives far away at Christmas?", "a": "Remind them you're thinking of them and look ahead to the next visit: \"Miles may be between us this Christmas, but you're right at the centre of my heart. Can't wait for our video call!\""},
  {"q": "How do you write a Christmas card to a teenage grandchild?", "a": "Keep it short, warm and not too sentimental. Mention their interests or a goal for the new year, such as exams or a new job, and tell them you're proud of them."}]
},
"christmas-wishes-for-students": {
 "section": "wishes", "nav": "For Students",
 "title": "Christmas Wishes for Students 2026: {n} Messages From Teachers",
 "meta": "Christmas wishes for students from teachers in 2026: messages for the whole class, notes for young pupils and older students, and short lines for cards and certificates.",
 "h1": "Christmas Wishes for Students From Teachers",
 "intro": "<p>A good Christmas message for students thanks them for their hard work this term, praises something specific about the class and wishes them a restful, happy holiday. Below are messages for the whole class, young pupils, secondary and college students, students who have struggled this term and short lines for cards and certificates.</p><p>Many teachers write a line on each child's card or on a class certificate before the Christmas break, and these notes often mean more to students than you'd expect. If your students are writing back, point them to our <a href=\"/christmas-wishes-for-teachers/\">Christmas wishes for teachers</a>.</p>",
 "groups": [
  {"heading": "Christmas messages for the whole class", "items": [
   "Merry Christmas, everyone! Thank you for a fantastic first term. I've loved every minute of teaching you.",
   "You've worked so hard this term. Now it's time to rest, have fun and eat too many mince pies.",
   "To the kindest, chattiest, cleverest class in the school: have a wonderful Christmas.",
   "Thank you for making our classroom such a happy place this year. See you all in January!",
   "I'm so proud of how much you've grown since September. Merry Christmas and enjoy the break.",
   "Happy holidays to my brilliant class. Remember to read, rest and be kind over Christmas.",
   "Merry Christmas! You've made this term fun, noisy and full of surprises in the best way.",
   "Wishing every one of you a cosy, happy Christmas and a fresh start in the new year."]},
  {"heading": "Christmas wishes for young pupils", "items": [
   "Merry Christmas, superstar! You've been a brilliant helper in class this term.",
   "Have a lovely Christmas! I hope Santa knows how hard you've worked on your reading.",
   "Well done for being so kind to your friends this term. Merry Christmas!",
   "I loved your nativity costume. Have a sparkly, snowy, happy Christmas!",
   "You've learned so much this term. Have a jolly Christmas with your family.",
   "Merry Christmas! Don't forget to leave a mince pie out on Christmas Eve.",
   "You made me smile every single day this term. Have a magical Christmas."]},
  {"heading": "Christmas messages for secondary and college students", "items": [
   "Merry Christmas. Your effort this term hasn't gone unnoticed. Rest up and come back ready to shine.",
   "Enjoy the holidays. Revise a little, sleep a lot and spend time with the people you love.",
   "You've asked brilliant questions this term. Keep that curiosity going. Merry Christmas.",
   "Exams can wait a few days. Have a proper break and a very merry Christmas.",
   "Thank you for your energy and your ideas in class. Wishing you a peaceful Christmas.",
   "It's been a pleasure watching you grow in confidence this term. Have a great holiday.",
   "Merry Christmas to a student who never gives up. Next term is going to be a great one."]},
  {"heading": "Encouraging Christmas wishes for students who struggled this term", "items": [
   "I know this term hasn't been easy, but I've seen how hard you've tried. Merry Christmas.",
   "Every small step you took this term counts. I'm proud of you. Have a restful Christmas.",
   "Use this break to recharge. You're capable of more than you think, and I'll be cheering you on.",
   "Thank you for not giving up. Wishing you a calm, happy Christmas and a fresh start in January.",
   "You are always welcome in my classroom. Have a lovely Christmas and come back with a smile."]},
  {"heading": "Christmas blessings for students at a faith school", "items": [
   "May the joy of Jesus' birth fill your home this Christmas. God bless you and your family.",
   "Praying for a peaceful and happy Christmas for you all. Thank you for a wonderful term.",
   "May the light of Christmas guide you into a bright and blessed new year.",
   "Wishing you the peace that the angels sang about on that first Christmas night."]},
  {"heading": "Short Christmas messages for student cards", "items": [
   "Merry Christmas! Thank you for a great term.",
   "Have a well-earned rest. Merry Christmas!",
   "So proud of you. Happy holidays!",
   "Merry Christmas to a brilliant student.",
   "Rest, read and have fun. See you in January!",
   "Wishing you a jolly Christmas break.",
   "Keep shining. Merry Christmas!"]}
 ],
 "how": {"h2": "How to write Christmas messages for students", "html": "<p>Teachers write dozens of cards in December, so a simple system saves time while keeping each note personal.</p><ul><li><strong>Start with a template line:</strong> \"Merry Christmas and thank you for a great term\" works for everyone.</li><li><strong>Add one specific detail:</strong> a piece of work, a kind act or progress in reading or maths. This is the part students remember.</li><li><strong>Keep it inclusive:</strong> if some students don't celebrate Christmas, \"Happy holidays\" or \"Enjoy the winter break\" works well alongside Christmas cards.</li><li><strong>Stay professional:</strong> keep messages warm but school-appropriate, and follow your school's policy on cards and gifts.</li><li><strong>Look ahead:</strong> a line about next term gives students something to look forward to.</li></ul><p>Need wording for colleagues too? See <a href=\"/christmas-wishes-for-coworkers/\">Christmas wishes for coworkers</a> and <a href=\"/short-christmas-wishes/\">short Christmas wishes</a>.</p>"},
 "faqs": [
  {"q": "What should a teacher write in a Christmas card to students?", "a": "Thank them for their effort, mention one specific thing they did well and wish them a restful holiday. For example: \"Merry Christmas! I've loved seeing your confidence grow this term. Enjoy the break.\""},
  {"q": "What is a short Christmas message for students?", "a": "\"Merry Christmas! Thank you for a great term\" or \"Rest, read and have fun. See you in January!\" are short enough for a card, sticker or certificate."},
  {"q": "How do I wish my class a merry Christmas?", "a": "Write or say a message to the whole class that praises how they've grown and wishes them a happy break: \"I'm so proud of how much you've grown since September. Merry Christmas and enjoy the holidays.\""},
  {"q": "Should teachers say Merry Christmas or Happy Holidays to students?", "a": "Either is fine. Many teachers use \"Merry Christmas\" for students who celebrate it and \"Happy holidays\" for a mixed class, so that every child feels included."}]
}
}

XMAS_ARTICLES = {
"when-to-take-down-christmas-decorations": {
 "title": "When to Take Down Christmas Decorations 2027: Twelfth Night",
 "meta": "When to take down Christmas decorations: Twelfth Night is 5 January 2027 (some say 6 January), and older tradition says Candlemas on 2 February. Dates and history.",
 "h1": "When to Take Down Christmas Decorations",
 "nav": "Taking Down Decorations",
 "intro": "<p>Tradition says you should take down your Christmas decorations on <strong>Twelfth Night</strong>, the end of the twelve days of Christmas. Most people count Twelfth Night as the evening of <strong>Tuesday 5 January 2027</strong>, though some families wait until Epiphany on <strong>Wednesday 6 January 2027</strong>. An older medieval custom kept greenery up until <strong>Candlemas on 2 February</strong>.</p><p>Below we explain why Twelfth Night became the usual date, the superstitions around leaving decorations up, the Candlemas tradition and some practical tips for packing everything away. For the full meaning of the season, read our guide to <a href=\"/twelve-days-of-christmas-meaning/\">the twelve days of Christmas</a>.</p>",
 "sections": [
  {"h2": "Key dates for taking down decorations in 2027", "html": "<ul><li><strong>Twelfth Night:</strong> evening of Tuesday 5 January 2027 (the most common date)</li><li><strong>Epiphany:</strong> Wednesday 6 January 2027, the day the church remembers the visit of the wise men</li><li><strong>Candlemas:</strong> Tuesday 2 February 2027, the older end of the Christmas season in medieval England</li><li><strong>Orthodox Christmas:</strong> 7 January, so many Orthodox Christian families keep decorations up a little longer</li></ul><p>Christmas Day 2026 falls on a Friday, so the twelve days run from 25 December 2026 to 5 January 2027.</p>"},
  {"h2": "Why Twelfth Night?", "html": "<p>The twelve days of Christmas begin on Christmas Day and end on the twelfth night, which is why the period has been celebrated for centuries with feasts, games and Twelfth Night cakes. Once the twelve days were over, everyday life and work began again, and the decorations came down.</p><p>The confusion over 5 or 6 January comes from how you count. If Christmas Day is the first day, the twelfth night is the evening of 5 January, the eve of Epiphany. Some people count the nights after Christmas instead and arrive at 6 January. Both dates are widely used, and the Church of England marks Epiphany on 6 January.</p>"},
  {"h2": "Is it bad luck to leave decorations up?", "html": "<p>A popular superstition says that leaving Christmas decorations up after Twelfth Night brings bad luck for the year ahead, and that anyone who misses the date should leave them up all year. According to English Heritage, this idea is actually a modern take on the tradition.</p><p>Historian Dr Michael Carter, quoted by English Heritage, says the belief may come from a much older medieval notion: that greenery left up after Candlemas Eve would become home to goblins. Either way, it's folklore rather than fact, so there's no need to panic if your tree is still up on 7 January.</p>"},
  {"h2": "The Candlemas tradition", "html": "<p>Candlemas falls on 2 February, 40 days after Christmas, and celebrates the presentation of Jesus at the Temple. English Heritage notes that it was observed as the official end of Christmas in medieval England, and that there is good evidence of decorations being kept up until the evening before Candlemas.</p><p>The 17th-century poet Robert Herrick wrote about this custom in his poem \"Ceremony Upon Candlemas Eve\", which describes taking down the holly, ivy and mistletoe. Decorations then were mostly evergreen branches rather than baubles and tinsel, so keeping them up for weeks was easier than it sounds.</p>"},
  {"h2": "When do other countries take decorations down?", "html": "<ul><li><strong>UK and Ireland:</strong> Twelfth Night (5 or 6 January) is the usual date.</li><li><strong>US:</strong> there's no single tradition. Many families take decorations down on New Year's Day or the first weekend of January, while others wait for Epiphany.</li><li><strong>Spain and Latin America:</strong> Three Kings' Day on 6 January is a major celebration with gifts, so decorations usually stay up until afterwards.</li><li><strong>Orthodox countries:</strong> Christmas is celebrated on 7 January, so decorations often stay up until mid-January.</li></ul><p>Read more in our guide to <a href=\"/christmas-traditions-around-the-world/\">Christmas traditions around the world</a>.</p>"},
  {"h2": "Tips for taking down and storing decorations", "html": "<ul><li><strong>Make it a family event:</strong> put on Christmas music one last time and give everyone a job.</li><li><strong>Wrap fragile baubles:</strong> use tissue paper, egg boxes or old jumpers, and label the box.</li><li><strong>Wind lights around card:</strong> wrapping fairy lights around a piece of cardboard stops tangles next year.</li><li><strong>Recycle your real tree:</strong> many local councils collect real trees in January or have drop-off points. Remove all tinsel and decorations first.</li><li><strong>Note what to replace:</strong> a quick list of broken lights or missing hooks makes next December easier.</li></ul><p>Still in the festive mood? See <a href=\"/boxing-day-2026/\">Boxing Day 2026</a> and <a href=\"/christmas-eve-traditions/\">Christmas Eve traditions</a>.</p>"}
 ],
 "faqs": [
  {"q": "When should you take down Christmas decorations in 2027?", "a": "Traditionally on Twelfth Night, which most people count as the evening of Tuesday 5 January 2027. Some families wait until Epiphany on Wednesday 6 January."},
  {"q": "Is Twelfth Night on 5 or 6 January?", "a": "Most people count it as the evening of 5 January, because Christmas Day is the first of the twelve days. Others count from 26 December and use 6 January. Both are common."},
  {"q": "Is it bad luck to leave Christmas decorations up after Twelfth Night?", "a": "It's a popular superstition, but English Heritage describes it as a modern idea. In medieval England, decorations were often kept up until Candlemas on 2 February."},
  {"q": "When is Candlemas 2027?", "a": "Candlemas is on Tuesday 2 February 2027. It falls 40 days after Christmas and was once the official end of the Christmas season in England."},
  {"q": "Can I take my Christmas tree down before New Year?", "a": "Yes, there's no rule. Many people take decorations down early, especially if a real tree is dropping needles, while tradition-minded families wait for Twelfth Night."}]
}
}

XMAS_EXPAND = {
"christmas-wishes-for-husband": {
 "title": "Christmas Wishes for Husband 2026: {n} Loving Messages",
 "groups": [
  {"heading": "Christmas wishes for your husband from you and the kids", "items": [
   "Merry Christmas to the best husband and the best dad. The kids and I are so lucky to have you.",
   "From all of us: thank you for the bike assembly, the late-night wrapping and the endless patience. We love you.",
   "Merry Christmas, love. Watching you with our children is the best part of my year.",
   "The kids wanted me to say you're the best at building forts. I'd add that you're the best at everything else too.",
   "Merry Christmas to the man who makes our house a home. Love from your favourite people.",
   "You make Christmas magic for all of us. This year, I hope we make some for you."]},
  {"heading": "Christmas wishes for a husband after a hard year", "items": [
   "This year tested us, but we're still standing side by side. Merry Christmas, my love.",
   "Thank you for holding my hand through every hard day. I couldn't have done it without you.",
   "Whatever came our way this year, you never stopped making me laugh. Merry Christmas.",
   "We've earned a peaceful Christmas, you and I. Here's to rest, joy and a kinder new year.",
   "You were my calm in a stormy year. Merry Christmas to my rock and my best friend.",
   "Next year is ours. Merry Christmas, darling. I love you more than ever."]}
 ],
 "how": {"h2": "How to write a Christmas message to your husband", "html": "<p>After years together, it's easy to write \"Love you, Merry Christmas\" and leave it there. A little extra thought makes his card one he keeps.</p><ul><li><strong>Name one moment from this year:</strong> a trip, a hard day he helped with or a joke only you two share.</li><li><strong>Thank him for something ordinary:</strong> making the coffee, doing the school run or always fixing the Wi-Fi. Everyday thanks feels personal.</li><li><strong>Look ahead:</strong> mention one plan for next year, such as a holiday or a regular date night.</li><li><strong>Mix romance and humour:</strong> a sweet line followed by a gentle tease sounds like real life.</li><li><strong>Hide a note:</strong> tuck a second message in his stocking or coat pocket for him to find later.</li></ul><p>Looking for more romantic wording? See <a href=\"/christmas-wishes-for-wife/\">Christmas wishes for wife</a> and <a href=\"/merry-christmas-and-happy-new-year-wishes/\">Merry Christmas and Happy New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a heartfelt Christmas message for a husband after a difficult year?", "a": "\"This year tested us, but we're still standing side by side. Merry Christmas, my love.\" Acknowledge the hard times briefly, then thank him and look ahead together."}]
}
}

# ---------------------------------------------------------------- NEW YEAR
NY_LISTS = {
"new-year-whatsapp-messages": {
 "section": "messages", "nav": "WhatsApp Messages",
 "title": "Happy New Year WhatsApp Messages 2027: {n} to Send",
 "meta": "Happy New Year WhatsApp messages for 2027: short texts, family group messages, funny lines, status ideas and midnight messages to send friends on 1 January.",
 "h1": "Happy New Year WhatsApp Messages 2027",
 "intro": "<p>The best Happy New Year WhatsApp message is short, warm and easy to read on a phone screen: a greeting, a wish for 2027 and, for close friends, one personal touch. Below are short texts, messages for family groups, funny lines, midnight messages, status ideas and slightly longer notes for the people who matter most.</p><p>Add an emoji or two and your messages are ready to copy. For more options, see our <a href=\"/happy-new-year-2027-wishes/\">Happy New Year 2027 wishes</a> and <a href=\"/short-new-year-wishes/\">short New Year wishes</a>.</p>",
 "groups": [
  {"heading": "Short Happy New Year WhatsApp messages", "items": [
   "Happy New Year! 🎉 Wishing you a brilliant 2027.",
   "Cheers to 2027! Hope it's your best year yet. 🥂",
   "Happy New Year! Thanks for being in my life. ❤️",
   "New year, same great friend. Happy 2027!",
   "Sending love and good vibes for 2027. ✨",
   "Happy New Year! Let's make 2027 a good one.",
   "Wishing you health, joy and lots of laughs in 2027.",
   "2027 is here! Happy New Year to you and yours. 🎆",
   "May 2027 be kind to you. Happy New Year!"]},
  {"heading": "New Year messages for WhatsApp family groups", "items": [
   "Happy New Year, family! Thank you for all the love, chaos and group chat memes in 2026. ❤️",
   "Wishing every single one of you a healthy, happy 2027. Can't wait for our next get-together.",
   "Happy New Year to the best family group on WhatsApp. Please keep the good morning flowers coming in 2027. 🌸",
   "Here's to more Sunday lunches, more birthdays and more time together in 2027. Love you all.",
   "From our house to yours: Happy New Year! May 2027 bring us closer, even when we're miles apart.",
   "Happy New Year, everyone! Whoever is hosting next, I'm bringing dessert. 🎂",
   "Grateful for this family every day of the year. Happy 2027, my loves."]},
  {"heading": "Funny New Year WhatsApp messages", "items": [
   "Happy New Year! My resolution is to reply to WhatsApp messages faster. Starting in February.",
   "2027 me: organised, rested, hydrated. 2026 me: reading this at 2am. Happy New Year!",
   "Happy New Year! Don't forget to write 2027 on everything. You'll get it right by March.",
   "Wishing you a year with full battery, strong Wi-Fi and no blue ticks left on read. 😂",
   "New year, new me? No, same me, slightly better snacks. Happy New Year!",
   "This is your official reminder that you can now say \"see you next year\" about tomorrow. Happy New Year! 🎉",
   "Happy New Year! May your group chats be fun and your notifications be few."]},
  {"heading": "Midnight messages for New Year's Eve", "items": [
   "It's midnight! Happy New Year! 🎆 Wish I was there to give you a hug.",
   "First message of 2027 goes to you. Happy New Year!",
   "The fireworks are going off and I'm thinking of you. Happy New Year, my friend.",
   "Countdown done! Here's to 365 new chances. Happy 2027! 🥳",
   "Happy New Year from the other side of the world. It's already 2027 here, and it's looking good. 🌏",
   "Midnight hug sent by WhatsApp. Happy New Year! 🤗"]},
  {"heading": "New Year WhatsApp status ideas", "items": [
   "Hello 2027. Be gentle. ✨",
   "Chapter 2027 starts now. 📖",
   "Grateful for 2026, ready for 2027.",
   "New year, same heart, bigger dreams.",
   "365 new days. Let's go. 🚀",
   "Out with the old, in with the cake. 🎂"]},
  {"heading": "Heartfelt New Year messages for close friends", "items": [
   "Happy New Year! Thank you for every voice note, every late-night chat and every time you checked in on me this year. I'm so lucky to have you.",
   "2026 had its ups and downs, but you were there for all of it. Wishing you the happiest 2027, my dear friend.",
   "I hope 2027 gives you everything you've been working for, and plenty of rest along the way. Happy New Year, love.",
   "Whatever this year brings, I'm only ever a message away. Happy New Year to my favourite person to text.",
   "Happy New Year! Let's promise to actually make those plans we keep talking about. Coffee in January?"]}
 ],
 "how": {"h2": "How to send New Year wishes on WhatsApp", "html": "<p>WhatsApp is busy at midnight on New Year's Eve, so a little planning helps your messages land well.</p><ul><li><strong>Personalise the first line:</strong> add the person's name or a nickname so it doesn't look like a forward.</li><li><strong>Use broadcast lists carefully:</strong> a broadcast list sends a message to each contact separately, which feels more personal than a big group, but only people who have saved your number receive it.</li><li><strong>Keep it short:</strong> one to three lines is easy to read in a crowded notification bar.</li><li><strong>Mind time zones:</strong> for friends abroad, send your message when it's midnight where they are.</li><li><strong>Add a voice note for family:</strong> a ten-second \"Happy New Year\" from you means more to parents and grandparents than any text.</li></ul><p>Messaging family? See <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a> and <a href=\"/funny-new-year-wishes/\">funny New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a good Happy New Year WhatsApp message?", "a": "Short and warm works best: \"Happy New Year! 🎉 Wishing you a brilliant 2027.\" For close friends, add a personal line, such as thanking them for something this year."},
  {"q": "What should I put on my WhatsApp status for New Year?", "a": "Short lines suit a status best, such as \"Hello 2027. Be gentle\", \"Chapter 2027 starts now\" or \"Grateful for 2026, ready for 2027.\""},
  {"q": "How do I send a New Year message to many people on WhatsApp?", "a": "Use a broadcast list, which sends the message to each contact individually. Only contacts who have saved your number will receive it, and adding a name to each message still feels more personal."},
  {"q": "What is a funny New Year message for WhatsApp?", "a": "\"Wishing you a year with full battery, strong Wi-Fi and no blue ticks left on read\" is a light, relatable line most friends will enjoy."}]
},
"new-year-wishes-for-in-laws": {
 "section": "wishes", "nav": "For In-Laws",
 "title": "New Year Wishes for In-Laws 2027: {n} Warm Messages",
 "meta": "New Year wishes for in-laws in 2027: messages for your mother-in-law, father-in-law, brother and sister-in-law, plus thank-you notes and short card lines.",
 "h1": "New Year Wishes for In-Laws",
 "intro": "<p>A good New Year message for your in-laws thanks them for welcoming you into the family, wishes them health and happiness in 2027 and, if you're close, mentions something you're looking forward to doing together. Below are wishes for your mother-in-law, father-in-law, both in-laws together, brothers and sisters-in-law, plus short lines for cards and texts.</p><p>A thoughtful message is an easy way to strengthen the relationship at the start of the year. For the rest of the family, see <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a> and <a href=\"/new-year-wishes-for-grandparents/\">New Year wishes for grandparents</a>.</p>",
 "groups": [
  {"heading": "New Year wishes for your mother-in-law", "items": [
   "Happy New Year to the best mother-in-law I could ask for. Thank you for treating me like one of your own.",
   "Wishing you a 2027 full of good health, happy days and plenty of time with the grandchildren.",
   "Thank you for raising the person I love most. Happy New Year, and here's to many more family dinners.",
   "Happy New Year! I'm still working on your roast potato recipe. Maybe 2027 is the year I get it right.",
   "May the new year bring you as much kindness as you show everyone around you. Happy New Year.",
   "Happy New Year to a wonderful mother-in-law and an even better friend.",
   "Wishing you peace, joy and lots of reasons to smile in 2027."]},
  {"heading": "New Year wishes for your father-in-law", "items": [
   "Happy New Year! Thank you for your advice, your stories and your terrible jokes. I wouldn't change any of it.",
   "Wishing you a healthy, relaxing 2027 with plenty of time for your garden, your golf and your grandkids.",
   "Happy New Year to a father-in-law who made me feel welcome from the very first handshake.",
   "Here's to another year of DIY projects together. I'll bring the tea, you bring the tools.",
   "May 2027 bring you good health, good company and your team at the top of the table.",
   "Happy New Year! Thank you for always being there when we need a hand."]},
  {"heading": "New Year wishes for both in-laws", "items": [
   "Happy New Year to my wonderful in-laws. Thank you for making me part of your family.",
   "Wishing you both a year of good health, lovely holidays and lots of happy moments together.",
   "Thank you for all your support this year. We're so lucky to have you. Happy New Year!",
   "Happy New Year! We can't wait to spend more time with you in 2027.",
   "To the best in-laws: may 2027 be as warm and generous as you are.",
   "Happy New Year to the two people who raised my favourite person. Love you both.",
   "Wishing you a peaceful, joyful 2027. Thank you for every meal, every lift and every kind word."]},
  {"heading": "New Year wishes for brother-in-law and sister-in-law", "items": [
   "Happy New Year to my sister-in-law and partner in crime. Here's to more shopping trips and gossip in 2027.",
   "Happy New Year, brother-in-law! May 2027 bring you success, good health and a better fantasy football team.",
   "So glad to call you family. Wishing you a brilliant 2027.",
   "Happy New Year! Thank you for making family gatherings so much fun.",
   "Wishing you and your family a happy, healthy and adventurous 2027.",
   "Here's to another year of being the fun aunt and uncle together. Happy New Year!",
   "Happy New Year to the sister I gained when I got married. 2027 is going to be our year.",
   "Thanks for always taking my side in family debates, brother-in-law. Happy New Year!",
   "Wishing you a calm, happy 2027 and fewer late nights with the little ones. Happy New Year!"]},
  {"heading": "Short New Year messages for in-laws", "items": [
   "Happy New Year! Love from both of us.",
   "Wishing you a healthy, happy 2027.",
   "So grateful for you. Happy New Year!",
   "Cheers to another year as family.",
   "Happy 2027 to the best in-laws.",
   "Peace and joy to you in the new year.",
   "Happy New Year! See you soon."]}
 ],
 "how": {"h2": "How to write a New Year message to your in-laws", "html": "<p>In-law relationships can range from close friendship to polite and careful, so match your message to the relationship you have.</p><ul><li><strong>Thank them for something specific:</strong> help with childcare, a lovely Christmas dinner or advice on a move.</li><li><strong>Mention their child warmly:</strong> \"thank you for raising such a wonderful person\" is one of the kindest things an in-law can hear.</li><li><strong>Keep humour gentle:</strong> light jokes about cooking or football are safe; avoid anything about family disagreements.</li><li><strong>Sign from both of you:</strong> a joint message from you and your partner feels inclusive, but adding your own line makes it personal.</li><li><strong>Suggest a plan:</strong> a Sunday lunch or a day trip in 2027 shows you want to spend time together.</li></ul><p>Writing to parents too? See <a href=\"/new-year-wishes-for-mom/\">New Year wishes for Mom</a> and <a href=\"/new-year-wishes-for-dad/\">New Year wishes for Dad</a>.</p>"},
 "faqs": [
  {"q": "What do you write to your in-laws for New Year?", "a": "Thank them for welcoming you, wish them health and happiness and mention something you're looking forward to: \"Happy New Year! Thank you for making me part of your family. We can't wait to spend more time with you in 2027.\""},
  {"q": "What is a nice New Year message for a mother-in-law?", "a": "\"Happy New Year to the best mother-in-law I could ask for. Thank you for treating me like one of your own.\" Gratitude for how she welcomed you is always appreciated."},
  {"q": "Should I send my in-laws a New Year message even if we aren't close?", "a": "Yes. A short, polite message such as \"Wishing you a healthy, happy 2027\" is a kind gesture that can help the relationship, without needing to be overly personal."},
  {"q": "What is a short New Year wish for a sister-in-law?", "a": "\"So glad to call you family. Wishing you a brilliant 2027.\" It's warm, simple and works by text or in a card."}]
}
}

NY_ARTICLES = {
"new-year-resolution-statistics": {
 "title": "New Year's Resolution Statistics: What the Studies Show",
 "meta": "New Year's resolution statistics from real studies: how many people keep resolutions, the most common goals, and why approach goals beat avoidance goals.",
 "h1": "New Year's Resolution Statistics: What Research Really Shows",
 "nav": "Resolution Statistics",
 "intro": "<p>Contrary to the popular claim that almost everyone fails, research suggests New Year's resolutions work better than many people think. In a large Swedish study published in <em>PLOS ONE</em> in 2020, <strong>55% of people who responded at the one-year follow-up said they had kept their resolution</strong>. An earlier US study found that <strong>46% of resolvers were still succeeding after six months, compared with 4% of people</strong> who wanted to change but didn't make a resolution.</p><p>Below we summarise what these two peer-reviewed studies found, the most common resolutions, the type of goal that works best and how to use the findings for your own 2027 goals. Every figure here comes from the published studies named, and we've avoided the many unsourced statistics that circulate online.</p>",
 "sections": [
  {"h2": "How many people keep their New Year's resolutions?", "html": "<p>The largest recent study is by Martin Oscarsson and colleagues at Stockholm University and Linköping University, published in <em>PLOS ONE</em> in December 2020. It followed 1,066 participants in Sweden who made resolutions for 2017.</p><ul><li><strong>55%</strong> of those who responded at the one-year follow-up considered themselves successful.</li><li>Participants counted as successful if they rated their own success at 70% or more.</li></ul><p>Self-reported success isn't perfect, and people who dropped out of the study may have been less successful, but the results suggest that more than half of committed resolvers make real progress over a year.</p>"},
  {"h2": "Do resolutions work better than no resolution?", "html": "<p>A study by John Norcross, Marci Mrykalo and Matthew Blagys, published in the <em>Journal of Clinical Psychology</em> in 2002, compared 159 New Year's resolvers with 123 people who wanted to change a problem but didn't make a resolution.</p><ul><li>At six months, <strong>46%</strong> of resolvers reported success, compared with just <strong>4%</strong> of non-resolvers.</li><li>Self-efficacy (believing you can change), having the skills to change and being ready to change all predicted success for resolvers.</li></ul><p>In other words, making a clear resolution at New Year seems to help, as long as you feel ready and have a plan.</p>"},
  {"h2": "The most common New Year's resolutions", "html": "<p>In the Swedish study, participants' main resolutions fell into these categories:</p><ul><li><strong>Physical health:</strong> 33%</li><li><strong>Weight loss:</strong> 20%</li><li><strong>Eating habits:</strong> 13%</li><li><strong>Personal growth:</strong> 9%</li><li><strong>Mental health and sleep:</strong> 5%</li><li><strong>Other goals:</strong> 20%, including work, studies and stopping smoking</li></ul><p>Health-related goals made up two thirds of all resolutions, which matches the familiar January rush to gyms and healthy eating. Looking for ideas beyond fitness? See our <a href=\"/new-year-resolution-ideas/\">New Year resolution ideas</a>.</p>"},
  {"h2": "Approach goals beat avoidance goals", "html": "<p>The most useful finding of the 2020 study is about how a resolution is worded:</p><ul><li><strong>Approach-oriented goals</strong>, which describe something to start or do more of (\"I will eat fruit every day\"), had a success rate of <strong>58.9%</strong>.</li><li><strong>Avoidance-oriented goals</strong>, which describe something to stop or avoid (\"I will stop eating sweets\"), had a success rate of <strong>47.1%</strong>.</li></ul><p>About 64.5% of participants chose an approach-oriented goal for their main resolution. If your resolution starts with \"stop\" or \"no more\", try rewording it as something positive to do instead.</p>"},
  {"h2": "Does support help you keep a resolution?", "html": "<p>The Swedish researchers split participants into three groups: one received general information only, one received some support (including naming a support person and monthly follow-ups) and one received extended support with goal-setting exercises and interim goals.</p><p>The group that received some support was the only one significantly more successful than the others. The extended support group did not do better than the group with no extra support, which suggests that a little encouragement and regular check-ins may matter more than complicated plans.</p>"},
  {"h2": "How to use the research for your 2027 resolution", "html": "<ul><li><strong>Make a resolution:</strong> the 2002 study suggests resolvers do far better than people who simply hope to change.</li><li><strong>Word it positively:</strong> \"walk 20 minutes a day\" beats \"stop being lazy\".</li><li><strong>Tell one person:</strong> a friend who checks in each month can make a real difference.</li><li><strong>Believe you can do it:</strong> start with a goal small enough that you feel confident about week one.</li><li><strong>Check your progress monthly:</strong> regular follow-ups were part of the most successful group's routine.</li></ul><p>For a step-by-step plan, read <a href=\"/how-to-keep-new-year-resolutions/\">how to keep New Year resolutions</a>.</p>"}
 ],
 "faqs": [
  {"q": "What percentage of people keep their New Year's resolutions?", "a": "In a 2020 PLOS ONE study of 1,066 people in Sweden, 55% of those who responded after one year said they had kept their resolution. Results vary between studies and depend on how success is measured."},
  {"q": "Do New Year's resolutions actually work?", "a": "Research suggests they can. A 2002 study in the Journal of Clinical Psychology found that 46% of resolvers were succeeding after six months, compared with 4% of people who wanted to change but made no resolution."},
  {"q": "What is the most common New Year's resolution?", "a": "Health goals are the most common. In the 2020 Swedish study, 33% of resolutions were about physical health, 20% about weight loss and 13% about eating habits."},
  {"q": "What type of New Year's resolution is most successful?", "a": "Approach-oriented goals, which focus on starting a positive habit, were kept by 58.9% of participants in the 2020 study, compared with 47.1% for goals about avoiding or stopping something."},
  {"q": "Is it true that 80% of resolutions fail by February?", "a": "We couldn't find a peer-reviewed study behind that widely shared figure. The published studies above show much higher success rates among people who make a clear resolution."}]
}
}

NY_EXPAND = {
"new-year-wishes-for-dad": {
 "title": "New Year Wishes for Dad 2027: {n} Messages He'll Love",
 "groups": [
  {"heading": "New Year messages for Dad from his daughter or son", "items": [
   "Happy New Year, Dad. You were my first hero and you still are. Thank you for everything in 2026.",
   "Dad, thanks for every lift, every loan and every lecture I needed. Happy New Year.",
   "Happy New Year to the man who still checks my tyres when I visit. Love you, Dad.",
   "I hope 2027 gives you as much as you've always given us. Happy New Year, Dad.",
   "Wishing you a year of good health, long walks and Sunday roasts with all of us. Happy New Year, Dad.",
   "Happy New Year, Dad! Let's finally take that fishing trip we keep talking about."]},
  {"heading": "New Year wishes for Dad far away or in heaven", "items": [
   "Happy New Year, Dad. I wish I could hug you at midnight, but I'll call you first thing in the morning.",
   "Missing you this New Year, Dad. Counting down the days until I'm home again.",
   "The fireworks look different without you here. Happy New Year, Dad, wherever you are.",
   "Another year begins, and I'm still trying to be the person you raised me to be. Miss you, Dad.",
   "Dad, I raised a glass to you tonight. Thank you for the memories that keep me going.",
   "Happy New Year to my dad in heaven. Your love walks with me into 2027."]}
 ],
 "how": {"h2": "How to write a New Year message to your dad", "html": "<p>Many dads aren't big on soppy messages, but almost all of them quietly treasure one.</p><ul><li><strong>Thank him for something practical:</strong> the lifts, the DIY help or the advice about cars. Dads often show love through doing.</li><li><strong>Keep it short and real:</strong> two honest sentences beat a long poem.</li><li><strong>Add a joke if that's your relationship:</strong> a gentle dad joke shows you know him.</li><li><strong>Suggest a plan for 2027:</strong> a match, a fishing trip or a regular phone call gives him something to look forward to.</li><li><strong>Call as well as text:</strong> for many dads, hearing your voice on New Year's Day matters more than any message.</li></ul><p>Writing to the rest of the family too? See <a href=\"/new-year-wishes-for-mom/\">New Year wishes for Mom</a> and <a href=\"/new-year-wishes-for-in-laws/\">New Year wishes for in-laws</a>.</p>"},
 "faqs": [
  {"q": "What is a New Year message for a dad who has passed away?", "a": "Keep it simple and loving: \"Happy New Year to my dad in heaven. Your love walks with me into 2027.\" Many people share a message like this privately or alongside a favourite photo."}]
}
}

if __name__ == "__main__":
    merge("christmas", XMAS_LISTS, XMAS_ARTICLES, XMAS_EXPAND)
    merge("newyear", NY_LISTS, NY_ARTICLES, NY_EXPAND)
    print("20261207 merged")
