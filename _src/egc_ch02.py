from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('2/1: Subject & Object Pronouns, Possessives',[19,20,21],'<p>Noun-এর বদলে যে শব্দ বসে তা <b>Pronoun</b>। বাক্যে কাজ অনুযায়ী এর রূপ বদলায়:</p>'
 +T([['I','me','my','mine'],['you','you','your','yours'],['he','him','his','his'],['she','her','her','hers'],['it','it','its','—'],['we','us','our','ours'],['they','them','their','theirs']],['Subject pronoun','Object pronoun','Possessive adjective','Possessive pronoun'])
 +ul(['<b>Subject pronoun</b> verb-এর কর্তা: <i><b>He</b> told me that the tire got punctured.</i>','<b>Object pronoun</b> verb বা preposition-এর কর্ম: <i>I don’t like <b>him</b>.</i>','<b>Possessive adjective</b> সবসময় noun-এর আগে বসে: <i>This is <b>my</b> passport. <b>My</b> brother lives in Indonesia.</i>','<b>Possessive pronoun</b> একা বসে, পরে noun থাকে না (noun-এর পুনরাবৃত্তি এড়ায়): <i>The navy blue T-shirt is <b>mine</b>. How old is <b>yours</b>?</i>'])
 +box('tip','সাধারণ ভুল','<p><i>its</i> (possessive) আর <i>it’s</i> (= it is) আলাদা। Possessive pronoun-এ কখনো apostrophe বসে না: <i>yours, hers, ours, theirs</i> (your’s ✗)।</p>')
 +box('def','Activity 1 উত্তর (subject/object pronoun)','Three other people work with <b>me</b> here… <b>We</b> all are good friends. Jibon is a good singer. <b>He</b> always sings and works. I’m a fan of <b>his</b> singing. Sathi is a little senior to <b>me</b>. <b>She</b> is a bit serious… If <b>I</b> make any mistake, <b>she</b> scolds <b>me</b> but loves <b>me</b> a lot too… Bokul is of <b>my</b> age… because of <b>his/her</b> pleasing personality… <b>He/She</b> is never angry… Our manager doesn’t like <b>our</b> friendship. She keeps an eye on <b>us</b> always. <b>We</b> enjoy <b>her</b> anxiety.'),
 [('pronoun','সর্বনাম','he, it, they'),('possessive adjective','সম্বন্ধসূচক বিশেষণ','my book'),('possessive pronoun','সম্বন্ধসূচক সর্বনাম','The book is mine.')]),
L('2/2: Possessives in Use (Activities 2–4)',[21,22,23,24],box('def','Activity 2 উত্তর','(1) <b>You</b> look tired → (প্রসঙ্গে) <b>Your</b> face looks tired / You look tired; (2) <b>my</b>; (3) <b>Her</b>; (4) <b>yours</b>; (5) <b>My</b>; (6) <b>His</b>; (7) <b>yours</b>; (8) <b>their/our</b>; (9) <b>ours</b>; (10) <b>our</b>; (11) <b>their</b>; (12) <b>theirs</b>; (13) <b>ours</b>.')
 +box('def','Activity 3 উত্তর (সঠিক/ভুল)','1. our ✓ 2. ours → <b>our</b> 3. our ✓ 4. My → <b>Mine</b>; his ✓ 5. Mine → <b>My</b>; Theirs → <b>His</b> 6. their → <b>his</b>; our ✓ 7. It → <b>Its</b> 8. theirs → <b>their/his</b>; Ours → <b>us</b> 9. them → <b>their/his</b> 10. her → <b>hers</b> 11. we → <b>us</b>; theirs → <b>their/his</b>; We ✓')
 +box('def','Activity 4 উত্তর','Look at <b>your</b> ticket. It’s <b>yours</b>. Can I see <b>my</b> ticket? … I mean <b>your</b> seat is D3. … where should we put <b>our</b> bags? … I’ll put <b>mine</b> under my seat. Since <b>yours</b> is a heavier one… What are <b>their</b> seat numbers? — <b>Theirs</b> are G1 and G2.'),[]),
