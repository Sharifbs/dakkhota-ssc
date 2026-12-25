from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('5/1: Primary and Modal Auxiliaries',[79,80,81],'<p>Auxiliary verb দুই রকম: <b>Primary</b> (am/is/are/was/were, have/has/had, do/does/did) এবং <b>Modal</b> (can/could, may/might, will/would, shall/should, must, ought to, need)।</p>'
 +T([['Past form','আছে (is → was)','নেই'],['3rd person -s','আছে (he has/does)','নেই (he can, he must)'],['Infinitive','to be, to have, to do','নেই (to can ✗)']],['বৈশিষ্ট্য','Primary','Modal'])
 +'<p>Modal-এর পরে সবসময় <b>base verb</b> (to ছাড়া) বসে: <i>He can swim.</i> Modal দিয়ে সম্ভাবনা, নিশ্চয়তা, সামর্থ্য, অনুরোধ, অনুমতি, বাধ্যবাধকতা, নিষেধ, উপদেশ ইত্যাদি বোঝানো হয়। <b>need</b> দুই রকমই: main verb (<i>He needs rest</i>) ও modal (<i>We needn’t take a taxi</i>)।</p>'
 +box('def','Activity 1 উত্তর','Can I borrow…? = অনুমতি (বর্তমান/ভবিষ্যৎ); I can give it tomorrow = সামর্থ্য/প্রস্তাব (ভবিষ্যৎ); Would Ben lend…? = ভদ্র অনুরোধ/অনুমান (ভবিষ্যৎ); You could ask him = পরামর্শ; He might = সম্ভাবনা (ভবিষ্যৎ)।'),
 [('modal auxiliary','সাহায্যকারী ভাবসূচক ক্রিয়া','can, must, should')]),
L('5/2: Can and Could',[81,82,83,84,85],ul(['<b>সামর্থ্য:</b> <i>I can sing.</i> অতীত সামর্থ্য: <i>I could walk for miles before.</i>','<b>অক্ষমতা/নিষেধ:</b> <i>You cannot bring mobile phones into the classroom.</i> (cannot এক শব্দে লেখা হয়)','<b>অনুমতি ও অনুরোধ:</b> can (অনানুষ্ঠানিক), could (বেশি ভদ্র): <i>Could I use your laptop?</i>','<b>সম্ভাবনা/পরামর্শ:</b> <i>You could read books.</i>'])
 +box('def','Activity 1 উত্তর','a. Can; can; Can; Could b. Can; can’t; Could c. Can; can; can’t d. Could; can’t; can’t; Could e. could; can’t; could; could; can f. Can; can; couldn’t; Could; can'),[('ability','সামর্থ্য','I can swim.')]),
L('5/3: May and Might',[86,87,88],'<p><b>may/might + base verb</b> দিয়ে অনিশ্চিত সম্ভাবনা (বর্তমান বা ভবিষ্যৎ): <i>It may rain this evening. He might offer you the job.</i> <b>may</b> বেশি সম্ভাবনা, <b>might</b> কম। <b>May</b> দিয়ে আনুষ্ঠানিক অনুমতি: <i>May I ask you a question? Those who have finished may leave.</i> সম্ভাবনা বোঝাতে may/might সাধারণত প্রশ্নে বসে না।</p>'
 +box('def','Activity 1 উত্তর','a. may/might rain b. may/might like/want c. may/might not come'),[('possibility','সম্ভাবনা','It may rain.')]),
L('5/4: Will, Won’t and Would',[89,90,91],'<p><b>will/won’t</b>: নিশ্চিত ভবিষ্যৎ (<i>We will meet at 7.00</i>); negative প্রশ্নে won’t (<i>Won’t you come?</i>)। <b>would</b>: আমন্ত্রণ, অনুরোধ ও ভদ্র কথোপকথন (<i>Would you like to join us? Would you please…?</i>)। স্বরধ্বনিতে শেষ হলে সংক্ষেপ ’d (I’d, she’d), কিন্তু “it’d” না লিখে “it would”।</p>'
 +box('def','Activity 1 উত্তর','a. won’t; will; will; won’t b. will c. Would; Would d. Would; Would; Would e. will'),[]),
