"""5 Dec 2026 scheduled run: 3 new pages per site plus one expanded page per site.
All messages and prayers are original writing; no scripture quoted. Run once; merges into content JSON."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

def n_items(d): return sum(len(g["items"]) for g in d["groups"])

# ---------------------------------------------------------------- CHRISTMAS
XMAS_LISTS = {
"christmas-wishes-for-neighbours": {
 "section": "wishes", "nav": "For Neighbours",
 "title": "Christmas Wishes for Neighbours 2026: {n} Card Messages",
 "meta": "Christmas wishes for neighbours in 2026: friendly card messages, notes for new neighbours, thank-you lines and funny wishes for the people next door.",
 "h1": "Christmas Wishes for Neighbours",
 "intro": "<p>A good Christmas message for a neighbour is short, friendly and specific: wish them a merry Christmas, thank them for something they did this year and say you're glad to live next to them. Below are wishes for close neighbours, new neighbours, neighbours you barely know and the whole street.</p><p>Write one in a card, add it to a plate of mince pies or tuck it into a gift tag. For more general wording, see <a href=\"/christmas-card-messages/\">Christmas card messages</a> and <a href=\"/short-christmas-wishes/\">short Christmas wishes</a>.</p>",
 "groups": [
  {"heading": "Warm Christmas wishes for neighbours", "items": [
   "Merry Christmas to the best neighbours on the street. We're so lucky to live next to you.",
   "Wishing you and your family a peaceful, happy Christmas from all of us next door.",
   "Thank you for being such kind and thoughtful neighbours. Have a wonderful Christmas.",
   "Merry Christmas! Living next to you makes this house feel even more like home.",
   "From our door to yours, warm wishes for a joyful Christmas and a happy New Year.",
   "Wishing you a Christmas full of good food, good company and a well-earned rest.",
   "Merry Christmas to neighbours who have become real friends. Here's to another year of chats over the fence.",
   "Season's greetings from next door. We hope your Christmas is as lovely as you are."]},
  {"heading": "Thank-you Christmas messages for helpful neighbours", "items": [
   "Thank you for taking in our parcels, watering our plants and keeping an eye on the house. Merry Christmas!",
   "Merry Christmas, and thank you for helping when the car wouldn't start. We owe you more than a card.",
   "Thanks for feeding the cat while we were away. She sends her love and so do we. Merry Christmas.",
   "Your help this year meant more than you know. Wishing you a very happy Christmas.",
   "Thank you for clearing our path in the snow and for every friendly wave. Merry Christmas.",
   "To the neighbours who always lend a ladder, a hand or a cup of sugar: thank you, and Merry Christmas.",
   "We couldn't have got through this year without your kindness. Have a beautiful Christmas."]},
  {"heading": "Christmas wishes for new neighbours", "items": [
   "Welcome to the street, and Merry Christmas! We hope your first Christmas here is a happy one.",
   "Merry Christmas from your neighbours at number 12. Knock any time if you need anything.",
   "What a lovely time of year to move into a new home. Wishing you a wonderful first Christmas here.",
   "Merry Christmas! We're so glad to have you as neighbours. Let's have a cup of tea in the new year.",
   "Welcome to the neighbourhood. We hope you settle in quickly and have a very merry Christmas.",
   "A little festive hello from next door. Merry Christmas, and welcome home."]},
  {"heading": "Christmas messages for neighbours you don't know well", "items": [
   "Wishing you a merry Christmas and a happy New Year from your neighbours.",
   "Season's greetings from next door. Have a lovely holiday.",
   "Merry Christmas! It's nice to share the street with you.",
   "Warm wishes to you and your family this Christmas.",
   "Happy holidays from your neighbours. We hope the new year is kind to you.",
   "Merry Christmas from the house with the slightly wonky lights."]},
  {"heading": "Funny Christmas wishes for neighbours", "items": [
   "Merry Christmas! Sorry about the dog barking at the postman. He's been told he's on the naughty list.",
   "Wishing you a Christmas as bright as our outdoor lights. Sorry about the electricity bill on the whole street.",
   "Merry Christmas to our lovely neighbours. Thank you for pretending not to hear our children practising the recorder.",
   "Merry Christmas! If you hear singing at midnight, it's carols, not a cry for help. Probably.",
   "Thank you for never complaining about our parking. This mince pie is a peace offering. Merry Christmas.",
   "Merry Christmas from next door. Our goal this year is to put the bins out on the right day."]},
  {"heading": "Christmas wishes for the whole street or building", "items": [
   "Merry Christmas to everyone on our street. Thank you for making this such a friendly place to live.",
   "Wishing all our neighbours a safe, happy Christmas and a peaceful New Year.",
   "To everyone in the building: Merry Christmas, and thank you for all the small kindnesses this year.",
   "Merry Christmas to the best neighbourhood around. See you at the New Year drinks!",
   "Season's greetings to all our neighbours. Here's to another year of looking out for each other.",
   "Merry Christmas from all of us. We're grateful to live among such good people."]}
 ],
 "how": {"h2": "How to write a Christmas card to your neighbours", "html": "<p>A neighbour's card doesn't need to be long. What makes it memorable is a small personal touch.</p><ul><li><strong>Sign with your house number:</strong> on a busy street, \"Sarah and Tom at number 8\" helps them place you.</li><li><strong>Thank them for one thing:</strong> parcels taken in, bins brought back, a friendly chat. Specific thanks feel genuine.</li><li><strong>Keep it inclusive if unsure:</strong> \"Season's greetings\" or \"happy holidays\" suits neighbours who may not celebrate Christmas.</li><li><strong>Add something small:</strong> a few biscuits, a candle or a homemade treat turns a card into a lovely gesture.</li><li><strong>Hand it over in person if you can:</strong> it's often the start of a proper friendship.</li></ul><p>Sending cards to friends too? See <a href=\"/christmas-wishes-for-friends/\">Christmas wishes for friends</a> and <a href=\"/merry-christmas-and-happy-new-year-wishes/\">Merry Christmas and Happy New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to a neighbour?", "a": "Wish them a merry Christmas, thank them for something specific they did this year and sign with your names and house number. For example: \"Merry Christmas! Thank you for taking in all our parcels. From Jo and Sam at number 4.\""},
  {"q": "Should I give my neighbours a Christmas card?", "a": "It's not expected, but it's a kind gesture that most neighbours appreciate. A card is a simple way to say thank you or to introduce yourself if you've just moved in."},
  {"q": "What can I write to a neighbour I don't know well?", "a": "Keep it short and friendly: \"Wishing you a merry Christmas and a happy New Year from your neighbours at number 10.\" It's warm without being overfamiliar."},
  {"q": "What is a good Christmas message for new neighbours?", "a": "Welcome them and offer help: \"Welcome to the street and Merry Christmas! Knock any time if you need anything.\" It sets a friendly tone for the year ahead."}]
},
"christmas-prayers-for-family": {
 "section": "prayers", "nav": "Family Prayers",
 "title": "Christmas Prayers for Family 2026: {n} Short Prayers",
 "meta": "Christmas prayers for family in 2026: short prayers for Christmas dinner, Christmas Eve, children, loved ones far away and family members who are missed.",
 "h1": "Christmas Prayers for Family",
 "intro": "<p>A Christmas prayer for family gives thanks for the birth of Jesus and for the people around your table, and asks God to bless and protect them in the year ahead. Below are short original prayers for Christmas dinner, Christmas Eve, children, family far away and those who are missed this year.</p><p>Read one aloud before the meal, write one in a card or pray quietly on Christmas morning. For scripture to read alongside them, see our <a href=\"/christmas-bible-verses/\">Christmas Bible verses</a>.</p>",
 "groups": [
  {"heading": "Christmas dinner prayers and graces", "items": [
   "Lord, thank You for this food, for the hands that made it and for the people gathered here. Bless our Christmas together. Amen.",
   "Heavenly Father, on this day we celebrate the birth of Your Son. Thank You for this table, this family and this feast. Amen.",
   "God, as we share this meal, fill our hearts with gratitude and our conversation with kindness. Merry Christmas, and amen.",
   "Lord Jesus, You came to us as a child. Come to our table today and bless every person here. Amen.",
   "Thank You, Father, for food to eat, a home to share and people to love. Make us generous to those who have less. Amen.",
   "For the turkey and the trimmings, for laughter and for loved ones, we give You thanks, O Lord. Amen.",
   "Bless this food, bless this home and bless this family, Lord, on this happy Christmas Day. Amen."]},
  {"heading": "Christmas Eve prayers for family", "items": [
   "Lord, as we wait for Christmas morning, quiet our busy hearts so we can make room for You. Amen.",
   "Father, on this holy night, watch over everyone in our home as they sleep. Let us wake with joy. Amen.",
   "God, thank You for the gift of Jesus, born in a stable so that we might know Your love. Help our family welcome Him tonight. Amen.",
   "Lord, bless the excitement of the children, the tiredness of the grown-ups and the peace of this night. Amen.",
   "Heavenly Father, as we light our candles tonight, let the light of Christ shine in our home all year. Amen.",
   "Lord, for every family celebrating tonight and every family finding it hard, bring Your peace. Amen."]},
  {"heading": "Christmas prayers for children", "items": [
   "Dear God, thank You for baby Jesus and for my family. Help me to be kind and to share today. Amen.",
   "Lord, bless our children this Christmas. Let them know they are loved by us and by You. Amen.",
   "Thank You, God, for presents, for snow and for Christmas dinner. Most of all, thank You for Jesus. Amen.",
   "Father, guard the wonder in our children's hearts. Let them grow up knowing the true meaning of Christmas. Amen.",
   "Dear Jesus, happy birthday! Please look after everyone I love. Amen.",
   "Lord, as our children open their gifts, teach them to say thank you and to think of others. Amen."]},
  {"heading": "Christmas prayers for family far away", "items": [
   "Lord, we can't all be together this Christmas. Keep our loved ones safe and let them feel close to us today. Amen.",
   "Heavenly Father, bless the members of our family in other towns and other countries. Bring us together again soon. Amen.",
   "God, for those travelling home this Christmas, give them safe journeys and warm welcomes. Amen.",
   "Lord, wherever our family is today, let the same joy of Christmas fill every home. Amen.",
   "Father, watch over those working on Christmas Day, keeping others safe and well. Bless them and their families. Amen.",
   "God, thank You for phones, video calls and letters that keep us close across the miles. Amen."]},
  {"heading": "Christmas prayers for loved ones who are missed", "items": [
   "Lord, there is an empty chair at our table this year. Comfort us as we remember them with love. Amen.",
   "Heavenly Father, thank You for the Christmases we shared with those we have lost. Hold them, and hold us. Amen.",
   "God of all comfort, be near to every family grieving this Christmas. Let Your peace meet them in their sadness. Amen.",
   "Lord, as we light a candle for those we miss, remind us that Your love is stronger than death. Amen.",
   "Father, help us to laugh at the old stories, cry when we need to and give thanks for the people who made our Christmases. Amen."]},
  {"heading": "Christmas blessings for the year ahead", "items": [
   "May the peace of Christmas stay in our home long after the decorations come down. Amen.",
   "Lord, bless our family with health, patience and joy in the coming year. Amen.",
   "God, as Christmas ends and a new year begins, keep us close to You and close to each other. Amen.",
   "May the love that came down at Christmas fill our family every day of the year. Amen.",
   "Father, help us to carry the generosity of Christmas into every month ahead. Amen.",
   "Lord, thank You for this family. May we love one another as You have loved us. Amen."]}
 ],
 "how": {"h2": "How to pray as a family at Christmas", "html": "<p>Family prayer at Christmas doesn't need to be formal or long. A few simple habits make it part of the day.</p><ul><li><strong>Say grace before Christmas dinner:</strong> one person reads a short prayer, or each person names one thing they're thankful for.</li><li><strong>Light a candle on Christmas Eve:</strong> many families light the final Advent candle and pray together before bed.</li><li><strong>Read the Christmas story:</strong> the birth of Jesus in Luke 2 is a natural place to begin. See <a href=\"/the-nativity-story/\">the nativity story</a> for a summary.</li><li><strong>Include the children:</strong> let them choose a prayer or say their own in a sentence. Their prayers are often the most honest.</li><li><strong>Remember others:</strong> pray for neighbours, for people alone at Christmas and for anyone who is grieving.</li></ul><p>To send a prayer or blessing in a card, see <a href=\"/religious-christmas-wishes/\">religious Christmas wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a short Christmas prayer for family?", "a": "\"Lord, thank You for this family and for the gift of Jesus. Bless us, keep us close and fill our home with Your peace this Christmas. Amen.\" Short prayers like this work well before a meal or at bedtime."},
  {"q": "What do you say for grace on Christmas Day?", "a": "Thank God for the food, the people at the table and the birth of Jesus. For example: \"Heavenly Father, thank You for this meal, this family and the gift of Your Son. Bless our Christmas together. Amen.\""},
  {"q": "How do you pray for family members far away at Christmas?", "a": "Name them and ask God to keep them safe, give them joy and bring you together again. You can also pray together on a video call, which many families do on Christmas Day."},
  {"q": "What is a Christmas prayer for someone who has died?", "a": "Many families light a candle and pray: \"Lord, thank You for the Christmases we shared with those we have lost. Comfort us as we remember them with love. Amen.\""}]
}
}

XMAS_ARTICLES = {
"christmas-eve-traditions": {
 "title": "Christmas Eve Traditions: 16 Ideas From Around the World",
 "meta": "Christmas Eve traditions to try in 2026: carols, Christmas Eve boxes, the Feast of the Seven Fishes, Wigilia, Iceland's book flood and tracking Santa with NORAD.",
 "h1": "Christmas Eve Traditions From Around the World",
 "nav": "Christmas Eve Traditions",
 "intro": "<p>Christmas Eve 2026 falls on <strong>Thursday 24 December</strong>, and in many countries it's the main event: the night of the big family meal, midnight church services and, in much of Europe, opening presents. Elsewhere it's a night of anticipation, with stockings hung, carrots left out and children packed off to bed early.</p><p>Below are 16 Christmas Eve traditions, from family customs you can start this year to the way the night is kept in Poland, Italy, Iceland, Sweden, Mexico and the Philippines. For the full list of seasonal dates, see <a href=\"/when-is-christmas-2026/\">when is Christmas 2026</a>.</p>",
 "sections": [
  {"h2": "Family Christmas Eve traditions to start this year", "html": "<ol><li><strong>A Christmas Eve box:</strong> a box opened on the evening of the 24th with new pyjamas, a festive film, hot chocolate and a book. It makes the wait for Christmas morning easier for children.</li><li><strong>Leaving out treats for Santa:</strong> a mince pie or cookies and a glass of milk (or something stronger) for Father Christmas, and a carrot for the reindeer.</li><li><strong>Hanging stockings:</strong> at the end of the bed or on the mantelpiece, ready to be filled overnight.</li><li><strong>Reading a Christmas story:</strong> <em>'Twas the Night Before Christmas</em> (first published in 1823) or the nativity story from Luke's Gospel are both classic choices.</li><li><strong>A Christmas Eve walk to see the lights:</strong> wrap up warm and tour the best-decorated houses in your area.</li></ol><p>Looking for something to say on the night? Our <a href=\"/christmas-eve-wishes/\">Christmas Eve wishes</a> are ready to copy.</p>"},
  {"h2": "Carols, candles and midnight church services", "html": "<p>Many churches hold a <strong>Midnight Mass</strong> or late-evening service on Christmas Eve, timed so that Christmas Day begins in worship. Earlier in the afternoon, family-friendly <strong>crib services</strong> and <strong>Christingle</strong> services, where children hold an orange decorated with a candle, are popular in the UK.</p><p>In Britain, many households listen to <strong>A Festival of Nine Lessons and Carols</strong> from King's College, Cambridge. The service was first held on Christmas Eve 1918 and has been broadcast on BBC radio almost every year since 1928, making it one of the best-known Christmas Eve traditions in the world.</p>"},
  {"h2": "Tracking Santa with NORAD", "html": "<p>Since 1955, the North American Aerospace Defense Command (NORAD) and its predecessor have \"tracked\" Santa's journey on Christmas Eve. The tradition began when a newspaper advert printed a wrong phone number and children rang a military operations centre by mistake; the officer on duty played along and gave them Santa's position.</p><p>Today families follow Santa's route on the official NORAD Tracks Santa website and app. It's a fun way to settle excited children: once Santa reaches your time zone, it's time to be asleep. For more on the man himself, read <a href=\"/who-is-santa-claus/\">who is Santa Claus</a>.</p>"},
  {"h2": "Christmas Eve suppers: Poland and Italy", "html": "<p><strong>Wigilia</strong> is the Polish Christmas Eve supper and the most important meal of the season. Families traditionally wait for the first star to appear in the evening sky before sitting down. The meal is meat-free, with dishes such as beetroot soup, pierogi and carp, and many families keep the custom of twelve dishes. Before eating, everyone shares a thin wafer called an <em>opłatek</em>, exchanging good wishes, and an extra place is often set at the table for an unexpected guest.</p><p>Among Italian Americans, Christmas Eve means the <strong>Feast of the Seven Fishes</strong>, a long dinner of seafood dishes. It grew from the Catholic custom of avoiding meat on the eve of a feast day, and in southern Italy the meal is simply known as <em>la Vigilia</em>, the vigil.</p>"},
  {"h2": "Books in Iceland and Donald Duck in Sweden", "html": "<p>In Iceland, Christmas Eve is the night of the <strong>Jólabókaflóð</strong>, the \"Christmas book flood\". Books are among the most popular gifts, and many Icelanders spend the evening reading their new book in bed, often with a hot drink or chocolate. The custom is linked to the Second World War period, when paper was one of the few things that wasn't heavily rationed, so books became a favourite present.</p><p>In Sweden, at 3pm on Christmas Eve, a large part of the country sits down to watch a Disney special known as <strong>Kalle Anka</strong> (Donald Duck). It has been shown on Swedish television on Christmas Eve since 1959 and families plan the rest of the day around it.</p>"},
  {"h2": "Nochebuena in Mexico, Spain and the Philippines", "html": "<p>In Spanish-speaking countries Christmas Eve is <strong>Nochebuena</strong>, \"the good night\". In Mexico the nine nights of <strong>Las Posadas</strong>, which re-enact Mary and Joseph's search for shelter, end on Christmas Eve, followed by a late family dinner and Midnight Mass, known as the <em>Misa de Gallo</em> (the rooster's Mass).</p><p>In the Philippines, the series of dawn masses called <strong>Simbang Gabi</strong> runs from 16 to 24 December, and families gather after the last service for <strong>Noche Buena</strong>, a feast that often lasts past midnight. Homes are decorated with <em>parol</em>, the star-shaped lanterns that are a symbol of a Filipino Christmas.</p>"},
  {"h2": "Opening presents on Christmas Eve", "html": "<p>In Germany, Austria, the Nordic countries, Poland and much of central Europe, presents are opened on the evening of 24 December rather than on Christmas morning. In Germany the evening is called <strong>Heiligabend</strong>, and gifts are traditionally brought by the <em>Christkind</em> rather than Santa.</p><p>Many families in the UK and US have borrowed the idea, letting children open one present on Christmas Eve, often the new pyjamas they'll wear that night. For more customs, see <a href=\"/christmas-traditions-around-the-world/\">Christmas traditions around the world</a>.</p>"}
 ],
 "faqs": [
  {"q": "What day is Christmas Eve 2026?", "a": "Christmas Eve 2026 is on Thursday 24 December 2026. Christmas Day follows on Friday 25 December."},
  {"q": "What are some Christmas Eve traditions?", "a": "Popular Christmas Eve traditions include Christmas Eve boxes, leaving treats out for Santa, Midnight Mass, carol services, tracking Santa with NORAD and opening one present before bed. Many countries also hold their main Christmas meal on the 24th."},
  {"q": "Which countries open presents on Christmas Eve?", "a": "Germany, Austria, Poland, Sweden, Norway, Denmark, Finland and many other European countries traditionally open presents on the evening of 24 December, as do many families in Latin America."},
  {"q": "What is a Christmas Eve box?", "a": "A Christmas Eve box is a small box opened on 24 December, usually with new pyjamas, a festive film, hot chocolate, a book or a small treat. It helps children wind down before Christmas morning."},
  {"q": "Why do Icelanders give books on Christmas Eve?", "a": "Books are a favourite Christmas gift in Iceland, and many people spend Christmas Eve reading them. The custom, called the Jólabókaflóð or Christmas book flood, is linked to the Second World War era, when paper was easier to get than many other goods."}]
}
}

XMAS_EXPAND = {
"christmas-wishes-for-friends": {
 "title": "Christmas Wishes for Friends 2026: {n} Messages",
 "groups": [
  {"heading": "Heartfelt Christmas messages for close friends", "items": [
   "Merry Christmas to the friend who knows all my worst stories and loves me anyway.",
   "You made this year so much easier just by being in it. Thank you, and Merry Christmas.",
   "Some friends feel like family. You're one of them. Have the happiest Christmas.",
   "Thank you for every late-night chat, every laugh and every time you turned up when I needed you. Merry Christmas.",
   "Merry Christmas, my friend. I hope you're spoiled rotten this year, because you deserve it.",
   "Of all the gifts this year gave me, your friendship is the one I'd never swap. Merry Christmas."]},
  {"heading": "Christmas wishes for new friends", "items": [
   "Merry Christmas! I'm so glad we became friends this year. Here's to many more.",
   "This year brought me a brilliant new friend. Wishing you a wonderful Christmas.",
   "Merry Christmas to my newest friend. Let's make next year full of plans.",
   "Who knew a chance meeting would turn into such a good friendship? Happy Christmas!",
   "Wishing you a cosy, joyful Christmas. Can't wait for our first New Year as friends."]}
 ],
 "how": {"h2": "How to write a Christmas message to a friend", "html": "<p>The best Christmas messages for friends sound like you, not like a card from a shop. A few easy touches make the difference.</p><ul><li><strong>Mention something you did together:</strong> a trip, a concert, a disaster that's funny now.</li><li><strong>Say thank you:</strong> friends rarely hear how much they helped. Christmas is a good excuse to tell them.</li><li><strong>Use your shared humour:</strong> an inside joke often means more than a long, serious message.</li><li><strong>Make a plan:</strong> \"Let's have dinner in January\" turns a wish into something to look forward to.</li></ul><p>For more ideas, see <a href=\"/funny-christmas-wishes/\">funny Christmas wishes</a> and <a href=\"/long-distance-christmas-wishes/\">long-distance Christmas wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a heartfelt Christmas message for a best friend?", "a": "\"Merry Christmas to the friend who knows all my worst stories and loves me anyway. Thank you for being there this year.\" Adding a shared memory makes it even more personal."}]
}
}

# ---------------------------------------------------------------- NEW YEAR
NY_LISTS = {
"new-year-wishes-for-students": {
 "section": "wishes", "nav": "For Students",
 "title": "New Year Wishes for Students 2027: {n} Messages",
 "meta": "New Year wishes for students in 2027: encouraging messages from teachers and parents for pupils, university students and exam classes, plus short notes.",
 "h1": "New Year Wishes for Students",
 "intro": "<p>The best New Year wishes for students are encouraging, specific and kind: wish them a happy New Year, praise the effort they put in last year and remind them they can reach their goals in 2027. Below are messages for young pupils, teenagers, exam classes and university students, from teachers, parents and tutors.</p><p>Use them in a card, on a class board, in a school newsletter or in a quick message home. If you're a student wishing your teacher well, see <a href=\"/new-year-wishes-for-teachers/\">New Year wishes for teachers</a>.</p>",
 "groups": [
  {"heading": "New Year wishes for students from a teacher", "items": [
   "Happy New Year to my wonderful class! I'm so proud of how hard you worked last term.",
   "Welcome to 2027! I can't wait to see what you'll learn and achieve this year.",
   "Happy New Year! Keep asking questions, keep being curious and keep being kind.",
   "Thank you for making our classroom such a happy place. Let's make this year even better.",
   "Happy New Year! Remember, mistakes are proof you're trying. Make plenty of them this year.",
   "Wishing every one of you a year full of new ideas, good friends and proud moments.",
   "Happy New Year, everyone. I believe in each of you, and I can't wait to see you grow.",
   "A brand new year means a fresh page. Let's fill it with our best work."]},
  {"heading": "New Year messages for young pupils", "items": [
   "Happy New Year, superstar! I hope 2027 is full of fun, friends and lots of learning.",
   "Happy New Year! You're going to do amazing things this year.",
   "Hooray, it's 2027! Get ready for new books, new games and lots of new adventures.",
   "Happy New Year to my brilliant little learner. Keep shining!",
   "Happy New Year! Remember to be brave, be kind and always try your best.",
   "This year you'll read more, learn more and laugh more. Happy New Year!"]},
  {"heading": "New Year wishes for exam students", "items": [
   "Happy New Year! This is your year. Stay focused, rest well and trust the work you've done.",
   "Wishing you a calm, confident New Year and great results in your exams.",
   "Happy New Year! One step at a time, one topic at a time. You've got this.",
   "May 2027 bring you the grades you've worked for and the courage to face every paper.",
   "Happy New Year! Don't forget to sleep, eat well and take breaks. Revision works better that way.",
   "New year, same hard worker. I'm proud of you and I know you'll do well.",
   "Happy New Year. Whatever the results, the effort you put in is something to be proud of."]},
  {"heading": "New Year wishes for university students", "items": [
   "Happy New Year! Wishing you a semester full of good lectures, great friends and not too many deadlines.",
   "Here's to 2027: may your essays be easy, your exams fair and your student loan go a little further.",
   "Happy New Year! I hope this year brings you closer to the career you dream of.",
   "Wishing you a year of big ideas, late-night breakthroughs and enough coffee to power them.",
   "Happy New Year! Enjoy every part of student life, the studying and the fun.",
   "New year, new modules, new chances. Good luck with everything in 2027."]},
  {"heading": "New Year messages for students from parents", "items": [
   "Happy New Year, love. We're so proud of how hard you've worked. Keep going!",
   "We believe in you completely. Wishing you a happy and successful 2027 at school.",
   "Happy New Year! Whatever this year brings, we'll be cheering you on.",
   "Happy New Year to our clever, hardworking student. Don't forget to have fun too.",
   "Wishing you good friends, good teachers and good results this year. Love you lots.",
   "Happy New Year! Remember, we're proud of who you are, not just your grades."]},
  {"heading": "Short New Year wishes for students", "items": [
   "Happy New Year! Aim high in 2027.",
   "New year, new goals. You've got this!",
   "Happy New Year, keep learning and keep smiling.",
   "Wishing you a bright and successful 2027.",
   "Happy New Year! Make this your best year yet.",
   "Dream big, work hard, be kind. Happy 2027!"]}
 ],
 "how": {"h2": "How to write an encouraging New Year message for students", "html": "<p>A few kind words at the start of a new year can lift a student for weeks. Keep these points in mind.</p><ul><li><strong>Praise effort, not just results:</strong> \"I loved how hard you worked on your project\" builds more confidence than \"well done for coming top\".</li><li><strong>Look ahead:</strong> mention something exciting coming up this year, such as a trip, a new topic or a performance.</li><li><strong>Keep it age-appropriate:</strong> short, cheerful lines suit young children; teenagers often prefer something calm and sincere.</li><li><strong>For exam years:</strong> remind them to rest and look after themselves as well as revise.</li><li><strong>Address the whole class fairly:</strong> on a group message, avoid singling out individuals.</li></ul><p>For goal-setting ideas to share with older students, see <a href=\"/new-year-resolution-ideas/\">New Year resolution ideas</a> and <a href=\"/inspirational-new-year-wishes/\">inspirational New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What is a good New Year message for students?", "a": "\"Happy New Year! I'm so proud of how hard you worked last year. Keep being curious and kind, and let's make 2027 our best year yet.\" Encouraging messages that praise effort work best."},
  {"q": "How do teachers wish students a happy New Year?", "a": "Many teachers write a short message on the class board, in a newsletter or on the school app on the first day back, thanking students for last term and sharing something to look forward to."},
  {"q": "What can I write to a student before exams in the New Year?", "a": "Wish them a happy New Year, remind them to rest and trust their preparation, and say you're proud of their effort. For example: \"Happy New Year! Take it one step at a time. You've got this.\""},
  {"q": "What is a short New Year wish for a student?", "a": "\"Happy New Year! Dream big, work hard and be kind in 2027.\" Short wishes suit cards, stickers and class notes."}]
},
"new-year-wishes-for-crush": {
 "section": "wishes", "nav": "For Your Crush",
 "title": "New Year Wishes for Your Crush 2027: {n} Cute Texts",
 "meta": "New Year wishes for your crush in 2027: cute, flirty, funny and subtle texts to send at midnight, plus tips on what to say without making it awkward.",
 "h1": "New Year Wishes for Your Crush",
 "intro": "<p>The best New Year message for a crush is short, warm and a little bit playful: wish them a happy New Year, hint that they made your year better and leave room for them to reply. Below are subtle texts, cute and flirty messages, funny lines and bolder wishes for when you're ready to say how you feel.</p><p>Pick one that matches how well you know them. If you're already together, see <a href=\"/new-year-wishes-for-girlfriend/\">New Year wishes for your girlfriend</a> or <a href=\"/new-year-wishes-for-boyfriend/\">for your boyfriend</a>.</p>",
 "groups": [
  {"heading": "Subtle New Year texts for your crush", "items": [
   "Happy New Year! Hope 2027 is really good to you.",
   "Happy New Year! Thanks for being one of the best parts of last year.",
   "Wishing you a brilliant start to 2027. You deserve a great year.",
   "Happy New Year! Any big plans for this year? I'd love to hear them.",
   "Just wanted to be one of the first to say Happy New Year to you.",
   "Happy New Year! I hope this year brings you everything you're hoping for.",
   "New year, same great company. Happy 2027!"]},
  {"heading": "Cute New Year messages for your crush", "items": [
   "Happy New Year! Talking to you is one of my favourite things, so here's to more of it in 2027.",
   "My first text of 2027 had to go to someone who makes me smile. Happy New Year!",
   "I hope your year is as lovely as your laugh. Happy New Year.",
   "Happy New Year! If this year is half as fun as hanging out with you, it'll be a good one.",
   "Of all the fireworks tonight, your message was still the best thing on my phone. Happy New Year.",
   "Happy New Year to someone who made last year a lot brighter without even trying.",
   "Wishing you a year full of happy surprises. Maybe I'll be one of them."]},
  {"heading": "Flirty New Year wishes for your crush", "items": [
   "Happy New Year! I know my resolution: spend more time with you.",
   "Just so you know, I'd have saved you the midnight spot. Happy New Year.",
   "Happy New Year! Here's hoping 2027 is the year we finally get that coffee.",
   "They say you should start the year with the people you care about. So: Happy New Year.",
   "Happy New Year! Fair warning, I plan to see a lot more of you this year.",
   "I spent the countdown wondering what you were doing. Happy New Year.",
   "New year, new chances. I'd like one of mine to be a date with you."]},
  {"heading": "Funny New Year texts for your crush", "items": [
   "Happy New Year! I've already broken my resolution to play it cool around you.",
   "My New Year's resolution was to stop checking my phone for your messages. It lasted eleven minutes.",
   "Happy New Year! I'd say \"new year, new me\", but honestly you seem to like the old one.",
   "Happy New Year! This text is 0% resolution and 100% excuse to talk to you.",
   "Statistically, someone has to text you first this year. Happy New Year!",
   "Happy 2027! I promise to be slightly less awkward this year. No guarantees."]},
  {"heading": "Bolder New Year messages when you're ready to say it", "items": [
   "Happy New Year. I've wanted to say this for a while: I really like you, and I'd love to see where this goes in 2027.",
   "Last year I was too shy to say it. This year I'm braver. I like you. Happy New Year.",
   "Happy New Year! You were the best part of my year, and I'd like you to be part of the next one too.",
   "I'm starting 2027 by being honest: you make me happy every time we talk. Happy New Year.",
   "Happy New Year. No pressure, but if you ever want to spend the next countdown together, I'm in.",
   "New year, honest heart. I think you're wonderful. Happy New Year."]},
  {"heading": "Short New Year wishes for your crush", "items": [
   "Happy New Year, you!",
   "Happy 2027! Hope it's your best year yet.",
   "Wishing you a sparkling New Year.",
   "Happy New Year! Thinking of you.",
   "Cheers to 2027 and to you!",
   "Happy New Year! Talk soon?"]}
 ],
 "how": {"h2": "How to text your crush on New Year's Eve", "html": "<p>New Year's Eve is one of the easiest times to message a crush, because everyone is sending wishes. A few tips keep it natural.</p><ul><li><strong>Match where you are:</strong> if you barely talk, a subtle wish is best. If you already flirt, a cute or playful line fits.</li><li><strong>Time it right:</strong> sending just after midnight shows you thought of them; sending a few minutes before avoids the network rush.</li><li><strong>Ask a question:</strong> \"Any plans for this year?\" gives them an easy way to reply.</li><li><strong>Keep it light:</strong> one message is enough. If they reply, keep the chat going; if not, they may just be busy celebrating.</li><li><strong>Save big confessions for a calm moment:</strong> an honest message works better on New Year's Day than in the midnight rush.</li></ul><p>Need something quicker? Try our <a href=\"/short-new-year-wishes/\">short New Year wishes</a>.</p>"},
 "faqs": [
  {"q": "What should I text my crush on New Year's?", "a": "Keep it short and friendly, with a hint of warmth: \"Happy New Year! Thanks for being one of the best parts of last year.\" Adding a question such as \"Any plans for 2027?\" makes it easy for them to reply."},
  {"q": "Should I text my crush at midnight on New Year's Eve?", "a": "Yes, a midnight text is a natural way to show you're thinking of them. Networks can be busy, so a message a minute or two before or after midnight is also fine."},
  {"q": "What is a cute New Year message for a crush?", "a": "\"My first text of 2027 had to go to someone who makes me smile. Happy New Year!\" It's sweet and flirty without being too much."},
  {"q": "How do I confess to my crush at New Year?", "a": "Keep it simple and honest, and give them space to answer: \"Happy New Year. I've wanted to say this for a while: I really like you.\" A calm moment, such as New Year's Day, often works better than the midnight rush."}]
}
}

NY_ARTICLES = {
"new-years-eve-countdown-ideas-for-kids": {
 "title": "New Year's Eve Countdown Ideas for Kids: 16 Fun Ideas",
 "meta": "New Year's Eve countdown ideas for kids: noon countdowns, balloon drops, countdown bags, early time zone celebrations and craft ideas for a family New Year.",
 "h1": "New Year's Eve Countdown Ideas for Kids",
 "nav": "Countdown for Kids",
 "intro": "<p>The easiest way to give children a New Year's Eve countdown without keeping them up until midnight is to count down early: at noon, at bedtime or at the moment another country reaches midnight. Add a balloon drop, noisemakers and a few small surprises, and they'll feel just as part of the celebration.</p><p>Below are 16 New Year's Eve countdown ideas for kids, from hourly countdown bags to homemade confetti poppers, with tips for toddlers and older children. For grown-up plans too, see <a href=\"/new-years-eve-at-home-ideas/\">New Year's Eve at home ideas</a>.</p>",
 "sections": [
  {"h2": "Early countdowns so kids don't have to stay up", "html": "<ol><li><strong>Noon Year's Eve:</strong> hold a full countdown at 12 noon on 31 December with a toast, cheers and confetti. Many libraries, museums and play centres run their own \"Noon Year\" events.</li><li><strong>A bedtime countdown:</strong> pick bedtime as \"our midnight\" and count down ten seconds together before lights out.</li><li><strong>Fake the clock:</strong> for little ones who can't tell the time, simply set a clock or timer forward and celebrate when it reaches 12.</li><li><strong>Count down with another country:</strong> celebrate when somewhere else reaches midnight, then go to bed. See the time zone idea below.</li></ol>"},
  {"h2": "Celebrate New Year with another country", "html": "<p>New Year arrives at different times around the world, which gives families several early countdowns to choose from. The Line Islands of Kiribati, including Kiritimati (Christmas Island), are among the first inhabited places to welcome the new year, at 10:00 GMT on 31 December. New Zealand follows an hour later at 11:00 GMT, and Sydney at 13:00 GMT.</p><p>In the US, families on Eastern Time can count down with London at 7pm, when it's midnight in the UK. In the UK, children can watch midnight arrive in Sydney at 1pm. Livestreams of fireworks make it feel real. Read <a href=\"/which-country-celebrates-new-year-first/\">which country celebrates New Year first</a> for the full order.</p>"},
  {"h2": "Countdown bags, boxes and balloons", "html": "<ol start=\"5\"><li><strong>Hourly countdown bags:</strong> prepare a bag or envelope for each hour of the evening, each with an activity, a snack or a small treat. Kids open one on the hour until the final countdown.</li><li><strong>Balloon pop countdown:</strong> write an activity on a slip of paper, put one in each balloon and pop one every hour.</li><li><strong>Balloon drop:</strong> fill a sheet, a shower curtain or a large bin bag with balloons, tape it to the ceiling and release it at your chosen \"midnight\".</li><li><strong>A paper chain countdown:</strong> make a chain with one link for each hour, and tear one off as each hour passes.</li></ol>"},
  {"h2": "Noisy, sparkly midnight moments", "html": "<ol start=\"9\"><li><strong>Homemade noisemakers:</strong> dried rice or pasta inside sealed plastic bottles or paper plates stapled together make brilliant shakers.</li><li><strong>Pots-and-pans parade:</strong> march round the house banging wooden spoons on saucepans at the countdown.</li><li><strong>Confetti poppers:</strong> fill a paper cup with tissue-paper confetti, attach a balloon to the bottom and pull. Easier to clean than shop confetti if you use larger pieces.</li><li><strong>Glow sticks:</strong> hand out glow bracelets and necklaces and turn off the lights for a glow party at the countdown.</li><li><strong>Bubble wrap stomp:</strong> lay bubble wrap on the floor and let the kids jump on it at \"midnight\" for instant fireworks noise.</li></ol>"},
  {"h2": "Quieter countdown traditions", "html": "<ol start=\"14\"><li><strong>A time capsule:</strong> each child writes or draws their favourite memory of the year and a wish for the next. Seal it and open it next New Year's Eve.</li><li><strong>A wishes jar:</strong> write hopes for the year on slips of paper and read them out after the countdown.</li><li><strong>Look back slideshow:</strong> watch photos from the year together as the clock ticks down.</li></ol><p>Older children may enjoy simple <a href=\"/new-year-resolution-ideas/\">New Year resolutions</a> too, such as reading a book a month or learning to ride a bike.</p>"},
  {"h2": "Tips by age", "html": "<ul><li><strong>Toddlers:</strong> keep it short and early. A noon or teatime countdown with bubbles, music and a balloon drop is plenty.</li><li><strong>Ages 4 to 7:</strong> countdown bags, noisemakers and a bedtime countdown work well. A sparkling apple juice toast feels very grown up.</li><li><strong>Ages 8 to 12:</strong> many can stay up for an early international countdown, play <a href=\"/new-years-eve-party-games/\">New Year's Eve party games</a> and help prepare snacks.</li><li><strong>Teenagers:</strong> let them plan part of the evening, choose the music or host a small sleepover.</li></ul><p>Safety note: supervise children around candles and party poppers, and keep balloons and balloon pieces away from under-threes, as they are a choking risk.</p>"}
 ],
 "faqs": [
  {"q": "How do you do a New Year's Eve countdown for kids?", "a": "Pick an early \"midnight\", such as noon, bedtime or when another country reaches midnight, then count down from ten together with noisemakers, confetti or a balloon drop."},
  {"q": "What is a Noon Year's Eve?", "a": "A Noon Year's Eve is a New Year countdown held at 12 noon on 31 December, so young children can enjoy the cheers, confetti and toasts without staying up late."},
  {"q": "What time can kids celebrate New Year early?", "a": "Families can count down with places that reach midnight earlier. In the US Eastern time zone, midnight in London arrives at 7pm; in the UK, midnight in Sydney arrives at 1pm on 31 December."},
  {"q": "What are countdown bags for New Year's Eve?", "a": "Countdown bags are small bags or envelopes, one for each hour of the evening, each holding an activity, snack or small treat. Children open one every hour until the final countdown."}]
}
}

NY_EXPAND = {
"new-year-wishes-for-sister": {
 "title": "New Year Wishes for Sister 2027: {n} Sweet and Funny Messages",
 "groups": [
  {"heading": "Heartfelt New Year messages for your sister", "items": [
   "Happy New Year, sis. Thank you for being my first friend and my forever one.",
   "You're the person I call first with every bit of news. Here's to another year of long phone calls.",
   "Happy New Year to my sister, my secret-keeper and my biggest cheerleader.",
   "I hope 2027 gives you back all the kindness you give everyone else. Happy New Year.",
   "Whatever this year brings, you'll always have me in your corner. Happy New Year, sis.",
   "Thank you for every laugh, every borrowed jumper and every pep talk last year. Love you."]},
  {"heading": "New Year wishes for your sister and her family", "items": [
   "Happy New Year to you, your lovely family and your very lucky kids. They have the best mum.",
   "Wishing you and your partner a happy, healthy and peaceful 2027.",
   "Happy New Year! I hope this year brings your family lots of adventures and a few lie-ins.",
   "To my sister and her gang: Happy New Year from your favourite aunt (or uncle). See you soon!",
   "Wishing your whole household a year of good health, happy times and plenty of family dinners.",
   "Happy New Year, sis. Watching you build such a happy home is one of my favourite things."]}
 ],
 "how": {"h2": "How to write a New Year message to your sister", "html": "<p>Sisters can spot a generic message a mile off, so make yours sound like you.</p><ul><li><strong>Use a memory:</strong> a holiday, an old argument that's funny now, a song you both still know every word to.</li><li><strong>Mix sweet and silly:</strong> a heartfelt line followed by a gentle tease often sums up a sister relationship perfectly.</li><li><strong>Look ahead together:</strong> suggest a plan for 2027, like a trip, a concert or a regular phone call.</li><li><strong>Include her family:</strong> if she has a partner or children, a line for them shows you care about her whole world.</li></ul><p>Writing to the rest of the family? See <a href=\"/new-year-wishes-for-brother/\">New Year wishes for your brother</a> and <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What is a heartfelt New Year message for a sister?", "a": "\"Happy New Year, sis. Thank you for being my first friend and my forever one. Whatever 2027 brings, I'm always in your corner.\" Adding a shared memory makes it even more personal."}]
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
    print("20261205 merged")
