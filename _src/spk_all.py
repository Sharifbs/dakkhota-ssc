from spk_common import *
def T(rows): return '<div class="tw"><table><tr><th>English</th><th>বাংলা অর্থ</th></tr>'+''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in rows)+'</table></div>'
def D(lines): return box('def','কথোপকথন (Dialogue)','<br>'.join(f'<b>{a}:</b> {b}' for a,b in lines))
def U(n,t,lessons,mcq,sa):
  Ls=[]
  for (lt,intro,rows,dlg,tip) in lessons:
    h=(f'<p>{intro}</p>' if intro else '')+(T(rows) if rows else '')+(D(dlg) if dlg else '')+(box('tip','মনে রাখো',tip) if tip else '')
    Ls.append(L(lt,[],h))
  W(n,t,f'Unit {n}',Ls,[M(*m) for m in mcq],sa)

U(2,'Daily Routine & Habits',[
 ('Daily Activities: দৈনন্দিন কাজ','নিজের প্রতিদিনের কাজ বলতে <b>Present Simple</b> ব্যবহার হয়: I/We/You/They + verb; He/She + verb+s/es।',
  [('I wake up at 6 a.m.','আমি সকাল ৬টায় ঘুম থেকে উঠি।'),('I brush my teeth and wash my face.','আমি দাঁত ব্রাশ করি ও মুখ ধুই।'),('I have breakfast at 7.','আমি ৭টায় নাস্তা করি।'),('I go to school by bus.','আমি বাসে স্কুলে যাই।'),('I come back home at 2 p.m.','আমি দুপুর ২টায় বাড়ি ফিরি।'),('I do my homework in the evening.','সন্ধ্যায় বাড়ির কাজ করি।'),('I go to bed at 10 p.m.','রাত ১০টায় ঘুমাতে যাই।')],None,'He <b>wakes</b> up · She <b>goes</b> to school · He <b>does</b> homework · She <b>watches</b> TV (s/es যোগ হয়)।'),
 ('Frequency Words: কতবার করো','কাজ কতবার হয় বোঝাতে frequency adverb বসে মূল verb-এর আগে, কিন্তু be verb-এর পরে।',
  [('always (সবসময়, ১০০%)','I always say my prayers.'),('usually (সাধারণত)','I usually walk to school.'),('often (প্রায়ই)','I often play cricket.'),('sometimes (মাঝে মাঝে)','I sometimes watch movies.'),('rarely (কদাচিৎ)','I rarely eat fast food.'),('never (কখনো না)','I never tell lies.')],None,'I am <b>always</b> on time (be verb-এর পরে) · I <b>always</b> get up early (মূল verb-এর আগে)।'),
 ('Talking About Routine','',None,[('Rina','What time do you get up?'),('Sakib','I usually get up at six. What about you?'),('Rina','I get up at half past six. Do you exercise?'),('Sakib','Yes, I jog for twenty minutes every morning.'),('Rina','That’s a good habit! I should start too.')],'প্রশ্ন: <b>What time do you…? How often do you…? Do you…?</b>'),
],[('“সে প্রতিদিন স্কুলে যায়।” —',['She go to school every day.','She goes to school every day.','She going to school every day.','She is go to school every day.'],1),
   ('কোনটি সঠিক?',['I go always to bed early.','I always go to bed early.','Always I go to bed early.','I go to bed always early.'],1),
   ('“How often do you read?” এর উপযুক্ত উত্তর—',['At 8 p.m.','In my room.','Twice a week.','With my friend.'],2),
   ('“never” মানে—',['সবসময়','কখনো না','প্রায়ই','মাঝে মাঝে'],1),
   ('He ___ his homework in the evening.',['do','does','doing','done'],1)],
 [('Describe your daily routine in five sentences.','I get up at 6 a.m. every day. After washing, I have breakfast with my family. I go to school at 7:30 and come back at 2 p.m. In the afternoon I play with my friends. In the evening I study, and I go to bed at 10 p.m.'),
  ('Present Simple কখন ব্যবহার করি?','নিয়মিত অভ্যাস, দৈনন্দিন কাজ ও চিরসত্য বোঝাতে। যেমন I drink milk every day. The sun rises in the east.')])

