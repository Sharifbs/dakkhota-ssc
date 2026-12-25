from egc_common import *
exec(open('/home/claude/egc/parts/u4a.py').read()); exec(open('/home/claude/egc/parts/u4b.py').read())
Ls=LA+LB
mcq=[
 M('Milk ___ white.',['are','is','was','has'],1),
 M('Look! The baby ___.',['sleeps','is sleeping','slept','has slept'],1),
 M('I ___ this painting.',['like','am liking','is liking','liking'],0),
 M('She ___ already left.',['have','has','had been','is'],1),
 M('They have been waiting ___ 3 o’clock.',['for','since','from','at'],1),
 M('I met her two years ___.',['before','since','ago','for'],2),
 M('When I reached the station, the train ___.',['left','has left','had left','leaves'],2),
 M('We ___ play kabadi in our childhood.',['use to','used to','using to','were used'],1),
 M('Look at the clouds! It ___ rain.',['will','is going to','shall','would'],1),
 M('The train to Sylhet ___ at 11 a.m. tomorrow.',['leaves','left','has left','had left'],0),
 M('He was studying when the phone ___.',['rings','rang','was ringing','has rung'],1),
 M('Correct past form of “spring” is —',['springed','sprang','sprung','springs'],1),
]
sa=[
 ('When do we use the present perfect instead of the simple past?','For experiences or recent events whose time is not mentioned and whose result is still relevant: I have lost my key. When a definite past time is given we use the simple past: I lost my key yesterday.'),
 ('Name four types of verbs not normally used in the continuous form.','Sense verbs (see, hear), state of mind verbs (know, understand), emotion verbs (like, hate) and possession verbs (have, own).'),
 ('What is the difference between “I’m going to post it” and “I’ll post it”?','“I’m going to post it” shows a plan made before speaking; “I’ll post it” is a decision or offer made at the moment of speaking.'),
 ('Use “used to”: Karim went to movies regularly; now he watches TV.','Karim used to go to movies regularly, but now he watches TV at home.'),
 ('Show the difference between past perfect and simple past with an example.','When I reached her house, she had already left. (Leaving happened first, so it takes the past perfect; reaching is in the simple past.)'),
]
W(4,'Verbs and Tenses','Unit 4',Ls,mcq,sa)