L('2/3: Reflexive Pronouns & each other',[24,25,26],'<p>Subject নিজের উপরই কাজ করলে বা "নিজে নিজে" বোঝাতে <b>reflexive pronoun</b> (-self/-selves) ব্যবহার হয়।</p>'
 +T([['I','myself'],['you (singular)','yourself'],['he / she / it','himself / herself / itself'],['we','ourselves'],['you (plural)','yourselves'],['they','themselves']],['Subject','Reflexive'])
 +ul(['কিছু verb-এর সাথে বেশি বসে: <i>build, cook, do, enjoy, hurt, paint, teach, make, organize</i>।','গঠন: Subject + verb + reflexive (<i>I prepared <b>myself</b> for the party.</i>) অথবা Subject + verb + object + reflexive (<i>We organized a party <b>ourselves</b>.</i>)।','কাজের ফল শুধু subject-এর উপর: <i>Don’t touch the rod. You’ll hurt <b>yourself</b>.</i>','অন্য কেউ নয়, subject নিজেই করেছে: <i>She made the ice cream <b>herself</b>.</i>','দুজন পরস্পরের প্রতি একই কাজ করলে <b>each other</b>: <i>Joyita and Jalal love <b>each other</b>.</i>'])
 +box('def','Activity 5 উত্তর','…we did similar programmes <b>ourselves</b>. …Nasreen has innovated <b>herself</b> how to recycle… You endeavoured to raise fund for the programmes <b>yourselves</b>. …how students can help the country and engage <b>themselves</b> for good causes.')
 +box('def','Activity 6 উত্তর (নমুনা)','we designed <b>everything ourselves</b>. It took long time to <b>do it ourselves</b>… you didn’t <b>make the furniture yourselves</b>… He <b>made it himself</b>… people who <b>make things themselves</b>.'),
 [('reflexive pronoun','আত্মবাচক সর্বনাম','myself, themselves'),('each other','পরস্পর','They help each other.')]),
]
mcq=[
 M('This pen is not ___; it is Rafi’s.',['my','mine','me','I'],1),
 M('Rahim and ___ went to school together.',['me','I','my','mine'],1),
 M('Is this book ___?',['your','yours','you','your’s'],1),
 M('The dog wagged ___ tail.',["it's",'its','it','its’'],1),
 M('Don’t touch the iron. You’ll burn ___.',['you','yours','yourself','yourselves'],2),
 M('The students arranged the fair ___.',['themself','theirselves','themselves','them'],2),
 M('Mitu and Ritu help ___ in studies.',['themselves','each other','herself','theirs'],1),
 M('Our manager keeps an eye on ___.',['we','our','us','ours'],2),
 M('Which one is a possessive adjective?',['mine','theirs','our','ours'],2),
 M('“The navy blue T-shirt is mine.” Here “mine” is a —',['possessive adjective','possessive pronoun','reflexive pronoun','object pronoun'],1),
]
sa=[
 ('What is the difference between a possessive adjective and a possessive pronoun?','A possessive adjective (my, your, his, her, our, their) is always followed by a noun: This is my bag. A possessive pronoun (mine, yours, his, hers, ours, theirs) stands alone without a noun: This bag is mine.'),
 ('When do we use reflexive pronouns? Give two examples.','When the action affects only the subject (You’ll hurt yourself) or to show that the subject did it without anyone else’s help (She made the cake herself).'),
 ('When do we use “each other”?','When two persons do the same action to one another: Joyita and Jalal love each other.'),
 ('Correct the sentence: “Mine friend was Hitesh.”','My friend was Hitesh. (A possessive adjective, not a possessive pronoun, must come before a noun.)'),
]
W(2,'Pronouns and Possessives','Unit 2',Ls,mcq,sa)