U(3,'Family & Friends',[
 ('Family Members: পরিবারের সদস্য','',[('parents / father / mother','মা-বাবা / বাবা / মা'),('brother / sister / sibling','ভাই / বোন / ভাইবোন'),('grandfather / grandmother','দাদা-নানা / দাদি-নানি'),('uncle / aunt','চাচা-মামা-খালু-ফুপা / চাচি-মামি-খালা-ফুপু'),('cousin','চাচাতো/মামাতো/খালাতো/ফুপাতো ভাইবোন'),('nephew / niece','ভাতিজা-ভাগনে / ভাতিজি-ভাগনি'),('only child','একমাত্র সন্তান'),('elder / younger','বড় / ছোট')],None,'বড় ভাই = <b>elder brother</b> (older brother-ও চলে)। “cousin brother” প্রচলিত নয়, শুধু <b>cousin</b> বলো।'),
 ('Describing People: মানুষের বর্ণনা','চেহারা (looks) ও স্বভাব (personality) বর্ণনার শব্দ:',[('tall / short / of medium height','লম্বা / খাটো / মাঝারি উচ্চতার'),('He has curly hair.','তার চুল কোঁকড়া।'),('kind / friendly / honest','দয়ালু / মিশুক / সৎ'),('hard-working / helpful','পরিশ্রমী / সাহায্যপ্রবণ'),('She is very caring.','সে খুব যত্নশীল।'),('My father is strict but loving.','বাবা কড়া কিন্তু স্নেহশীল।')],None,'look like = দেখতে কারো মতো (I look like my mother); be like = স্বভাবে কারো মতো।'),
 ('Talking About Your Family','',None,[('Teacher','Tell me about your family, Nadia.'),('Nadia','There are five members in my family: my parents, my two brothers and me.'),('Teacher','What does your father do?'),('Nadia','He is a farmer, and my mother is a teacher.'),('Teacher','Who is your best friend?'),('Nadia','Mitu. She is honest and always helps me with maths.')],'পেশা জানতে: <b>What does your father do?</b> (What is your father? নয়)'),
],[('বাবার ভাইয়ের ছেলে ইংরেজিতে—',['nephew','cousin','uncle','brother-in-law'],1),
   ('বাবার পেশা জানতে সঠিক প্রশ্ন—',['What is your father doing?','What does your father do?','Where is your father?','How is your father?'],1),
   ('“There ___ five members in my family.”',['is','are','am','be'],1),
   ('“honest” অর্থ—',['সৎ','লম্বা','অলস','রাগী'],0),
   ('“She looks like her mother” মানে—',['স্বভাবে মায়ের মতো','দেখতে মায়ের মতো','মাকে খুঁজছে','মাকে পছন্দ করে'],1)],
 [('Write five sentences about your best friend.','My best friend is Tanim. He lives near my house. He is tall and has short black hair. He is very honest and helpful. We go to school together and play football every afternoon.'),
  ('nephew ও niece-এর পার্থক্য কী?','ভাই বা বোনের ছেলে nephew (ভাতিজা/ভাগনে), আর মেয়ে niece (ভাতিজি/ভাগনি)।')])

U(4,'At School & Classroom English',[
 ('Classroom Expressions: ক্লাসে শিক্ষার্থীর বাক্য','',[('May I come in, sir/ma’am?','স্যার/ম্যাডাম, ভেতরে আসতে পারি?'),('May I go out, please?','বাইরে যেতে পারি?'),('Could you repeat that, please?','আবার বলবেন কি?'),('I don’t understand. Could you explain again?','বুঝিনি, আবার বুঝিয়ে দেবেন?'),('How do you spell it?','বানানটা কী?'),('What does “X” mean?','“X” মানে কী?'),('Sorry, I’m late.','দুঃখিত, দেরি হয়ে গেছে।'),('I’ve finished.','আমার শেষ হয়েছে।')],None,'অনুমতি চাইতে <b>May I…?</b> সবচেয়ে ভদ্র; <b>Can I…?</b> বন্ধুদের মধ্যে চলে।'),
 ('Teacher’s Instructions: শিক্ষকের নির্দেশ','',[('Open your books to page 20.','বইয়ের ২০ পৃষ্ঠা খোলো।'),('Work in pairs / groups.','জোড়ায় / দলে কাজ করো।'),('Raise your hand.','হাত তোলো।'),('Be quiet, please.','চুপ করো।'),('Submit your homework.','বাড়ির কাজ জমা দাও।'),('Any questions?','কোনো প্রশ্ন?')],None,None),
 ('School Conversation','',None,[('Arif','Excuse me, ma’am. May I ask a question?'),('Teacher','Of course, Arif.'),('Arif','What does “photosynthesis” mean?'),('Teacher','It’s the process by which plants make food using sunlight.'),('Arif','I see. Thank you, ma’am.'),('Teacher','You’re welcome.')],'ধন্যবাদের উত্তর: <b>You’re welcome / My pleasure / No problem</b>।'),
],[('ক্লাসে ঢোকার অনুমতি চাইতে—',['Can I enter?','May I come in, sir?','I am coming.','Let me in.'],1),
   ('শিক্ষকের কথা আবার শুনতে চাইলে—',['What?','Again!','Could you repeat that, please?','Say it.'],2),
   ('“Thank you” এর উত্তর—',['Welcome you.','You’re welcome.','Thanks too.','Yes, thanks.'],1),
   ('“Work in pairs” মানে—',['একা কাজ করো','জোড়ায় কাজ করো','দলে খেলো','বাড়ি যাও'],1),
   ('বানান জানতে—',['How do you spell it?','How spelling?','What spell?','Spell how?'],0)],
 [('Write five sentences you can use in class.','May I come in, sir? Sorry, I’m late. Could you repeat that, please? What does this word mean? May I go to the washroom, please?'),
  ('May I ও Can I-এর পার্থক্য কী?','দুটোই অনুমতি চায়; May I বেশি ভদ্র ও আনুষ্ঠানিক (শিক্ষক, বড়দের সাথে), Can I অনানুষ্ঠানিক (বন্ধুদের সাথে)।')])

