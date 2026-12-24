from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('1/1: Kinds of Nouns',[6,7,8,9],'<p><b>Noun</b> হলো নামবাচক শব্দ: কোনো ব্যক্তি, স্থান, বস্তু, গুণ বা ধারণার নাম। ইংরেজিতে Noun <b>৫ প্রকার</b>:</p>'
 +T([['Proper noun','নির্দিষ্ট কোনো ব্যক্তি, স্থান বা বস্তুর নাম; বড় হাতের অক্ষরে শুরু','Rajshahi, Padma, Alamgir, English'],['Common noun','একই জাতের সবাইকে বোঝায়, নির্দিষ্ট কাউকে নয়','girl, student, college, city'],['Collective noun','একদল মানুষ বা বস্তুকে এক ইউনিট হিসেবে বোঝায়','family, army, team, government, committee'],['Material noun','যে পদার্থ ওজন করা যায় কিন্তু গোনা যায় না (uncountable)','gold, silver, sugar, milk, oil, oxygen'],['Abstract noun','গুণ, অবস্থা বা ধারণার নাম; ধরা-ছোঁয়া যায় না','bravery, honesty, freedom, justice']],['Kind','চেনার উপায়','Examples'])
 +box('tip','মনে রাখো',ul(['কিছু proper noun দেখতে plural হলেও singular: <i>The Maldives <b>is</b> an island country. The United Nations <b>has</b> a big responsibility.</i>','Proper noun কখনো common noun হিসেবে বসে: <i>He is called the <b>Shakespeare</b> of Bangladesh</i> (= শ্রেষ্ঠ নাট্যকার)। <i>There are two <b>Ragibs</b> in this class.</i>','Collective noun পুরো দলকে এক ধরলে singular verb, সদস্যদের আলাদা ধরলে plural verb: <i>The government <b>has/have</b> decided… The committee <b>was/were</b> in favour.</i>'])),
 [('proper','নির্দিষ্ট','Dhaka, Nazrul'),('collective','সমষ্টিবাচক','a flock of birds'),('material','পদার্থবাচক','gold, water'),('abstract','গুণবাচক/ভাববাচক','kindness, childhood')]),
L('1/2: Number',[10,11,12,13],'<p><b>Number</b> বলে দেয় noun (এবং pronoun, verb, determiner) একবচন (<b>Singular</b>) না বহুবচন (<b>Plural</b>)। Singular subject-এর সাথে singular verb, plural subject-এর সাথে plural verb।</p>'
 +T([['+ s (সাধারণ নিয়ম)','boy→boys, girl→girls, page→pages, monkey→monkeys'],['s, ss, sh, ch, x শেষে + es','bus→buses, kiss→kisses, dish→dishes, watch→watches, box→boxes'],['consonant + y → ies','baby→babies, lady→ladies, story→stories, duty→duties, fly→flies'],['f/fe → ves','calf→calves, wife→wives, knife→knives, thief→thieves, leaf→leaves, wolf→wolves, shelf→shelves, life→lives'],['ভেতরের স্বরবর্ণ বদলে','foot→feet, tooth→teeth, man→men, goose→geese, mouse→mice, woman→women, louse→lice'],['Compound word: মূল শব্দে s','boy-friend→boy-friends, step-son→step-sons, passer-by→passers-by, looker-on→lookers-on, runner-up→runners-up, father-in-law→fathers-in-law, man-of-war→men-of-war, take-off→take-offs'],['-is → -es','thesis→theses, crisis→crises, basis→bases, diagnosis→diagnoses, synopsis→synopses']],['নিয়ম','উদাহরণ'])
 +box('def','Activity 1 উত্তর (pet passage)','We have a pet that <b>lives</b> in our house. We <b>are</b> all very fond of it. My mother <b>takes</b> care of it. It <b>likes</b> to eat fish and milk. It <b>helps</b> us by killing <b>rats</b>. (সম্ভাব্য উত্তর; অর্থ ঠিক থাকলে অন্য শব্দও চলে)')
 +box('def','Activity 2 উত্তর (singular → plural)','As you are <b>our friends</b>, you can borrow <b>these books</b> from <b>us</b>. But you should return <b>them</b> within a week. You should not tell <b>lies</b> to <b>us</b>. <b>We</b> hate <b>liars</b>. <b>We</b> also hate <b>persons/people</b> who <b>break promises</b>.'),
 [('singular','একবচন','book'),('plural','বহুবচন','books'),('subject-verb agreement','কর্তা-ক্রিয়ার মিল','He goes / They go')]),
L('1/3: Gender',[14,15],'<p><b>Gender</b> বোঝায় noun বা pronoun পুরুষ না স্ত্রী। ইংরেজিতে Gender <b>৪ প্রকার</b>:</p>'
 +T([['Masculine','পুরুষ ব্যক্তি বা প্রাণী','man, uncle, brother, lion, god, gander'],['Feminine','স্ত্রী ব্যক্তি বা প্রাণী','woman, aunt, sister, lioness, goddess, goose'],['Common','পুরুষ ও স্ত্রী উভয়','student, doctor, sibling, professor, minister, bird, policeperson, guest, principal'],['Neuter','যা পুরুষও না, স্ত্রীও না (জড় বস্তু)','camera, flower, pen, table, book, dress, bed, pillow, office']],['Gender','অর্থ','Examples'])
 +'<p><b>Activity 1 উত্তর:</b> masculine = <b>male</b>; feminine = <b>female</b>; common = <b>male and female</b>; neuter = neither <b>male nor female</b>।</p>'
 +T([['actor','actress'],['count','countess'],['duke','duchess'],['priest','priestess'],['salesman','saleswoman'],['bull/ox','cow'],['cock','hen'],['dog','bitch'],['drake','duck'],['horse','mare'],['lord','lady'],['stag','hind'],['fox','vixen'],['nephew','niece'],['host','hostess'],['prince','princess']],['Masculine','Feminine (Activity 3 মিল)'])
 +box('def','Activity 4 উত্তর (pronoun ঠিক করা)','My father is a poet. <b>He</b> has written a lot of poems. <b>His</b> poems are very good to read. My mother, however, does not read these poems. <b>She</b> is always busy doing <b>her</b> own work. <b>Her</b> indifference to <b>his</b> poetry is painful.'),
 [('masculine','পুংলিঙ্গ','king'),('feminine','স্ত্রীলিঙ্গ','queen'),('common gender','উভলিঙ্গ','teacher'),('neuter','ক্লীবলিঙ্গ','chair')]),
