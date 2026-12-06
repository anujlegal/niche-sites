"""6 Dec 2026 scheduled run: 3 new pages per site plus one expanded page per site.
All messages are original writing. Dates checked against GOV.UK / OPM data already verified in seed/schoolholidays.py
and computed with Python; Goat year dates checked against China Highlights. Run once; merges into content JSON."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

def n_items(d): return sum(len(g["items"]) for g in d["groups"])

# ---------------------------------------------------------------- CHRISTMAS
XMAS_LISTS = {
"christmas-wishes-for-pastor": {
 "section": "wishes", "nav": "For Your Pastor",
 "title": "Christmas Wishes for Pastor 2026: {n} Card Messages",
 "meta": "Christmas wishes for your pastor in 2026: thank-you messages, blessings for the pastor and family, short card lines and notes from the whole church.",
 "h1": "Christmas Wishes for Your Pastor",
 "intro": "<p>A good Christmas message for a pastor thanks them for their care and teaching this year, wishes them and their family a restful, joyful Christmas and asks God to bless them. Below are heartfelt thank-you messages, blessings, notes for the pastor's family, words from the whole church and short lines for cards.</p><p>Pastors give a great deal in December, with extra services, visits and late nights, so a kind card is often treasured. For scripture to add, see <a href=\"/christmas-bible-verses/\">Christmas Bible verses</a>, and for more faith-based wording, try <a href=\"/religious-christmas-wishes/\">religious Christmas wishes</a>.</p>",
 "groups": [
  {"heading": "Thank-you Christmas messages for your pastor", "items": [
   "Merry Christmas, Pastor. Thank you for leading us with such patience, faith and kindness this year.",
   "Thank you for every sermon, every visit and every prayer you said for our family. Have a blessed Christmas.",
   "Pastor, your teaching has helped us understand God's Word in a new way. Thank you, and Merry Christmas.",
   "Thank you for being there for us in a hard year. We saw Christ's love in the way you cared for us. Merry Christmas.",
   "Merry Christmas to a pastor who preaches it on Sunday and lives it on Monday. Thank you for your example.",
   "We are so grateful for your faithful service to our church. May you feel that gratitude this Christmas.",
   "Thank you for the hospital visits, the phone calls and the quiet words of encouragement. Have a joyful Christmas.",
   "Pastor, thank you for pointing us to Jesus again and again. Wishing you a peaceful and happy Christmas."]},
  {"heading": "Christmas blessings for your pastor", "items": [
   "May the Prince of Peace fill your heart with rest and joy this Christmas, Pastor.",
   "Praying that God refreshes you this Christmas as much as you have refreshed us all year.",
   "May the light of Christ shine on you and your home this Christmas and in the year ahead.",
   "Wishing you a Christmas full of God's peace, and a new year full of His strength for your ministry.",
   "May the One you serve so faithfully bless you abundantly this Christmas.",
   "We pray for rest for your body, peace for your mind and joy for your spirit this Christmas.",
   "May the wonder of the manger feel new to you this year, Pastor. Merry Christmas."]},
  {"heading": "Christmas wishes for the pastor and family", "items": [
   "Merry Christmas to Pastor and family. Thank you for sharing your lives with our church.",
   "Wishing you and your family a Christmas with time to rest, laugh and simply be together.",
   "To our pastor's family: thank you for the evenings and weekends you give up so he can serve us. Merry Christmas.",
   "May your home be full of peace and your table full of joy this Christmas. Blessings to you all.",
   "Merry Christmas to the whole family at the manse. We are so thankful for each of you.",
   "Wishing your family a calm and happy Christmas after a busy season of serving others."]},
  {"heading": "Christmas messages for your pastor from the church", "items": [
   "From all of us at church: thank you for shepherding us so faithfully. Merry Christmas, Pastor.",
   "The whole congregation wishes you a blessed Christmas and a well-earned rest after the services.",
   "Merry Christmas from your church family. We love you and we're grateful for you.",
   "Thank you for building a church where everyone feels welcome. Merry Christmas from all of us.",
   "From the choir, the youth group and every pew: Merry Christmas, Pastor, and thank you.",
   "We couldn't ask for a more caring pastor. Wishing you a joyful Christmas from the whole fellowship."]},
  {"heading": "Christmas wishes for a youth pastor or new pastor", "items": [
   "Merry Christmas! Thank you for the energy, patience and pizza you give our young people every week.",
   "Our kids talk about youth group all the time. Thank you for investing in them. Have a wonderful Christmas.",
   "Welcome to your first Christmas with us, Pastor. We're so glad God brought you here.",
   "Merry Christmas to our new pastor and family. We pray this church quickly feels like home."]},
  {"heading": "Short Christmas messages for pastor cards", "items": [
   "Merry Christmas, Pastor. Thank you for all you do.",
   "Blessings to you and your family this Christmas.",
   "Grateful for your ministry. Merry Christmas!",
   "Wishing you rest, peace and joy this Christmas.",
   "Thank you for shepherding us. God bless you.",
   "Merry Christmas from your church family.",
   "Praying for a peaceful Christmas for you, Pastor."]}
 ],
 "how": {"h2": "How to write a Christmas card to your pastor", "html": "<p>Your pastor reads a lot of cards in December. The ones that stay with them are short, sincere and specific.</p><ul><li><strong>Name one thing that helped you:</strong> a sermon, a visit, a prayer at a funeral or a word of advice. Specific thanks means far more than general praise.</li><li><strong>Remember their family:</strong> pastors' spouses and children share the busy season, so a line for them is always welcome.</li><li><strong>Wish them rest:</strong> Christmas is one of the busiest weeks of a pastor's year, and a wish for a quiet day afterwards shows you understand.</li><li><strong>Add a verse if you like:</strong> Luke 2:14 or Isaiah 9:6 suit a pastor's card well.</li><li><strong>Include a small gift if appropriate:</strong> a book voucher, a coffee shop card or a home-baked treat says thank you without fuss.</li></ul><p>For other people at church, see <a href=\"/christmas-wishes-for-teachers/\">Christmas wishes for teachers</a> and <a href=\"/christmas-prayers-for-family/\">Christmas prayers for family</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to a pastor?", "a": "Thank them for something specific, wish them and their family a blessed Christmas and add a short prayer or verse. For example: \"Thank you for your faithful teaching this year. Praying for a restful, joyful Christmas for you and your family.\""},
  {"q": "What is a short Christmas blessing for a pastor?", "a": "\"May the Prince of Peace fill your heart with rest and joy this Christmas.\" Short blessings like this fit easily in a card or gift tag."},
  {"q": "Should you give your pastor a Christmas gift?", "a": "It isn't expected, but many church members give a card or a small gift such as a book, a gift card or something homemade. Some churches also collect a joint gift from the congregation."},
  {"q": "How do you thank a pastor at Christmas on behalf of the church?", "a": "Write from the whole congregation and focus on their care and teaching: \"From all of us at church, thank you for shepherding us so faithfully. Merry Christmas.\" It can be read out at a service or written in a group card."}]
},
"christmas-wishes-for-nurses-and-doctors": {
 "section": "wishes", "nav": "For Nurses and Doctors",
 "title": "Christmas Wishes for Nurses and Doctors 2026: {n} Messages",
 "meta": "Christmas wishes for nurses and doctors in 2026: thank-you messages from patients and families, notes for staff working on Christmas Day and short card lines.",
 "h1": "Christmas Wishes for Nurses and Doctors",
 "intro": "<p>The best Christmas message for a nurse or doctor is a simple, specific thank you: say what their care meant to you, wish them a merry Christmas and, if they're working over the holidays, hope their shift is calm. Below are messages from patients and families, notes for staff on duty at Christmas, wishes from colleagues and short lines for cards and boxes of chocolates.</p><p>Many hospital teams keep thank-you cards on the staff room wall for months, so your words can lift a whole ward. For more general wording, see <a href=\"/christmas-card-messages/\">Christmas card messages</a>.</p>",
 "groups": [
  {"heading": "Thank-you Christmas messages for nurses", "items": [
   "Merry Christmas, and thank you for the kindness you showed me when I needed it most.",
   "Thank you for every gentle word, every cup of tea and every 3am check. Have a wonderful Christmas.",
   "You made a frightening time feel bearable. Thank you, and Merry Christmas to the whole nursing team.",
   "To the nurses on Ward 6: thank you for treating Dad with such dignity and care. Merry Christmas.",
   "Merry Christmas to the nurse who always had time to listen. You made a real difference to our family.",
   "Thank you for your skill, your patience and your sense of humour. We'll never forget your care.",
   "Wishing the best nurses we know a merry Christmas and a much-deserved rest."]},
  {"heading": "Thank-you Christmas messages for doctors", "items": [
   "Merry Christmas, Doctor. Thank you for explaining everything so clearly and for never rushing us.",
   "Thank you for your care this year. Because of you, we're spending Christmas at home together.",
   "Wishing you a peaceful Christmas, and thank you for the time, skill and compassion you give your patients.",
   "Thank you for listening, for answering every question and for treating me as a person, not a case. Merry Christmas.",
   "To our family doctor: thank you for looking after all of us this year. Have a lovely Christmas.",
   "Merry Christmas to the team who got me back on my feet. I'm so grateful for every one of you.",
   "Thank you for your calm in the middle of our worst week. Wishing you joy and rest this Christmas."]},
  {"heading": "Christmas wishes for nurses and doctors working on Christmas Day", "items": [
   "Thank you for giving up your Christmas so others can be safe. We hope your shift is quiet and kind.",
   "Merry Christmas to everyone working tonight. You are the reason so many families can celebrate.",
   "Wishing you a calm shift, plenty of chocolates and a proper Christmas dinner when you get home.",
   "To the night shift on Christmas Eve: thank you. We hope you get some sleep and some festive cheer.",
   "Merry Christmas to the people who keep the lights on in the hospital while the rest of us sleep.",
   "Sending warm wishes to every nurse, doctor, porter and healthcare assistant on duty this Christmas."]},
  {"heading": "Christmas messages from a patient's family", "items": [
   "Thank you for caring for Mum as if she were your own. Merry Christmas from all of us.",
   "Our family is together this Christmas because of your skill and care. We can't thank you enough.",
   "Thank you for the comfort you gave us in a very hard time. We'll remember your kindness every Christmas.",
   "Merry Christmas to the neonatal team. Our little one is home for their first Christmas thanks to you.",
   "Thank you for keeping us informed and for always having a smile for the children. Merry Christmas."]},
  {"heading": "Christmas wishes for healthcare colleagues", "items": [
   "Merry Christmas to the best team I've ever worked with. We got through this year together.",
   "Thanks for covering shifts, sharing snacks and keeping each other going. Have a brilliant Christmas.",
   "Wishing my favourite ward a merry Christmas. May the bleeps be few and the biscuits plentiful.",
   "To my fellow nurses: thank you for your strength and your laughter. Merry Christmas, all.",
   "Merry Christmas to the doctors and nurses who make hard days easier just by being on shift with me.",
   "Here's to a Christmas with no double shifts and a new year with full staffing. Merry Christmas, team."]},
  {"heading": "Short Christmas messages for medical staff", "items": [
   "Merry Christmas, and thank you for your care.",
   "Thank you for everything you do. Happy Christmas!",
   "With heartfelt thanks this Christmas.",
   "Wishing you a calm shift and a merry Christmas.",
   "Grateful for you. Merry Christmas to the whole team.",
   "Thank you for being amazing. Have a lovely Christmas.",
   "Season's greetings and thank you from a grateful patient."]}
 ],
 "how": {"h2": "How to thank nurses and doctors at Christmas", "html": "<p>Healthcare staff often say a thank-you card is the best gift they receive. A few tips help yours mean even more.</p><ul><li><strong>Be specific:</strong> mention the ward, the date or something they did, such as sitting with you before surgery. Staff love knowing what made a difference.</li><li><strong>Address the whole team:</strong> many people cared for you behind the scenes, so include healthcare assistants, porters, cleaners and receptionists.</li><li><strong>Choose shareable gifts:</strong> a tin of chocolates, biscuits or fruit that can sit in the staff room is ideal. Check local policy, as some hospitals limit individual gifts.</li><li><strong>Think of those on shift:</strong> a card delivered on Christmas Eve or Christmas Day is a lovely boost for staff who are away from their families.</li><li><strong>Respect privacy:</strong> if you post a thank-you message online, avoid naming staff or sharing medical details without permission.</li></ul><p>Thanking others in your life too? See <a href=\"/christmas-wishes-for-neighbours/\">Christmas wishes for neighbours</a> and <a href=\"/christmas-wishes-for-teachers/\">Christmas wishes for teachers</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card to nurses?", "a": "Thank them for something specific and wish them a merry Christmas. For example: \"Thank you for the kindness and care you showed Dad on Ward 6. Merry Christmas to the whole nursing team.\""},
  {"q": "What is a good Christmas message for a doctor?", "a": "\"Thank you for your care this year. Because of you, we're spending Christmas at home together. Merry Christmas.\" Mentioning how their care changed things for you makes the message personal."},
  {"q": "What can I say to healthcare workers working on Christmas Day?", "a": "Thank them for giving up their Christmas and wish them a calm shift: \"Thank you for being here today so others can be safe. We hope your shift is quiet and you get a proper Christmas dinner later.\""},
  {"q": "Is it OK to give nurses a Christmas gift?", "a": "A card and a shareable treat such as chocolates or biscuits for the staff room is a common, welcome gesture. Hospitals often have policies on individual gifts, so a team gift is usually the safest choice."}]
}
}

XMAS_ARTICLES = {
"christmas-movies-to-watch-with-family": {
 "title": "Christmas Movies to Watch With Family: 25 Best Picks",
 "meta": "The best Christmas movies to watch with family: 25 classic, animated and comedy films with release years, who they suit and ideas for a cosy film night.",
 "h1": "Christmas Movies to Watch With Family",
 "nav": "Family Christmas Movies",
 "intro": "<p>The best Christmas movies to watch with family are the ones every age can enjoy together: timeless classics like <em>It's a Wonderful Life</em>, gentle animations like <em>The Snowman</em> and big-hearted comedies like <em>Elf</em> and <em>Home Alone</em>. Below are 25 picks sorted into classics, films for little ones, family comedies and choices for older children and teens.</p><p>We've included the release year and a note on who each film suits. US ratings are shown where helpful, but check the rating and content advice in your own country before a family viewing. Planning the whole evening? See our <a href=\"/christmas-eve-traditions/\">Christmas Eve traditions</a> and <a href=\"/christmas-party-games/\">Christmas party games</a>.</p>",
 "sections": [
  {"h2": "Classic Christmas films for all ages", "html": "<ol><li><strong>It's a Wonderful Life (1946):</strong> Frank Capra's story of George Bailey (James Stewart), who is shown what his town would be like without him. Best for older children and adults, and a perfect Christmas Eve film.</li><li><strong>Miracle on 34th Street (1947):</strong> a department store Santa claims to be the real thing and ends up in court. Edmund Gwenn won an Oscar for his role as Kris Kringle.</li><li><strong>White Christmas (1954):</strong> Bing Crosby and Danny Kaye star in this musical built around Irving Berlin's songs. Lovely for families who enjoy singing along.</li><li><strong>Scrooge (1951):</strong> Alastair Sim's Ebenezer Scrooge is still many people's favourite version of Dickens' <em>A Christmas Carol</em>. The ghosts may be a little spooky for very young children.</li><li><strong>Rudolph the Red-Nosed Reindeer (1964):</strong> the stop-motion TV special narrated by Burl Ives, with the Island of Misfit Toys. Short and sweet for small children.</li><li><strong>A Charlie Brown Christmas (1965):</strong> Charlie Brown searches for the true meaning of Christmas, with Vince Guaraldi's famous jazz soundtrack. Under half an hour long.</li><li><strong>How the Grinch Stole Christmas! (1966):</strong> the animated TV special directed by Chuck Jones and narrated by Boris Karloff. A short, perfect introduction to Dr. Seuss's story.</li></ol>"},
  {"h2": "Christmas films for little ones", "html": "<ol start=\"8\"><li><strong>Frosty the Snowman (1969):</strong> a short Rankin/Bass special narrated by Jimmy Durante about a snowman brought to life by a magic hat.</li><li><strong>The Snowman (1982):</strong> the wordless animation of Raymond Briggs' book, first shown on Channel 4, with the song \"Walking in the Air\". Gentle, beautiful and only about half an hour long.</li><li><strong>The Muppet Christmas Carol (1992, rated G):</strong> Michael Caine plays Scrooge alongside Kermit and friends. Funny, faithful to Dickens and a brilliant first <em>Christmas Carol</em> for children.</li><li><strong>The Polar Express (2004, rated G):</strong> a boy boards a magical train to the North Pole in this film of Chris Van Allsburg's book, with Tom Hanks in several roles.</li><li><strong>Arthur Christmas (2011):</strong> Aardman's comedy about Santa's clumsy younger son and his mission to deliver one forgotten present. Clever enough for parents too.</li><li><strong>The Grinch (2018):</strong> Illumination's bright, gentle animated version of the Dr. Seuss story, ideal for younger viewers.</li><li><strong>Klaus (2019):</strong> a Netflix animation about a postman and a reclusive toymaker that imagines how the Santa legend began. It was nominated for the Oscar for Best Animated Feature.</li></ol>"},
  {"h2": "Family Christmas comedies", "html": "<ol start=\"15\"><li><strong>Home Alone (1990, rated PG):</strong> Kevin (Macaulay Culkin) is accidentally left behind at Christmas and defends the house from two burglars. Written by John Hughes and directed by Chris Columbus.</li><li><strong>Home Alone 2: Lost in New York (1992):</strong> Kevin ends up alone in New York at Christmas. Great as a double bill with the first film.</li><li><strong>The Santa Clause (1994):</strong> Tim Allen plays a dad who accidentally becomes Santa. A favourite for primary-age children.</li><li><strong>Jingle All the Way (1996):</strong> Arnold Schwarzenegger races around town on Christmas Eve hunting for the year's must-have toy.</li><li><strong>Elf (2003, rated PG):</strong> Will Ferrell plays Buddy, a human raised by elves who travels to New York to find his father. Directed by Jon Favreau and loved by every age.</li><li><strong>Nativity! (2009):</strong> Martin Freeman plays a teacher who rashly claims Hollywood is coming to his school nativity play. A British favourite, rated U in the UK.</li><li><strong>The Christmas Chronicles (2018):</strong> Kurt Russell is a fun, rock-and-roll Santa in this Netflix adventure about two siblings who try to catch him on camera.</li></ol>"},
  {"h2": "Christmas films for older children and teens", "html": "<ol start=\"22\"><li><strong>National Lampoon's Christmas Vacation (1989, rated PG-13):</strong> Chevy Chase tries to give his family a perfect Christmas and gets everything wrong. Best for teens and adults.</li><li><strong>A Christmas Story (1983):</strong> young Ralphie wants only one thing for Christmas, a Red Ryder BB gun. A nostalgic comedy that suits older children.</li><li><strong>The Nightmare Before Christmas (1993):</strong> Jack Skellington of Halloween Town discovers Christmas. Produced by Tim Burton and directed by Henry Selick, it can be a bit dark for younger children.</li><li><strong>A Christmas Carol (2009):</strong> Robert Zemeckis' animated version starring Jim Carrey. Impressive to watch, but some scenes are genuinely scary for little ones.</li></ol>"},
  {"h2": "How to plan a family Christmas movie night", "html": "<ul><li><strong>Let everyone choose one film:</strong> write titles on slips of paper and pull them from a Santa hat, or give each family member one night of the week.</li><li><strong>Start early with young children:</strong> short specials like <em>The Snowman</em> or <em>A Charlie Brown Christmas</em> fit before bedtime.</li><li><strong>Make it an event:</strong> pyjamas, blankets, popcorn and hot chocolate turn an ordinary evening into a tradition.</li><li><strong>Check where to watch in advance:</strong> streaming services change their Christmas line-ups every year, so look up each film a few days before.</li><li><strong>Try a film advent calendar:</strong> pick one Christmas film for each night in December, mixing short specials with full-length films.</li></ul><p>Want something to say over the holidays as well? Our <a href=\"/merry-christmas-wishes/\">Merry Christmas wishes</a> and <a href=\"/christmas-jokes/\">Christmas jokes</a> are ready to share.</p>"}
 ],
 "faqs": [
  {"q": "What is the best Christmas movie to watch with family?", "a": "Elf, Home Alone, The Muppet Christmas Carol and The Polar Express are among the most popular family Christmas films because children and adults both enjoy them. For a classic, many families choose It's a Wonderful Life."},
  {"q": "What Christmas movies are good for toddlers?", "a": "Short, gentle films work best for toddlers: The Snowman, Rudolph the Red-Nosed Reindeer, Frosty the Snowman, A Charlie Brown Christmas and The Grinch (2018) are all good choices."},
  {"q": "What is the oldest classic Christmas movie still popular today?", "a": "It's a Wonderful Life (1946) and Miracle on 34th Street (1947) are two of the oldest Christmas films that families still watch every year."},
  {"q": "Are there Christmas movies for teenagers and adults?", "a": "Yes. National Lampoon's Christmas Vacation (rated PG-13), A Christmas Story and The Nightmare Before Christmas suit older children and teens better than very young viewers."},
  {"q": "How many Christmas movies should we watch in December?", "a": "There's no rule. Some families watch one film each weekend, while others do a film advent calendar with a short special or full film every night from 1 to 24 December."}]
}
}

XMAS_EXPAND = {
"christmas-wishes-for-coworkers": {
 "title": "Christmas Wishes for Coworkers 2026: {n} Messages",
 "groups": [
  {"heading": "Christmas wishes for a coworker leaving or new to the team", "items": [
   "Welcome to the team, and Merry Christmas! We're glad you joined us in time for the festive lunch.",
   "Your first Christmas with us, and it already feels like you've always been here. Have a great break.",
   "Merry Christmas, and good luck in the new job. The office won't be the same without you.",
   "Thank you for everything you taught me this year. Wishing you a merry Christmas and a brilliant next chapter.",
   "Merry Christmas to a colleague who made Mondays bearable. Keep in touch in the new year."]},
  {"heading": "Christmas wishes for remote and hybrid colleagues", "items": [
   "Merry Christmas! Thanks for making a team of little video squares feel like real friends.",
   "Wishing you a happy Christmas from the other side of the screen. Please, mute yourself and relax.",
   "Merry Christmas to my favourite teammate in a different time zone. Enjoy the break.",
   "Thanks for all the late-night messages and early-morning calls. Have a well-earned rest this Christmas.",
   "Happy holidays! Here's hoping we finally meet in person in the new year."]}
 ],
 "how": {"h2": "How to write a Christmas message to a coworker", "html": "<p>Work Christmas cards should be warm but professional. These tips keep the tone right.</p><ul><li><strong>Thank them for something real:</strong> help on a project, covering for you or simply making the office fun.</li><li><strong>Keep humour light:</strong> jokes about printers and meetings are safe; anything personal belongs in a card to a close friend.</li><li><strong>Use inclusive wording if unsure:</strong> \"Happy holidays\" or \"Season's greetings\" suits colleagues who may not celebrate Christmas.</li><li><strong>Sign a group card with a line, not just a name:</strong> one sentence makes a shared card feel personal.</li><li><strong>Remember remote colleagues:</strong> an e-card or chat message means a lot to people who miss the office party.</li></ul><p>Writing to others at work? See <a href=\"/christmas-wishes-for-boss/\">Christmas wishes for your boss</a> and <a href=\"/christmas-messages-for-employees/\">Christmas messages for employees</a>.</p>"},
 "faqs": [
  {"q": "What do you write in a Christmas card for a coworker you don't know well?", "a": "Keep it short and friendly: \"Merry Christmas and thank you for all your help this year. Enjoy the break!\" It's warm without being overfamiliar."}]
}
}

# ---------------------------------------------------------------- NEW YEAR
NY_LISTS = {
"first-day-of-2027-captions": {
 "section": "captions", "nav": "First Day Captions",
 "title": "First Day of 2027 Captions: {n} Ideas for Instagram",
 "meta": "First day of 2027 captions for Instagram, TikTok and WhatsApp: short, funny, hopeful and aesthetic lines for your 1 January 2027 posts and stories.",
 "h1": "First Day of 2027 Captions",
 "intro": "<p>A good first day of 2027 caption is short and hopeful: it marks the fresh start, says how you feel about the year ahead and fits the photo, whether that's a sunrise, a lazy brunch or a pile of party hats. Below are short, hopeful, funny, aesthetic and cosy captions for 1 January 2027, which falls on a Friday.</p><p>Use them on Instagram, TikTok, Facebook or WhatsApp status. For midnight posts, see our <a href=\"/new-year-instagram-captions/\">New Year Instagram captions</a>, and for messages to send friends, try <a href=\"/happy-new-year-2027-wishes/\">Happy New Year 2027 wishes</a>.</p>",
 "groups": [
  {"heading": "Short first day of 2027 captions", "items": [
   "Day one of 2027.",
   "Page 1 of 365.",
   "Fresh start, fresh air.",
   "Hello, 2027. Be kind.",
   "New year, same coffee order.",
   "First sunrise of 2027.",
   "Starting slow, starting strong.",
   "1/1/27 and feeling good.",
   "Chapter 2027 starts now."]},
  {"heading": "Hopeful captions for the first day of the year", "items": [
   "Today is a blank page, and I'm writing something good.",
   "Leaving last year's worries where they belong. Hello, 2027.",
   "First day of 2027, and all I want is more of what makes me happy.",
   "This year I'm choosing calm, growth and people who feel like home.",
   "365 new chances. Here's the first one.",
   "No pressure, no big resolutions. Just a quiet promise to be a little better each day.",
   "The first light of 2027 always feels like a promise.",
   "Starting the year grateful for everything that got me here."]},
  {"heading": "Funny first day of 2027 captions", "items": [
   "First day of 2027 and I've already broken three resolutions. Personal best.",
   "My 2027 plan so far: leftovers, sofa, nap.",
   "New year, new me. Same pyjamas, though.",
   "Day one of 2027, powered by cold pizza and good intentions.",
   "Still writing 2026 on everything. Give me a week.",
   "Starting the year exactly as I mean to go on: horizontal.",
   "2027 goals: drink water, answer messages, find my other sock.",
   "First day of 2027 and the gym is already scared of me. From a distance."]},
  {"heading": "Aesthetic captions for 1 January 2027", "items": [
   "Golden light, clean slate.",
   "Soft mornings and new beginnings.",
   "Cold air, warm heart, new year.",
   "Sunrise on a brand new year.",
   "Slow start, big dreams.",
   "Quiet streets and fresh plans.",
   "First frost, first coffee, first day."]},
  {"heading": "Cosy and family captions for New Year's Day", "items": [
   "New Year's Day with my favourite people. The best way to start 2027.",
   "Brunch, board games and too much chocolate. Perfect first day.",
   "First walk of 2027 with the family. Cheeks cold, hearts full.",
   "Starting the year the way we ended the last one: together.",
   "Day one of 2027, spent doing absolutely nothing with people I love.",
   "Pyjamas on, film on, 2027 on."]},
  {"heading": "Motivational first day of 2027 captions", "items": [
   "Day one or one day. I'm choosing day one.",
   "Small steps every day. Starting today.",
   "Showing up for myself, starting 1 January.",
   "2027 won't change me. I'll change me, and 2027 can watch.",
   "The best time to start was yesterday. The next best is today.",
   "This is the year I stop waiting for the right moment."]}
 ],
 "how": {"h2": "How to write a first day of the year caption", "html": "<p>Your first post of the year sets the tone, so keep it simple and true to you.</p><ul><li><strong>Match the photo:</strong> a sunrise suits a hopeful line, a messy brunch suits something funny.</li><li><strong>Keep it short:</strong> captions under 10 words are easy to read on a story or a busy feed.</li><li><strong>Add one personal detail:</strong> where you are, who you're with or one goal for the year.</li><li><strong>Use the date:</strong> \"1/1/27\" or \"Day one of 2027\" makes the post easy to find when you look back next year.</li><li><strong>Finish with a question:</strong> \"What's your one goal for 2027?\" invites friends to reply.</li></ul><p>Need a goal to share? See <a href=\"/new-year-resolution-ideas/\">New Year resolution ideas</a> and <a href=\"/how-to-keep-new-year-resolutions/\">how to keep New Year resolutions</a>.</p>"},
 "faqs": [
  {"q": "What is a good caption for the first day of 2027?", "a": "Short, hopeful lines work best, such as \"Page 1 of 365\", \"Day one of 2027\" or \"Today is a blank page, and I'm writing something good.\" Pick one that matches your photo."},
  {"q": "What day of the week is the first day of 2027?", "a": "The first day of 2027, 1 January 2027, falls on a Friday, which makes New Year's Day part of a long weekend in many countries."},
  {"q": "What is a funny caption for New Year's Day?", "a": "\"New year, new me. Same pyjamas, though\" and \"My 2027 plan so far: leftovers, sofa, nap\" are light, relatable choices for a lazy New Year's Day post."},
  {"q": "What should I post on 1 January?", "a": "Popular New Year's Day posts include the first sunrise of the year, a family walk or brunch, a photo dump from New Year's Eve and a short list of goals for the year ahead."}]
}
}

NY_ARTICLES = {
"chinese-zodiac-2027-year-of-the-goat": {
 "title": "Chinese Zodiac 2027: Year of the Fire Goat Explained",
 "meta": "Chinese zodiac 2027 is the Year of the Fire Goat, starting 6 February 2027. See Goat birth years, traits, compatibility, lucky colours and what it means.",
 "h1": "Chinese Zodiac 2027: The Year of the Fire Goat",
 "nav": "Year of the Goat 2027",
 "intro": "<p>2027 is the <strong>Year of the Goat</strong> in the Chinese zodiac, and specifically a <strong>Fire Goat</strong> year. It begins on Lunar New Year, <strong>Saturday 6 February 2027</strong>, and runs until 25 January 2028, the day before the Year of the Monkey begins.</p><p>Below we explain what the Fire Goat means, list the Goat birth years, and cover the traditional personality traits, compatibility and lucky colours linked to the sign. For how the festival itself is celebrated, see our guide to <a href=\"/lunar-new-year-2027/\">Lunar New Year 2027</a>.</p>",
 "sections": [
  {"h2": "When does the Year of the Goat 2027 start and end?", "html": "<ul><li><strong>Starts:</strong> Saturday 6 February 2027 (Lunar New Year's Day)</li><li><strong>Lunar New Year's Eve:</strong> Friday 5 February 2027</li><li><strong>Ends:</strong> Tuesday 25 January 2028</li><li><strong>Next sign:</strong> Year of the Monkey, from 26 January 2028</li><li><strong>Previous sign:</strong> Year of the Horse (2026)</li></ul><p>Because the zodiac year follows the lunar calendar, it doesn't start on 1 January. Anyone born in January or early February should check the exact Lunar New Year date for their birth year to find their sign.</p>"},
  {"h2": "What is a Fire Goat year?", "html": "<p>The Chinese zodiac combines twelve animals with five elements: Wood, Fire, Earth, Metal and Water. Each animal and element pairing returns only once every 60 years. In the traditional sexagenary cycle, 2027 is written <em>dīng wèi</em> (丁未): <em>dīng</em> is a Fire stem and <em>wèi</em> is the Goat branch.</p><p>The last Fire Goat year was 1967, and the next will be 2087. The sign itself is translated as Goat, Sheep or Ram, because the Chinese character <em>yáng</em> (羊) can mean any of the three, so you'll see \"Year of the Sheep 2027\" used too.</p>"},
  {"h2": "Goat years and birth dates", "html": "<p>You're a Goat if you were born in one of these lunar years. The date shown is when that Goat year began:</p><ul><li><strong>1931 (Metal Goat):</strong> from 17 February 1931</li><li><strong>1943 (Water Goat):</strong> from 5 February 1943</li><li><strong>1955 (Wood Goat):</strong> from 24 January 1955</li><li><strong>1967 (Fire Goat):</strong> from 9 February 1967</li><li><strong>1979 (Earth Goat):</strong> from 28 January 1979</li><li><strong>1991 (Metal Goat):</strong> from 15 February 1991</li><li><strong>2003 (Water Goat):</strong> from 1 February 2003</li><li><strong>2015 (Wood Goat):</strong> from 19 February 2015</li><li><strong>2027 (Fire Goat):</strong> from 6 February 2027</li></ul><p>For example, someone born on 20 January 2003 is a Horse, because the Water Goat year didn't begin until 1 February 2003.</p>"},
  {"h2": "Goat personality traits in Chinese astrology", "html": "<p>In traditional Chinese astrology, people born in Goat years are described as gentle, creative, kind and sympathetic. They are said to value harmony, close friendships and a peaceful home, and to have a strong artistic streak.</p><p>The same tradition says Goats can be shy, indecisive or prone to worry, and that they do best with steady support around them. Fire is linked with energy and warmth, so Fire Goats are often described as more outgoing and expressive than other Goats. These descriptions are cultural beliefs rather than science, but they're a big part of the fun of the zodiac.</p>"},
  {"h2": "Goat compatibility", "html": "<p>Traditional zodiac compatibility charts usually list these matches for the Goat:</p><ul><li><strong>Best matches:</strong> Rabbit, Horse and Pig. The Goat, Rabbit and Pig form one of the four traditional \"harmony\" groups of three.</li><li><strong>More challenging matches:</strong> Ox, Tiger and Dog. The Ox sits opposite the Goat on the zodiac wheel and is traditionally seen as its clash sign.</li></ul><p>Many people treat compatibility as light-hearted, and plenty of happy couples ignore it completely.</p>"},
  {"h2": "Lucky colours, numbers and flowers for the Goat", "html": "<p>Guides to the Chinese zodiac commonly list the following as lucky for people born in Goat years:</p><ul><li><strong>Lucky numbers:</strong> 2 and 7, and numbers containing them, such as 27</li><li><strong>Lucky colours:</strong> brown, red and purple</li><li><strong>Lucky flowers:</strong> carnations and primroses</li></ul><p>Lists vary from source to source, so treat them as tradition rather than rules.</p>"},
  {"h2": "2027 for people born in Goat years", "html": "<p>When your own zodiac animal comes round again, the year is called your <em>běnmìngnián</em> (本命年), or \"birth sign year\". Tradition holds that it can be a year of change, so many people wear something red, such as red socks, a red bracelet or red underwear, often given as a gift, for protection and luck.</p><p>If you have Goat friends or family, a red gift and a warm greeting such as <em>Yángnián dàjí</em> (羊年大吉), \"great luck in the Year of the Goat\", make a thoughtful gesture. Find more greetings in <a href=\"/happy-new-year-in-different-languages/\">Happy New Year in different languages</a>.</p>"}
 ],
 "faqs": [
  {"q": "What Chinese zodiac year is 2027?", "a": "2027 is the Year of the Goat, also called the Year of the Sheep. It is a Fire Goat year, starting on 6 February 2027 and ending on 25 January 2028."},
  {"q": "When does the Year of the Goat start in 2027?", "a": "The Year of the Goat starts on Lunar New Year, Saturday 6 February 2027. Lunar New Year's Eve, the night of the reunion dinner, is Friday 5 February."},
  {"q": "What years are the Year of the Goat?", "a": "Recent Goat years are 1943, 1955, 1967, 1979, 1991, 2003, 2015 and 2027. If you were born in January or early February, check the Lunar New Year date for your birth year."},
  {"q": "Is 2027 the Year of the Goat or the Sheep?", "a": "Both names are correct. The Chinese character yáng (羊) can mean goat, sheep or ram, so the sign is translated in different ways."},
  {"q": "What element is 2027 in the Chinese zodiac?", "a": "2027 is a Fire year, making it the Year of the Fire Goat. The last Fire Goat year was 1967."}]
},
"2027-calendar-holidays-and-key-dates": {
 "title": "2027 Calendar: What Day Every Holiday Falls On",
 "meta": "2027 calendar facts: what day 2027 starts and ends, every US federal holiday and UK bank holiday, Easter, Lunar New Year and other key dates in 2027.",
 "h1": "2027 Calendar: Holidays and Key Dates",
 "nav": "2027 Calendar",
 "intro": "<p>2027 starts on a <strong>Friday</strong> and ends on a <strong>Friday</strong>. It is not a leap year, so it has 365 days, and its calendar is identical to 2021. Easter Sunday falls on 28 March 2027 and Christmas Day on a Saturday.</p><p>Below you'll find the US federal holidays and UK bank holidays for 2027, the dates of other major celebrations and a few fun calendar facts. Dates come from the US Office of Personnel Management and GOV.UK. For New Year itself, see <a href=\"/when-is-new-year-2027/\">when is New Year 2027</a>.</p>",
 "sections": [
  {"h2": "2027 at a glance", "html": "<ul><li><strong>First day:</strong> Friday 1 January 2027</li><li><strong>Last day:</strong> Friday 31 December 2027</li><li><strong>Number of days:</strong> 365 (2027 is not a leap year; the next leap year is 2028)</li><li><strong>Weekdays:</strong> 261 Mondays to Fridays</li><li><strong>Friday the 13th:</strong> only once, on Friday 13 August 2027</li><li><strong>Same calendar as:</strong> 2021 and 2010. The next year with the same calendar is 2038.</li><li><strong>ISO weeks:</strong> 52. Because 1 January falls on a Friday, ISO week 1 of 2027 begins on Monday 4 January.</li></ul>"},
  {"h2": "US federal holidays 2027", "html": "<ul><li><strong>New Year's Day:</strong> Friday, January 1</li><li><strong>Martin Luther King Jr. Day:</strong> Monday, January 18</li><li><strong>Washington's Birthday (Presidents' Day):</strong> Monday, February 15</li><li><strong>Memorial Day:</strong> Monday, May 31</li><li><strong>Juneteenth:</strong> Saturday, June 19, observed Friday, June 18</li><li><strong>Independence Day:</strong> Sunday, July 4, observed Monday, July 5</li><li><strong>Labor Day:</strong> Monday, September 6</li><li><strong>Columbus Day:</strong> Monday, October 11</li><li><strong>Veterans Day:</strong> Thursday, November 11</li><li><strong>Thanksgiving Day:</strong> Thursday, November 25</li><li><strong>Christmas Day:</strong> Saturday, December 25, observed Friday, December 24</li></ul><p>New Year's Day 2028 falls on a Saturday, so federal employees also get Friday, December 31, 2027 off as the observed holiday.</p>"},
  {"h2": "UK bank holidays 2027 (England and Wales)", "html": "<ul><li><strong>New Year's Day:</strong> Friday 1 January</li><li><strong>Good Friday:</strong> Friday 26 March</li><li><strong>Easter Monday:</strong> Monday 29 March</li><li><strong>Early May bank holiday:</strong> Monday 3 May</li><li><strong>Spring bank holiday:</strong> Monday 31 May</li><li><strong>Summer bank holiday:</strong> Monday 30 August</li><li><strong>Christmas Day (substitute day):</strong> Monday 27 December</li><li><strong>Boxing Day (substitute day):</strong> Tuesday 28 December</li></ul><p>Christmas Day and Boxing Day fall on a weekend in 2027, so the substitute days are the following Monday and Tuesday. Scotland also has 4 January (substitute for 2 January), a summer bank holiday on 2 August and St Andrew's Day on Tuesday 30 November, but no Easter Monday. Northern Ireland adds St Patrick's Day (Wednesday 17 March) and the Battle of the Boyne (Monday 12 July). See our <a href=\"/new-years-day-2027-bank-holiday/\">New Year's Day 2027 bank holiday guide</a> for opening times.</p>"},
  {"h2": "Other key dates in 2027", "html": "<ul><li><strong>Lunar New Year:</strong> Saturday 6 February (Year of the Goat)</li><li><strong>Ash Wednesday:</strong> Wednesday 10 February</li><li><strong>Valentine's Day:</strong> Sunday 14 February</li><li><strong>Mothering Sunday (UK):</strong> Sunday 7 March</li><li><strong>St Patrick's Day:</strong> Wednesday 17 March</li><li><strong>Easter Sunday:</strong> 28 March</li><li><strong>Mother's Day (US):</strong> Sunday 9 May</li><li><strong>Father's Day (US and UK):</strong> Sunday 20 June</li><li><strong>Halloween:</strong> Sunday 31 October</li><li><strong>Christmas Eve:</strong> Friday 24 December</li><li><strong>New Year's Eve:</strong> Friday 31 December</li></ul><p>Islamic holidays such as Ramadan and Eid depend on moon sightings, so their exact 2027 dates are confirmed nearer the time. Ramadan 2027 is expected to begin around 8 February. Read more about the zodiac year in <a href=\"/chinese-zodiac-2027-year-of-the-goat/\">Chinese zodiac 2027</a>.</p>"},
  {"h2": "Long weekends in 2027", "html": "<p><strong>In the US:</strong> New Year's Day (1 to 3 January), MLK Day (16 to 18 January), Presidents' Day (13 to 15 February), Memorial Day (29 to 31 May), Juneteenth (18 to 20 June), Independence Day (3 to 5 July), Labor Day (4 to 6 September), Columbus Day (9 to 11 October), and two Friday holidays in a row at the end of the year: 24 to 26 December and 31 December to 2 January 2028.</p><p><strong>In the UK:</strong> New Year (1 to 3 January), Easter (26 to 29 March, a four-day weekend), early May (1 to 3 May), spring (29 to 31 May), August (28 to 30 August) and Christmas, when the substitute days mean that Monday 27 and Tuesday 28 December are both bank holidays, leaving a three-day working week before New Year's Eve.</p>"},
  {"h2": "New Year's Day 2027 around the world", "html": "<p>1 January 2027 is a public holiday in the US, UK, Canada, Australia, New Zealand, most of Europe and the UAE, among many other countries. Because it falls on a Friday, most workers get a three-day weekend without needing a substitute day.</p><p>The first places to welcome 2027 are Kiribati's Line Islands, at 10:00 GMT on 31 December 2026. Find the full order in <a href=\"/which-country-celebrates-new-year-first/\">which country celebrates New Year first</a>.</p>"}
 ],
 "faqs": [
  {"q": "What day does 2027 start on?", "a": "2027 starts on Friday 1 January 2027 and ends on Friday 31 December 2027."},
  {"q": "Is 2027 a leap year?", "a": "No. 2027 has 365 days. The next leap year is 2028, when February has 29 days."},
  {"q": "What year has the same calendar as 2027?", "a": "2021 has exactly the same calendar as 2027, as does 2010. The next year with the same calendar will be 2038."},
  {"q": "When is Easter 2027?", "a": "Easter Sunday is 28 March 2027. Good Friday is 26 March and Easter Monday is 29 March, both bank holidays in England and Wales."},
  {"q": "What day is Christmas 2027?", "a": "Christmas Day 2027 is on a Saturday. In the US the federal holiday is observed on Friday 24 December, and in the UK the substitute bank holidays are Monday 27 and Tuesday 28 December."}]
}
}

NY_EXPAND = {
"new-year-wishes-for-brother": {
 "title": "New Year Wishes for Brother 2027: {n} Messages",
 "groups": [
  {"heading": "New Year wishes for a brother far away", "items": [
   "Happy New Year, bro. Miles apart, but you're always the first person I want to tell good news to.",
   "Wish we were seeing in 2027 together. Raise a glass for me and I'll raise one for you.",
   "Happy New Year from the other side of the world. Let's make this the year we finally visit each other.",
   "Missing our New Year's Eve chaos. Happy 2027, brother. Call me tomorrow.",
   "Different time zones, same family. Happy New Year, little brother."]},
  {"heading": "New Year wishes for your brother and his family", "items": [
   "Happy New Year to you, your partner and the kids. Can't wait to see you all in 2027.",
   "Wishing you and your family a happy, healthy 2027. You're a brilliant dad, bro.",
   "Happy New Year, brother. Give my nieces and nephews a big hug from me.",
   "Here's to a 2027 full of family days, good food and no flat-pack furniture disasters.",
   "Happy New Year to my brother and sister-in-law. Thank you for always making us feel at home."]}
 ],
 "how": {"h2": "How to write a New Year message to your brother", "html": "<p>Brothers rarely want a long speech, but a few honest words go a long way.</p><ul><li><strong>Lead with humour if that's your style:</strong> a gentle tease about football or his cooking sounds like you.</li><li><strong>Add one sincere line:</strong> \"I'm proud of you\" or \"thanks for being there\" means more than he'll admit.</li><li><strong>Mention a plan for 2027:</strong> a match, a trip or a regular call gives the message weight.</li><li><strong>Include his family:</strong> a line for his partner or children shows you care about his whole world.</li></ul><p>Messaging the rest of the family too? See <a href=\"/new-year-wishes-for-sister/\">New Year wishes for your sister</a> and <a href=\"/new-year-wishes-for-family/\">New Year wishes for family</a>.</p>"},
 "faqs": [
  {"q": "What is a heartfelt New Year message for a brother?", "a": "\"Happy New Year, bro. Thanks for always having my back. I don't say it enough, but I'm proud of you.\" Pairing a thank you with a little pride works well for brothers."}]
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
    print("20261206 merged")