U(5,'Asking Questions & Giving Answers',[
 ('Wh- Questions','তথ্য জানতে Wh-word + auxiliary (do/does/is/are/can…) + subject + verb।',[('What is your name?','তোমার নাম কী?'),('Where do you live?','তুমি কোথায় থাকো?'),('When does the class start?','ক্লাস কখন শুরু হয়?'),('Why are you late?','তুমি দেরি করলে কেন?'),('Who is your class teacher?','তোমার শ্রেণিশিক্ষক কে?'),('Which book do you need?','কোন বইটা লাগবে?'),('How do you go to school?','স্কুলে কীভাবে যাও?'),('How much is this pen? / How many students are there?','কলমটার দাম কত? / কতজন ছাত্র?')],None,'How much = অগণনীয়/দাম; How many = গণনীয় (students, books)।'),
 ('Yes/No Questions & Short Answers','',[('Do you like mangoes? — Yes, I do. / No, I don’t.','তুমি কি আম পছন্দ করো?'),('Is she your sister? — Yes, she is. / No, she isn’t.','সে কি তোমার বোন?'),('Can you swim? — Yes, I can. / No, I can’t.','তুমি কি সাঁতার জানো?'),('Did you finish? — Yes, I did. / No, I didn’t.','তুমি কি শেষ করেছ?')],None,'শুধু “Yes/No” না বলে short answer দিলে ইংরেজি বেশি স্বাভাবিক শোনায়।'),
 ('Polite Questions','সরাসরি প্রশ্নকে ভদ্র করতে: <b>Could you tell me…? / Do you know…?</b> এরপর বাক্যের ক্রম স্বাভাবিক থাকে।',[('Where is the library? → Could you tell me where the library is?','লাইব্রেরি কোথায় বলবেন কি?'),('What time is it? → Do you know what time it is?','কয়টা বাজে জানেন?')],[('Tourist','Excuse me, could you tell me where the museum is?'),('Rana','Sure. It’s next to the post office.'),('Tourist','Is it open today?'),('Rana','Yes, it is. It opens at ten.')],None),
],[('“কতজন শিক্ষার্থী আছে?” —',['How much students are there?','How many students are there?','How students are there?','What students are there?'],1),
   ('“Do you like tea?” এর short answer—',['Yes, I like.','Yes, I do.','Yes, I am.','Yes, do.'],1),
   ('সঠিক প্রশ্ন কোনটি?',['Where you live?','Where do you live?','Where does you live?','Where living you?'],1),
   ('ভদ্র রূপ: “Could you tell me where ___?”',['is the bank','the bank is','does the bank','bank is it'],1),
   ('“Why” দিয়ে জানতে চাই—',['সময়','কারণ','স্থান','ব্যক্তি'],1)],
 [('Make three Wh- questions about a friend.','What is your favourite subject? Where do you live? Why do you like football?'),
  ('How much ও How many কোথায় বসে?','How many গণনাযোগ্য বস্তুর সংখ্যা জানতে (How many books?), How much অগণনীয় পরিমাণ বা দাম জানতে (How much water? How much is it?)।')])

U(6,'Directions & Places',[
 ('Places in Town','',[('hospital / pharmacy','হাসপাতাল / ওষুধের দোকান'),('bus stand / railway station','বাসস্ট্যান্ড / রেলস্টেশন'),('bank / post office','ব্যাংক / পোস্ট অফিস'),('market / shopping mall','বাজার / শপিং মল'),('mosque / temple / church','মসজিদ / মন্দির / গির্জা'),('police station','থানা')],None,None),
 ('Asking & Giving Directions','',[('Excuse me, how can I get to the station?','মাফ করবেন, স্টেশনে কীভাবে যাব?'),('Is there a bank near here?','কাছে কোনো ব্যাংক আছে?'),('Go straight ahead.','সোজা যান।'),('Turn left / right at the corner.','মোড়ে বাঁয়ে / ডানে ঘুরুন।'),('It’s on your left.','এটা আপনার বাঁ দিকে।'),('It’s opposite / next to / behind the school.','স্কুলের বিপরীতে / পাশে / পেছনে।'),('It’s about five minutes’ walk.','হেঁটে প্রায় পাঁচ মিনিট।'),('Take the second turning on the right.','ডানের দ্বিতীয় রাস্তা ধরুন।')],None,'স্থান বোঝাতে preposition: <b>next to, opposite, between, behind, in front of, near</b>।'),
 ('Direction Dialogue','',None,[('Stranger','Excuse me, is there a pharmacy near here?'),('Mitu','Yes. Go straight and turn right at the traffic signal.'),('Stranger','Then?'),('Mitu','Walk for two minutes. The pharmacy is next to City Bank, opposite the school.'),('Stranger','Thank you so much!'),('Mitu','You’re welcome.')],'না জানলে: <b>Sorry, I’m not from around here.</b>'),
],[('“সোজা যান” —',['Go back.','Go straight ahead.','Turn round.','Go up.'],1),
   ('“স্কুলের বিপরীতে” —',['next to the school','behind the school','opposite the school','in the school'],2),
   ('পথ জানতে চাওয়ার শুরু—',['Hey you!','Excuse me, …','Listen!','Tell me!'],1),
   ('“pharmacy” মানে—',['হাসপাতাল','ওষুধের দোকান','বাজার','ব্যাংক'],1),
   ('“Turn left” মানে—',['ডানে ঘোরো','বাঁয়ে ঘোরো','থামো','ফিরে যাও'],1)],
 [('Give directions from your school to the nearest bus stand.','Go out of the school gate and turn left. Walk straight for about five minutes. At the second crossing, turn right. The bus stand is on your left, next to a big mosque.'),
  ('পথ না জানলে ভদ্রভাবে কী বলবে?','Sorry, I’m not sure. / Sorry, I’m not from around here. You can ask the shopkeeper over there.')])

