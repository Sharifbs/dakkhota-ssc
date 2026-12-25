from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('3/1: Adjectives and Degrees',[27,28,29],'<p><b>Adjective</b> noun-এর গুণ, অবস্থা বা পরিমাণ বোঝায়। এটি দুইভাবে কাজ করে: noun-এর আগে বসে <b>modifier</b> (<i>delicious pitha, strong sun</i>) অথবা verb-এর পরে <b>complement</b> (<i>The weather is <b>fantastic</b>.</i>)।</p>'
 +T([['Positive','তুলনা ছাড়া','The temperature is moderate.'],['Comparative','দুজন/দুটির তুলনা (than সহ)','The gourds are bigger and nicer than the previous years.'],['Superlative','অনেকের মধ্যে সেরা/নিকৃষ্ট (the সহ)','January is the coldest month in Bangladesh.']],['Degree','কখন','Example'])
 +'<p><b>গঠনের নিয়ম:</b></p>'+T([['1','এক syllable: +er / +est','mild – milder – mildest'],['2','এক vowel + এক consonant: consonant দ্বিগুণ','big – bigger – biggest'],['3','-e শেষে: +r / +st','nice – nicer – nicest'],['4','দুই বা বেশি syllable: more / most','interesting – more interesting – most interesting'],['5','-y শেষে: y → ier / iest','dirty – dirtier – dirtiest'],['6','Irregular (মুখস্থ)','good–better–best, bad–worse–worst, far–farther–farthest, much/many–more–most, little–less–least']],['Rule','কখন','Example'])
 +box('def','Activity 1 উত্তর','costliest – Rule 5; quicker – Rule 1; higher – Rule 1; thicker – Rule 1; lighter – Rule 1; nicer – Rule 3; bigger – Rule 2; most important – Rule 4.'),
 [('comparative','তুলনামূলক','taller than'),('superlative','সর্বোচ্চ মাত্রা','the tallest'),('irregular','অনিয়মিত','good – better – best')]),
L('3/2: Comparatives: than & as … as',[31,32,33,34],'<p>দুইয়ের তুলনায় <b>comparative + than</b>; সমান বোঝাতে <b>as + positive + as</b>; সমান নয় বোঝাতে <b>not as/so … as</b>। Than-এর পর pronoun হলে subjective (<i>taller than I</i>) বা possessive (<i>bigger than mine</i>) বসে।</p>'
 +box('def','Activity 2 উত্তর','a. smarter b. more expensive c. newer d. better e. nicer f. worse g. more powerful … better')
 +box('def','Activity 3 উত্তর','more exciting than; more violent; more romantic; funnier; Better')
 +box('def','Activity 4 উত্তর','2. She is better at English than I. 3. She has a bigger family than I. 4. Her house is more beautiful than mine. 5. Her clothes are more colourful than mine. 6. Her brothers are younger than mine. 7. She lives nearer to the school than I.')
 +box('def','Activity 5 উত্তর','more fortunate; less polluted; fresher; more relaxed; greener; dirtier; better; more; greater; prettier; better; more important')
 +box('def','Activity 6 উত্তর','2. My school bag isn’t as expensive as yours. 3. I work as hard as you. 4. I’m not as smart as you. 5. I’m not as intelligent as you. 6. I’m as brave as you. 7. I can’t cook as well as you. 8. Your bike isn’t as good as mine. 9. I don’t get as many e-mails as you. 10. I’m as friendly as you.')
 +box('def','Activity 7 উত্তর','a. Shapla isn’t as keen on going outside as her sister. b. Going to Cox’s Bazar is more fun than going to Kuakata. c. Travelling by bus is less expensive than trains. d. The hotter the better. e. In Bangladesh it’s hotter in April than in February. f. Last year’s Pohela Boishakh celebration was the best one I’ve ever had. g. Cox’s Bazar has one of the most famous beaches in the world. h. Dipak isn’t as tall as his friends. i. The village side resorts are getting more and more crowded every year. j. Every year our experience makes us a bit wiser.'),[('as … as','সমান','as tall as')]),
L('3/3: Superlatives',[35,36,37],'<p>তিন বা ততোধিকের মধ্যে সেরা বোঝাতে <b>the + superlative</b> (+ of/in)। <i>the … I have ever seen</i> কাঠামো খুব প্রচলিত।</p>'
 +box('def','Activity 8 উত্তর','a. Flat B is the smallest. b. Flat C is the sunniest. c. Flat C is the largest. d. Flat A is the nearest to the city centre. e. Flat C is the most modern. f. Flat B is the noisiest (downtown). g. Flat A is the most expensive.')
 +box('def','Activity 9 উত্তর (বিপরীত)','Flat C is the largest → Flat B is the smallest; Flat A is the most expensive → Flat B is the cheapest; Flat C is the most modern → Flat B is the oldest.')
 +box('def','Activity 10 উত্তর','a. the best b. most favourite (favourite নিজেই সর্বোচ্চ অর্থ; শুধু “favourite”ও চলে) c. most exciting d. the funniest e. the most horrible f. worst g. coldest h. happiest i. the best')
 +box('def','Activity 11 উত্তর','better; biggest; most successful; friendliest; brighter; a higher; best; highest; more fortunate; happy'),[]),
]
mcq=[
 M('January is the ___ month in Bangladesh.',['cold','colder','coldest','most cold'],2),
 M('This flat is ___ than that one.',['big','bigger','biggest','more big'],1),
 M('Comparative of “bad” is —',['badder','more bad','worse','worst'],2),
 M('Superlative of “interesting” is —',['interestingest','more interesting','most interesting','interestinger'],2),
 M('She is taller than ___.',['me','I','my','mine'],1),
 M('My pencil isn’t as new as ___.',['your','you','yours','your’s'],2),
 M('The hotter, the ___.',['good','better','best','well'],1),
 M('Dirty – dirtier – ___',['dirtyest','dirtiest','most dirty','dirtest'],1),
 M('“The weather is fantastic.” Here “fantastic” is used as a —',['modifier','complement','noun','adverb'],1),
 M('Cox’s Bazar has one of the longest ___ in the world.',['beach','beaches','beachs','beaches’'],1),
]
sa=[
 ('What are the three degrees of adjectives? Give examples.','Positive (tall), comparative (taller) and superlative (tallest): Rina is tall. Rina is taller than Mina. Rina is the tallest girl in the class.'),
 ('How do we form the comparative of adjectives with two or more syllables?','By putting “more” before them: beautiful → more beautiful; superlative with “most”: most beautiful.'),
 ('Rewrite using as … as: “Your bag is expensive. My bag isn’t.”','My bag isn’t as expensive as yours.'),
 ('Write the three forms of: good, far, big, happy.','good–better–best; far–farther–farthest; big–bigger–biggest; happy–happier–happiest.'),
]
W(3,'Adjectives','Unit 3',Ls,mcq,sa)