L('5/5: Must, Mustn’t, Need, Needn’t',[92,93,94,95],ul(['<b>must</b> = বাধ্যবাধকতা: <i>You must submit your essays tomorrow.</i>','<b>mustn’t</b> = নিষেধ: <i>You must not copy from any book.</i>','<b>must / can’t</b> = যৌক্তিক অনুমান: <i>He must be crazy. It simply can’t be.</i>','<b>need to</b> = প্রয়োজন: <i>You need to speak clearly.</i>','<b>needn’t</b> (to ছাড়া) = প্রয়োজন নেই: <i>You needn’t wear new clothes.</i>'])
 +box('tip','পার্থক্য','<p>mustn’t = করা যাবে না; needn’t = করার দরকার নেই (চাইলে করা যায়)।</p>')
 +box('def','Activity 1 উত্তর','a. must b. can’t; must c. must; mustn’t d. must/needs to e. must f. can’t g. mustn’t h. must/need to; needn’t i. needn’t; must'),[('obligation','বাধ্যবাধকতা','must'),('prohibition','নিষেধ','mustn’t')]),
L('5/6: Should and Ought to',[96,97,98,99,100],'<p><b>should/ought to + base verb</b>: উপদেশ (<i>You should see a doctor</i>), মতামত (<i>You ought to read it</i>), প্রত্যাশিত ভবিষ্যৎ (<i>He should be here at 4.00</i>)। Negative: shouldn’t / ought not to; প্রশ্নে সাধারণত should ব্যবহৃত হয়।</p>'
 +box('def','Activity 1 উত্তর','should; Should; should; should; should; should; should; Should; shouldn’t')
 +box('def','Activity 2 উত্তর','shouldn’t; should; should; shouldn’t; should; shouldn’t; Should; shouldn’t; should'),[('advice','উপদেশ','You should rest.')]),
L('5/7: Review of Modals',[101],T([['can','ability, permission, request, prohibition (cannot)','I can type. Can I come in?'],['could','past ability, polite request, possibility','Could you help me?'],['must / mustn’t','obligation, deduction, prohibition','You must obey. He must be tired.'],['may','possibility, formal permission','May I come in?'],['might','weaker possibility, suggestion','You might listen to BBC.'],['should','advice, opinion, expectation','You should exercise.'],['needn’t','absence of obligation','You needn’t hurry.']],['Modal','Function','Example']),[]),
]
mcq=[
 M('I ___ swim when I was five.',['can','could','may','must'],1),
 M('___ I come in, sir? (formal permission)',['May','Must','Should','Need'],0),
 M('You ___ smoke here. It is prohibited.',['needn’t','mustn’t','may','could'],1),
 M('You ___ hurry. We have plenty of time.',['mustn’t','needn’t','can’t','should'],1),
 M('He ate a dozen eggs! He ___ be crazy.',['must','may','should','need'],0),
 M('You have a fever. You ___ see a doctor.',['should','can','may','would'],0),
 M('___ you like some tea?',['Will','Would','Shall','Should'],1),
 M('Which one has a past form?',['must','may','have','can'],2),
 M('“It might rain.” Here “might” expresses —',['permission','ability','possibility','obligation'],2),
 M('He ___ to go there. (modal + to)',['ought','should','must','can'],0),
]
sa=[
 ('Mention three differences between primary and modal auxiliaries.','Modals have no past forms, no -s form in the third person and no infinitive form; primary auxiliaries have all of these (was, has, to be).'),
 ('What is the difference between “mustn’t” and “needn’t”?','“Mustn’t” means something is not allowed (You mustn’t smoke here); “needn’t” means something is not necessary (You needn’t come early).'),
 ('Which modal shows stronger possibility, may or might?','May shows stronger possibility; might shows a weaker possibility.'),
 ('Write a sentence using “could” for past ability.','I could walk for miles before, but now I can’t.'),
]
W(5,'Verbs: Modals','Unit 5',Ls,mcq,sa)