U(7,'Shopping & Money',[
 ('At the Shop','',[('How much is this shirt?','শার্টটার দাম কত?'),('Do you have it in a bigger size?','বড় সাইজ আছে?'),('Can I try it on?','পরে দেখতে পারি?'),('It’s too expensive. Can you give a discount?','অনেক দাম। ছাড় দেবেন?'),('I’ll take it.','এটা নেব।'),('Can I pay by bKash/card?','বিকাশ/কার্ডে দিতে পারি?'),('Could I have a receipt, please?','রসিদ দেবেন?')],None,'দাম: <b>It costs 500 taka.</b> / <b>It’s 500 taka.</b>'),
 ('Shopkeeper’s Expressions','',[('Can I help you?','কী লাগবে?'),('What size do you need?','কোন সাইজ লাগবে?'),('Here is your change.','এই নিন আপনার ভাংতি।'),('Sorry, it’s out of stock.','দুঃখিত, স্টকে নেই।')],None,None),
 ('Shopping Dialogue','',None,[('Shopkeeper','Good afternoon. Can I help you?'),('Rafi','Yes, I’m looking for a school bag.'),('Shopkeeper','How about this one? It’s 1,200 taka.'),('Rafi','It’s a bit expensive. Do you have a cheaper one?'),('Shopkeeper','This one is 900 taka.'),('Rafi','Okay, I’ll take it. Can I pay by bKash?'),('Shopkeeper','Sure.')],'cheap (সস্তা) ↔ expensive (দামি); cheaper/more expensive = তুলনা।'),
],[('দাম জানতে—',['How many is this?','How much is this?','What price this?','How cost?'],1),
   ('“পরে দেখতে পারি?” —',['Can I wear it?','Can I try it on?','Can I put?','Can I see on?'],1),
   ('“out of stock” মানে—',['দোকান বন্ধ','স্টকে নেই','অনেক আছে','ছাড়ে আছে'],1),
   ('“ভাংতি” ইংরেজিতে—',['change','charge','chance','cash back'],0),
   ('“I’ll take it” মানে—',['আমি নিয়ে যাব না','আমি এটা কিনব','দাম কত','পরে আসব'],1)],
 [('Write a short dialogue of buying a book.','Me: Excuse me, do you have “English For Today” for class nine? Shopkeeper: Yes, here it is. Me: How much is it? Shopkeeper: It’s 150 taka. Me: Okay, I’ll take it. Here is 200 taka. Shopkeeper: Here is your change, 50 taka.'),
  ('expensive ও cheap-এর তুলনামূলক রূপ লেখো।','expensive → more expensive → most expensive; cheap → cheaper → cheapest।')])

U(8,'Food & Restaurant',[
 ('Food Words & Likes','',[('I’m hungry / thirsty.','আমার ক্ষুধা / তেষ্টা পেয়েছে।'),('My favourite food is biryani.','আমার প্রিয় খাবার বিরিয়ানি।'),('It’s delicious / tasty / spicy.','এটা খুব মজার / সুস্বাদু / ঝাল।'),('I don’t like sweet food much.','মিষ্টি খাবার তেমন পছন্দ করি না।'),('breakfast / lunch / dinner / snacks','নাস্তা / দুপুরের খাবার / রাতের খাবার / হালকা খাবার')],None,None),
 ('At the Restaurant','',[('A table for three, please.','তিনজনের টেবিল দিন।'),('Could I see the menu, please?','মেনুটা দেখতে পারি?'),('I’d like a plate of fried rice.','আমি এক প্লেট ফ্রাইড রাইস চাই।'),('Could we have some water, please?','একটু পানি দেবেন?'),('Could we have the bill, please?','বিলটা দেবেন?'),('Waiter: Are you ready to order?','ওয়েটার: অর্ডার দেবেন?')],None,'অর্ডারে <b>I’d like…</b> (= I would like) ভদ্র; “Give me…” রূঢ় শোনায়।'),
 ('Restaurant Dialogue','',None,[('Waiter','Good evening! Are you ready to order?'),('Nila','Yes. I’d like chicken biryani and a lemon juice.'),('Waiter','Anything else?'),('Nila','No, thank you. That’s all.'),('Waiter','Here you are. Enjoy your meal!'),('Nila','Thanks. Could we have the bill, please?')],None),
],[('অর্ডার দেওয়ার ভদ্র উপায়—',['Give me rice.','I’d like some rice.','Rice!','I want rice now.'],1),
   ('বিল চাইতে—',['Bring money.','Could we have the bill, please?','How much give?','Bill do.'],1),
   ('“delicious” অর্থ—',['ঝাল','খুব সুস্বাদু','তেতো','বাসি'],1),
   ('“That’s all” মানে—',['সব দিন','আর কিছু লাগবে না','সব খারাপ','সব শেষ হয়েছে'],1),
   ('“I’m thirsty” মানে—',['আমি ক্লান্ত','আমার তেষ্টা পেয়েছে','আমি ক্ষুধার্ত','আমি অসুস্থ'],1)],
 [('Describe your favourite food.','My favourite food is hilsa curry with rice. My mother cooks it very well. It is delicious and a little spicy. Hilsa is our national fish. I eat it on special days.'),
  ('I want ও I’d like-এর পার্থক্য কী?','দুটোই চাওয়া বোঝায়, তবে I’d like বেশি ভদ্র, তাই দোকান-রেস্তোরাঁয় অর্ডার দিতে এটি ব্যবহার করা ভালো।')])

