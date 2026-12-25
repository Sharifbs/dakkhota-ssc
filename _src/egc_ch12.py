from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('12/1: The Passive: Form and Use',[185,186,189,190],'<p>কাজটি <b>কে করেছে</b> তার চেয়ে <b>কী করা হয়েছে</b> বেশি গুরুত্বপূর্ণ হলে <b>passive</b> ব্যবহার হয়; active-এর object passive-এ subject হয়। সংবাদ, বিজ্ঞপ্তি ও আনুষ্ঠানিক লেখায় বেশি দেখা যায়: <i>The school was established in 1856.</i> কর্তা জানানো জরুরি হলে <b>by + agent</b>: <i>They are painted by Zainul Abedin.</i></p>'
 +'<p><b>গঠন:</b> be (tense অনুযায়ী) + <b>past participle</b>।</p>'
 +T([['Present simple','am/is/are + V3','English is used by almost all countries.'],['Present continuous','am/is/are being + V3','The plan is being prepared by the captains.'],['Past simple','was/were + V3','Radio was invented by Marconi.'],['Past continuous','was/were being + V3','Medicines were being experimented.'],['Present perfect','has/have been + V3','The invitation cards have already been sent.'],['Modal','modal + be + V3','The photo can be downloaded from the net.'],['Going to','be going to be + V3','A new bridge is going to be built.']],['Tense','Passive form','Example'])
 +box('tip','মনে রাখো','<p>Intransitive verb-এর (object নেই) passive হয় না: <i>take place</i>-এর passive “is going to be taken place” ভুল; সঠিক: <i>The programme is going to take place on 13 May.</i></p>'),
 [('passive voice','কর্মবাচ্য','The letter was written.'),('agent','কর্তা (by + …)','by Marconi')]),
L('12/2: Passive in Use (Activities)',[187,188,189,191,192,193,194,195],box('def','Activity 1 উত্তর','was taken; got stuck/was stuck; was being repaired; was told; was given; were entertained; was stopped; was checked; were charged; was taken; was unlocked')
 +box('def','Activity 2 উত্তর (নমুনা)','was made/was taken (2014); is being financed/implemented; will be benefited; is completed/opened; are being visited')
 +box('def','Activity 3 উত্তর','(b) when were they taken? (c) I wasn’t invited (d) The party wasn’t planned (e) many people weren’t invited (f) is going to be arranged soon (g) How many people were invited (h) many people will be invited (i) I’m not surprised')
 +box('def','Activity 5 উত্তর (নমুনা)','We are situated at Pubail. You are requested to send your kid to us. i. A spacious campus is provided near Dhaka. ii. Extra care is taken for slow learners. iii. Residential facilities are provided. iv. Our school buses are sent to the city on Friday and Saturday. v. Alternative assessment of our learners is done. vi. Extra hours and private tutors are not needed. vii. Academic matters are learnt; physical, cultural and social welfare activities are taken part in. viii. Students are sent to different institutions as part of exchange programmes.')
 +box('def','Activity 6 উত্তর','has been stolen; had kept; is pasted; will be contacted/will be interviewed; was coming; saw; was being carried; couldn’t be detained; was wearing; can be unattended; collect/are checked; would find; got (has got); are needed; can be identified; had; is broken; is seen; will be sent')
 +box('def','Activity 7 উত্তর (command)','Use an A4 size paper. First, tear it into four pieces: fold it in the middle and tear it into two pieces; fold each piece again and tear it to make four equal pieces. Place one piece on the table with the long sides down. Draw a horizontal line about a quarter of the way from the top. Draw two vertical lines down from it to make three equal parts. Tear along these lines up to the horizontal line to create three flaps. Fold the left flap toward you and the right flap away from you; don’t fold the centre flap. Attach a paper clip to the bottom of the centre flap. Finally, raise it high and let it fall.')
 +box('def','Activity 8 উত্তর','a. Valuable things were stolen at Dhanmondi; 2 were killed and 3 were injured. b. Eve-teasers were severely punished in Bangladesh, and people rejoiced. c. 10 people were killed on the Dhaka–Aricha highway. d. A Russian airliner crashed in Sinai and more than 300 people were killed. e. Polythene was seized and 10 shop owners were arrested. f. 5,00,000 saplings were planted for roadside afforestation.')
 +box('def','Activity 9 উত্তর','to be criticized; will be staged; are visited by millions of people; is used by; It was built by Emperor Shah Jahan.'),[]),
]
mcq=[
 M('English ___ in almost all countries.',['uses','is used','is using','used'],1),
 M('Radio ___ by Marconi.',['invented','was invented','is invented','has invented'],1),
 M('The plan ___ by the captains now.',['is prepared','is being prepared','was prepared','prepares'],1),
 M('The cards ___ already ___.',['have … sent','have … been sent','had … send','are … sending'],1),
 M('The photo can ___ from the net.',['download','be downloaded','downloaded','be download'],1),
 M('Passive of “Who wrote it?” is —',['By whom was it written?','Who was it written?','By whom it was written?','Whom was it written by?'],0),
 M('Which verb cannot be made passive?',['write','build','happen','send'],2),
 M('The bridge ___ next year.',['will be built','will build','is built','was built'],0),
]
sa=[
 ('When do we use the passive voice?','When the action or the object is more important than the doer, or the doer is unknown; it is common in news reports and formal writing.'),
 ('Change into passive: “We have already sent the invitation cards.”','The invitation cards have already been sent.'),
 ('Change into passive: “Is Jami videoing the programme?”','Is the programme being videoed by Jami?'),
 ('Why is “The programme is going to be taken place” wrong?','Because “take place” is intransitive (it has no object), so it cannot be made passive. The correct form is “The programme is going to take place.”'),
]
W(12,'The Passive','Unit 12',Ls,mcq,sa)