L('1/4: Possessives and Appositives',[16,17,18],'<p><b>Possessive case</b> মালিকানা বা সম্পর্ক বোঝায়। গঠনের নিয়ম:</p>'
 +T([["Singular noun + 's","Della's hair, Nazma's bag, Salma's school"],["s-শব্দের হিসহিস শব্দ এড়াতে শুধু '","for conscience' sake, for goodness' sake"],["s-এ শেষ হওয়া plural + '","girls' school, Horses' tails"],["অন্য plural + 's","children's books, women's club"],["সময়, দূরত্ব, পরিমাপ, বাগধারা","three days' leave, a day's journey, a stone's throw, a pound's weight, money's worth, at his wit's end, to my heart's content"]],['নিয়ম','উদাহরণ'])
 +box('def','Activity 1 উত্তর',"(i) <b>Nazrul's</b> father is seriously ill. He is now at <b>death's</b> door. His recovery … depends on <b>Fortune's</b> favour.<br>(ii) He is on three <b>days'</b> casual leave … he can apply for one <b>month's</b> medical leave.<br>(iii) I visited <b>Mr. Islam's</b> and <b>Mr. Kabir's</b> families (আলাদা মালিকানা, তাই দুজনের সাথেই 's)। But I could not visit <b>Mr. Rahim and Mrs. Rahim's</b> family (যৌথ মালিকানা, তাই শুধু শেষেরটিতে 's)।")
 +'<p><b>Apposition</b> মানে “পাশে বসানো”: একই ব্যক্তি বা বস্তু বোঝায় এমন দুটি noun পাশাপাশি বসে, দ্বিতীয়টিকে <b>appositive</b> বলে। যেমন <i>Mr. Rahman, our <b>Headmaster</b>, is a very nice man. My friend, <b>Nazrul</b>…</i></p>'
 +box('def','Activity 2 ও 3 উত্তর','Activity 2: <i>his wife, <b>Mrs Salma Begum</b></i>: “Mrs Salma Begum” হলো “wife”-এর appositive।<br>Activity 3: We, <b>the students of class nine</b>…; Kazal, <b>the first boy of our class</b>…; Mr. Rafiq, <b>our class teacher</b>…'),
 [('possessive','সম্বন্ধসূচক','Rina’s pen'),('apostrophe','ঊর্ধ্বকমা (’)',"boys'"),('apposition','সমানাধিকরণ (পাশে বসানো)','Dhaka, the capital')]),
]
mcq=[
 M('“Honesty is the best policy.” — “Honesty” is a/an —',['proper noun','collective noun','abstract noun','material noun'],2),
 M('Which one is a collective noun?',['gold','army','Padma','bravery'],1),
 M('Which one is a material noun?',['team','justice','silver','student'],2),
 M('The plural of “passer-by” is —',['passer-bys','passers-by','passers-bys','passer-bies'],1),
 M('The plural of “crisis” is —',['crisises','crisis','crises','crisi'],2),
 M('The plural of “mouse” is —',['mouses','mice','mices','mouse'],1),
 M('The feminine of “stag” is —',['doe','hind','vixen','mare'],1),
 M('“Teacher” is in —',['masculine gender','feminine gender','common gender','neuter gender'],2),
 M('Choose the correct form: This is a ___ school.',["girl's","girls'","girls's","girl"],1),
 M('Which is correct?',["three day leave","three days' leave","three day's leave","three days leave's"],1),
 M('“Kazal, the first boy of our class, is the editor.” — “the first boy of our class” is a/an —',['possessive','appositive','proper noun','adjective'],1),
 M('“The Maldives ___ an island country.”',['are','is','were','have'],1),
]
sa=[
 ('How many kinds of nouns are there in English? Name them.','There are five kinds of nouns: proper, common, collective, material and abstract.'),
 ('What is the difference between a common noun and a proper noun?','A proper noun names a particular person, place or thing (e.g. Rajshahi) and begins with a capital letter. A common noun names any person or thing of the same class (e.g. city, girl).'),
 ('Can a collective noun take both singular and plural verbs? Give examples.','Yes. When the group acts as one unit it takes a singular verb: The committee was in favour. When the members are thought of separately it takes a plural verb: The committee were divided in their opinions.'),
 ('How is the possessive of a plural noun ending in “s” formed?',"By adding only an apostrophe: girls' school, horses' tails. Other plurals add 's: children's books."),
 ('What is an appositive?','An appositive is a noun placed beside another noun to identify or explain the same person or thing, e.g. Mr. Rahman, our Headmaster, is kind. Here “our Headmaster” is the appositive.'),
]
W(1,'The Noun','Unit 1',Ls,mcq,sa)