U(9,'Telephone Conversation',[
 ('Starting & Ending a Call','',[('Hello, this is Sumon speaking.','হ্যালো, আমি সুমন বলছি।'),('May I speak to Rahim, please?','রহিমের সাথে কথা বলতে পারি?'),('Who’s calling, please?','কে বলছেন?'),('Hold on, please. / Just a moment.','একটু ধরুন।'),('He’s not available right now.','তিনি এখন নেই।'),('Can I take a message?','কোনো বার্তা রাখবেন?'),('I’ll call you back later.','পরে ফোন দেব।'),('Thanks for calling. Bye!','ফোন করার জন্য ধন্যবাদ। বিদায়!')],None,'ফোনে নিজের পরিচয়: <b>This is…</b> (I am… নয়)।'),
 ('Problems on the Phone','',[('Sorry, I can’t hear you clearly.','দুঃখিত, পরিষ্কার শুনতে পাচ্ছি না।'),('Could you speak a little louder?','একটু জোরে বলবেন?'),('The line is breaking up.','লাইন কেটে কেটে যাচ্ছে।'),('Sorry, wrong number.','দুঃখিত, ভুল নম্বর।')],None,None),
 ('Phone Dialogue','',None,[('Mrs. Karim','Hello?'),('Tania','Hello, aunty. This is Tania. May I speak to Riya, please?'),('Mrs. Karim','Sorry, she’s gone to the market. Can I take a message?'),('Tania','Yes, please tell her that tomorrow’s class starts at 9.'),('Mrs. Karim','Okay, I’ll tell her.'),('Tania','Thank you, aunty. Bye.')],None),
],[('ফোনে পরিচয় দিতে—',['I am Sumon.','This is Sumon speaking.','Me Sumon.','Sumon is here.'],1),
   ('“একটু ধরুন” —',['Hold on, please.','Catch it.','Stop now.','Wait me.'],0),
   ('“Can I take a message?” মানে—',['বার্তা পাঠাব?','কোনো বার্তা রাখবেন?','মেসেজ পড়ব?','ফোন রাখব?'],1),
   ('শুনতে না পেলে—',['Speak!','Sorry, I can’t hear you clearly.','What you say?','Shout please.'],1),
   ('“I’ll call you back” মানে—',['ফোন কেটে দেব','পরে ফোন দেব','আবার বলুন','নম্বর দিন'],1)],
 [('Write a phone call to invite a friend to your birthday.','Hello, Asif? This is Nabil. I’m calling to invite you to my birthday party this Friday at 5 p.m. at my house. Can you come? — Great, see you then. Bye!'),
  ('ফোনে “This is…” কেন বলি?','ফোনে অপর পক্ষ আমাকে দেখতে পায় না, তাই কণ্ঠ শনাক্ত করার জন্য প্রচলিত রীতিতে “This is (name)” বা “(Name) speaking” বলা হয়।')])

U(10,'Expressing Feelings & Opinions',[
 ('Feelings','',[('I’m happy / excited / proud.','আমি খুশি / উত্তেজিত / গর্বিত।'),('I’m sad / upset / worried.','আমি দুঃখিত / মন খারাপ / চিন্তিত।'),('I’m angry / bored / tired.','আমি রাগান্বিত / বিরক্ত (একঘেয়ে) / ক্লান্ত।'),('I’m nervous about the exam.','পরীক্ষা নিয়ে ঘাবড়ে আছি।'),('What’s wrong? / Are you okay?','কী হয়েছে? / ঠিক আছ?'),('Don’t worry. Everything will be fine.','চিন্তা কোরো না, সব ঠিক হয়ে যাবে।')],None,'bored = আমি বিরক্ত; boring = জিনিসটা বিরক্তিকর (The movie is boring)।'),
 ('Opinions: মতামত দেওয়া','',[('I think / I believe…','আমার মনে হয়…'),('In my opinion…','আমার মতে…'),('I agree with you.','আমি তোমার সাথে একমত।'),('I don’t think so.','আমার তা মনে হয় না।'),('That’s a good point, but…','ভালো যুক্তি, তবে…'),('I’m not sure about that.','এ ব্যাপারে নিশ্চিত নই।')],None,'ভিন্নমত ভদ্রভাবে: <b>I see your point, but…</b> (“You are wrong” নয়)।'),
 ('Opinion Dialogue','',None,[('Rifat','I think mobile phones are harmful for students.'),('Sadia','I partly agree. But they can also help us learn.'),('Rifat','That’s a good point. But many students waste time on games.'),('Sadia','True. In my opinion, we should use them wisely.')],None),
],[('“আমি তোমার সাথে একমত” —',['I agree you.','I agree with you.','I am agree with you.','I agreed to you.'],1),
   ('“The class was ___.” (একঘেয়ে)',['bored','boring','bore','boredom'],1),
   ('ভদ্রভাবে দ্বিমত—',['You are wrong.','No!','I see your point, but…','Stop it.'],2),
   ('“nervous” অর্থ—',['উদ্বিগ্ন/ঘাবড়ানো','খুশি','রাগী','অলস'],0),
   ('মতামত শুরু করতে—',['In my opinion,','In my house,','At my time,','For my use,'],0)],
 [('Give your opinion: “Should students have homework every day?”','In my opinion, students should have some homework, but not too much. Homework helps us revise lessons. However, too much homework leaves no time for play and rest. So I think a small amount every day is best.'),
  ('bored ও boring-এর পার্থক্য উদাহরণসহ লেখো।','bored মানুষের অনুভূতি (I am bored), boring কোনো জিনিসের বৈশিষ্ট্য যা বিরক্তি জাগায় (This film is boring)।')])

U(11,'Making Requests, Offers & Apologies',[
 ('Requests: অনুরোধ','',[('Could you help me, please?','আমাকে একটু সাহায্য করবেন?'),('Would you mind opening the window?','জানালাটা খুলে দিলে কিছু মনে করবেন?'),('Can I borrow your pen?','তোমার কলমটা ধার নিতে পারি?'),('Sure. / Of course. / No problem.','অবশ্যই।'),('Sorry, I can’t right now.','দুঃখিত, এখন পারছি না।')],None,'Would you mind + verb-ing; উত্তরে “No, not at all” মানে রাজি!'),
 ('Offers & Apologies','',[('Shall I carry your bag?','তোমার ব্যাগটা নিয়ে দেব?'),('Would you like some tea?','চা খাবেন?'),('Let me help you.','আমি সাহায্য করি।'),('I’m sorry. / I apologise.','দুঃখিত। / ক্ষমা চাইছি।'),('I’m sorry for being late.','দেরি করার জন্য দুঃখিত।'),('It’s okay. / Never mind. / Don’t worry about it.','ঠিক আছে। / কিছু মনে কোরো না।')],None,'Sorry for + verb-ing / noun: sorry for <b>breaking</b> your pen।'),
 ('Dialogue','',None,[('Riya','Excuse me, would you mind lending me your notes?'),('Mim','Not at all. Here you are.'),('Riya','Thanks a lot! Oh, sorry, I spilled some water on it.'),('Mim','Never mind. It’s just a little.'),('Riya','Shall I buy you a new notebook?'),('Mim','No, it’s fine, really.')],None),
],[('ভদ্র অনুরোধ—',['Help me!','Could you help me, please?','You help me.','Must help me.'],1),
   ('“Would you mind closing the door?” — রাজি হলে উত্তর—',['Yes, I mind.','No, not at all.','Yes, close.','I mind it.'],1),
   ('প্রস্তাব দিতে—',['Shall I carry your bag?','Carry bag?','You carry.','Bag me.'],0),
   ('“দেরির জন্য দুঃখিত” —',['Sorry for late.','I’m sorry for being late.','Sorry to late.','I sorry late.'],1),
   ('ক্ষমার উত্তর—',['Never mind.','Never again.','Don’t mind me.','Mind it.'],0)],
 [('Write two requests and two offers.','Requests: Could you lend me your dictionary, please? Would you mind speaking slowly? Offers: Shall I open the window for you? Would you like a cup of tea?'),
  ('Would you mind…?-এর উত্তরে No বললে কী বোঝায়?','“No, not at all” মানে আমার কোনো আপত্তি নেই, অর্থাৎ অনুরোধে রাজি।')])

U(12,'Talking About Past & Future Plans',[
 ('Past Events: অতীতের ঘটনা','অতীতের কাজ বলতে <b>Past Simple</b>: verb-এর ২য় রূপ (went, saw, ate, played)।',[('I went to Cox’s Bazar last year.','গত বছর কক্সবাজার গিয়েছিলাম।'),('We visited my grandparents yesterday.','গতকাল দাদা-দাদির বাড়ি গিয়েছিলাম।'),('I saw a nice movie last night.','গত রাতে একটা ভালো সিনেমা দেখেছি।'),('Did you enjoy it? — Yes, I did.','তুমি কি উপভোগ করেছ?'),('I didn’t go to school on Monday.','সোমবার স্কুলে যাইনি।')],None,'প্রশ্ন ও না-বোধকে did + verb-এর মূল রূপ: Did you <b>go</b>? (Did you went নয়)।'),
 ('Future Plans','',[('I’m going to visit Sylhet next week.','আগামী সপ্তাহে সিলেট যাব (পরিকল্পিত)।'),('I will help you tomorrow.','কাল তোমাকে সাহায্য করব।'),('I’m meeting my friends this evening.','আজ সন্ধ্যায় বন্ধুদের সাথে দেখা করছি।'),('In future, I want to be a doctor.','ভবিষ্যতে ডাক্তার হতে চাই।'),('What are you going to do after SSC?','এসএসসির পর কী করবে?')],None,'আগে থেকে ঠিক করা পরিকল্পনা: <b>be going to</b>; হঠাৎ সিদ্ধান্ত/প্রতিশ্রুতি: <b>will</b>।'),
 ('Dialogue','',None,[('Asif','How was your Eid vacation?'),('Nupur','Great! I went to my village and played with my cousins.'),('Asif','Sounds fun. What are you going to do this winter?'),('Nupur','I’m going to learn computer programming. What about you?'),('Asif','I’ll probably join a spoken English club.')],None),
],[('“গতকাল আমি বাজারে গিয়েছিলাম।” —',['I go to market yesterday.','I went to the market yesterday.','I gone to market yesterday.','I was go to market yesterday.'],1),
   ('সঠিক প্রশ্ন—',['Did you went?','Did you go?','Do you went?','Went you?'],1),
   ('পরিকল্পিত ভবিষ্যৎ—',['I’m going to visit Sylhet.','I visit Sylhet yesterday.','I visited Sylhet tomorrow.','I going visit.'],0),
   ('“see” এর past form—',['seed','saw','seen','sawed'],1),
   ('হঠাৎ সিদ্ধান্তে ব্যবহার হয়—',['will','did','was','going'],0)],
 [('Write about your last holiday in five sentences.','Last winter I went to Sundarbans with my family. We travelled by launch from Khulna. We saw deer, monkeys and many birds. We couldn’t see a tiger, but we saw its footprints. It was the best trip of my life.'),
  ('will ও be going to-এর পার্থক্য কী?','আগে থেকে ঠিক করা পরিকল্পনা বা লক্ষণ দেখে ভবিষ্যদ্বাণীতে be going to (I’m going to study law); তাৎক্ষণিক সিদ্ধান্ত, প্রতিশ্রুতি বা সাধারণ ভবিষ্যতে will (I will call you)।')])

U(13,'Presentation & Public Speaking',[
 ('Structure of a Presentation','ভালো উপস্থাপনার তিন ভাগ: <b>Introduction → Body → Conclusion</b>।',[('Good morning everyone. Today I’m going to talk about…','সবাইকে শুভ সকাল। আজ আমি… নিয়ে বলব।'),('First,… / Secondly,… / Finally,…','প্রথমত… / দ্বিতীয়ত… / শেষে…'),('For example,…','উদাহরণস্বরূপ…'),('Let me show you this picture/chart.','এই ছবি/চার্টটা দেখাই।'),('To sum up,… / In conclusion,…','সংক্ষেপে… / উপসংহারে…'),('Thank you for listening. Any questions?','শোনার জন্য ধন্যবাদ। কোনো প্রশ্ন?')],None,None),
 ('Confidence Tips','',None,None,ul(['চোখে চোখ রাখো (eye contact), সবার দিকে তাকাও।','ধীরে ও স্পষ্ট বলো; মুখস্থ নয়, মূল পয়েন্ট মনে রাখো।','আয়নার সামনে বা পরিবারের সামনে ৩ বার অনুশীলন করো।','ভুল হলে থেমো না; “Sorry, I mean…” বলে এগিয়ে যাও।','হাসিমুখে শুরু করো, সময় মেনে শেষ করো।'])),
 ('Sample Speech (1 minute)','',None,[('Speaker','Good morning, respected teachers and dear friends. Today I’m going to talk about the importance of trees. First, trees give us oxygen. Secondly, they keep our environment cool and stop soil erosion. For example, the Sundarbans protects us from cyclones. To sum up, we should plant more trees. Thank you for listening.')],None),
],[('উপস্থাপনা শুরু করতে—',['Bye everyone.','Today I’m going to talk about…','In conclusion,','Any questions?'],1),
   ('উপসংহারে বলা হয়—',['First of all','To sum up','For example','Let me start'],1),
   ('“eye contact” মানে—',['চোখ বন্ধ রাখা','শ্রোতার চোখে তাকানো','চশমা পরা','নিচে তাকানো'],1),
   ('উপস্থাপনার সঠিক ক্রম—',['Body → Intro → Conclusion','Intro → Body → Conclusion','Conclusion → Body → Intro','Intro → Conclusion → Body'],1),
   ('উদাহরণ দিতে—',['For example,','Finally,','Thank you,','Good morning,'],0)],
 [('Write a short speech on “Value of Time”.','Good morning, everyone. Today I’m going to talk about the value of time. First, time never comes back once it is lost. Secondly, successful people use every minute wisely. For example, a student who studies regularly does well in exams. To sum up, we must not waste time. Thank you.'),
  ('উপস্থাপনার আগে ভয় কাটানোর দুটি উপায় লেখো।','(১) আগে কয়েকবার আয়নার সামনে বা বন্ধুদের সামনে অনুশীলন করা; (২) মূল পয়েন্টগুলো ছোট কার্ডে লিখে রাখা এবং ধীরে, শ্বাস নিয়ে কথা বলা।')])

U(14,'Interview & Viva Practice',[
 ('Common Questions & Model Answers','',[('Tell me about yourself.','I’m Sajid Hasan from Pabna. I’ve just passed SSC from the business studies group with GPA 5. I enjoy reading and debating.'),('Why do you want to study here?','Because this college has excellent teachers and a good result record.'),('What are your strengths?','I’m hard-working, punctual and a quick learner.'),('What is your weakness?','Sometimes I’m too shy, but I’m improving by joining the debate club.'),('What is your aim in life?','I want to be a chartered accountant.'),('Do you have any questions?','Yes, does the college have a library and clubs?')],None,'উত্তর ছোট, সৎ ও আত্মবিশ্বাসী রাখো; দুর্বলতা বললে তা দূর করার চেষ্টাও বলো।'),
 ('Manners in an Interview','',[('May I come in?','ভেতরে আসতে পারি?'),('Thank you, sir. (বসতে বললে)','ধন্যবাদ, স্যার।'),('Sorry, could you repeat the question?','প্রশ্নটা আবার বলবেন?'),('I’m not sure, but I think…','নিশ্চিত নই, তবে আমার মনে হয়…'),('Thank you for your time.','সময় দেওয়ার জন্য ধন্যবাদ।')],None,'সময়মতো পৌঁছাও, পরিচ্ছন্ন পোশাক পরো, সোজা হয়ে বসো, অনুমতি ছাড়া বসবে না।'),
 ('Mock Viva','',None,[('Examiner','What is your name?'),('Student','My name is Farhana Akter.'),('Examiner','What is accounting?'),('Student','Accounting is the process of recording, classifying and summarising financial transactions.'),('Examiner','Good. What do you want to be in future?'),('Student','I want to be a banker, sir.'),('Examiner','Thank you. You may go.'),('Student','Thank you, sir.')],None),
],[('“Tell me about yourself” প্রশ্নে কী বলবে?',['পরিবারের সবার নাম','নাম, পড়াশোনা, আগ্রহ ও লক্ষ্য সংক্ষেপে','শুধু শখ','কিছু না'],1),
   ('প্রশ্ন বুঝতে না পারলে—',['চুপ থাকো','Sorry, could you repeat the question?','অন্য কিছু বলো','What?'],1),
   ('শেষে বলা উচিত—',['Bye.','Thank you for your time.','Finished.','Okay.'],1),
   ('“punctual” মানে—',['সময়নিষ্ঠ','অলস','লাজুক','রাগী'],0),
   ('দুর্বলতার উত্তরে ভালো কৌশল—',['বলো কোনো দুর্বলতা নেই','দুর্বলতা ও উন্নতির চেষ্টা দুটোই বলো','অন্যকে দোষ দাও','উত্তর দিয়ো না'],1)],
 [('Answer: “Why should we admit you?”','I have a good academic record and I’m very hard-working. I take part in debates and volunteer activities. I will follow the rules of the college and try my best to bring good results.'),
  ('ভাইভাতে উত্তর না জানলে কী করবে?','মিথ্যা বা আন্দাজে লম্বা উত্তর না দিয়ে বিনয়ের সাথে বলবে: “Sorry, sir, I don’t know the exact answer, but I will learn it.” অথবা যতটুকু জানো, ততটুকু বলবে।')])

U(15,'Common Mistakes & Pronunciation',[
 ('Common Mistakes: প্রচলিত ভুল','',[('✗ I am agree. → ✓ I agree.','agree নিজেই verb'),('✗ He don’t know. → ✓ He doesn’t know.','he/she-এর সাথে doesn’t'),('✗ I have a doubt. → ✓ I have a question.','প্রশ্ন বোঝাতে question'),('✗ Discuss about it. → ✓ Discuss it.','discuss-এর পরে about নয়'),('✗ He is my cousin brother. → ✓ He is my cousin.','cousin-ই যথেষ্ট'),('✗ I am coming from Dhaka (জন্মস্থান). → ✓ I come from Dhaka.','স্থায়ী তথ্যে Present Simple'),('✗ Return back. → ✓ Return.','return মানেই ফেরা'),('✗ Myself Rafi. → ✓ I’m Rafi. / My name is Rafi.','পরিচয়ে myself নয়')],None,None),
 ('Pronunciation Tips: উচ্চারণ','',[('v vs b: very, voice, village','v-তে ওপরের দাঁত নিচের ঠোঁট ছোঁয়; “ভেরি”, “বেরি” নয়'),('th: think, three (θ) / this, mother (ð)','জিভের ডগা দুই দাঁতের মাঝে'),('z vs j: zoo, zero','z-এ গুঞ্জনধ্বনি; “জু” নয়'),('Silent letters: know, write, hour, island','k, w, h, s উচ্চারিত হয় না'),('school = স্কুল (ইস্কুল নয়), station = স্টেশন','শুরুতে বাড়তি “ই” যোগ করবে না'),('Word stress: PHOto, phoTOgraphy, beGIN','সঠিক অংশে জোর দাও')],None,'প্রতিদিন ১০ মিনিট ইংরেজি খবর বা ভিডিও শুনে নকল করো (shadowing)। উচ্চারণ নিশ্চিত হতে ভালো অভিধানের অডিও শোনো।'),
 ('Daily Practice Plan','',None,None,ul(['<b>সকাল:</b> ৫টি নতুন শব্দ ও বাক্য শেখো।','<b>দিনে:</b> বন্ধুর সাথে ৫ মিনিট শুধু ইংরেজিতে কথা।','<b>সন্ধ্যা:</b> ১০ মিনিট ইংরেজি শুনে নকল (shadowing)।','<b>রাতে:</b> দিনের ঘটনা ইংরেজিতে ৩–৪ বাক্যে বলো ও রেকর্ড করো।','<b>সপ্তাহে একবার:</b> ১ মিনিটের একটি ছোট বক্তৃতা অনুশীলন।'])),
],[('সঠিক বাক্য—',['I am agree with you.','I agree with you.','I agreeing you.','I am agreed you.'],1),
   ('সঠিক বাক্য—',['He don’t like tea.','He doesn’t like tea.','He not like tea.','He doesn’t likes tea.'],1),
   ('সঠিক বাক্য—',['Let’s discuss about it.','Let’s discuss it.','Let’s discussing it.','Let’s discuss on it.'],1),
   ('“know” শব্দে কোন বর্ণ উচ্চারিত হয় না?',['n','k','o','w'],1),
   ('নিজের পরিচয়ে সঠিক—',['Myself Rafi.','I’m Rafi.','Me Rafi.','Self Rafi.'],1)],
 [('Correct the sentences: (a) I am agree. (b) She don’t know. (c) Return back soon.','(a) I agree. (b) She doesn’t know. (c) Return soon.'),
  ('ইংরেজিতে কথা বলার দক্ষতা বাড়াতে তিনটি উপায় লেখো।','(১) প্রতিদিন অল্প হলেও ইংরেজিতে কথা বলা; (২) ইংরেজি শুনে নকল করা (shadowing); (৩) ভুলের ভয় না করে নিজের কথা রেকর্ড করে শুনে সংশোধন করা।')])
