from spk_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
Ls=[
L('Greetings: সালাম ও শুভেচ্ছা',[],'<p>যেকোনো কথোপকথন শুরু হয় শুভেচ্ছা দিয়ে। পরিস্থিতি বুঝে <b>formal</b> (শিক্ষক, অফিস, অপরিচিত) আর <b>informal</b> (বন্ধু, পরিবার) শুভেচ্ছা বেছে নাও।</p>'
 +T([['Good morning / Good afternoon / Good evening','শুভ সকাল / শুভ অপরাহ্ণ / শুভ সন্ধ্যা','Formal'],['Hello! How are you?','হ্যালো! কেমন আছেন?','Formal/Neutral'],['Hi! / Hey! What’s up?','হাই! কী খবর?','Informal'],['How’s it going?','কেমন চলছে?','Informal'],['Nice to see you again.','আবার দেখা হয়ে ভালো লাগল।','Both']],['English','বাংলা অর্থ','কখন'])
 +box('tip','উত্তর দেওয়ার উপায়','<b>I’m fine, thank you. And you?</b> · <b>I’m doing well, thanks!</b> · <b>Not bad.</b> · <b>Pretty good.</b><br>⚠️ “Good night” দেখা হলে নয়, বিদায় নেওয়ার সময় বা ঘুমানোর আগে বলা হয়।'),
 [('greet','শুভেচ্ছা জানানো','Greet your teacher politely.'),('formal','আনুষ্ঠানিক','Use formal English in an interview.'),('informal','অনানুষ্ঠানিক','Hey! is informal.')]),
L('Introducing Yourself: নিজের পরিচয় দেওয়া',[],'<p>নিজের পরিচয় দেওয়ার সহজ কাঠামো: <b>নাম → কোথা থেকে → কী করো → শখ/আগ্রহ</b>।</p>'
 +T([['My name is Rafi. / I’m Rafi.','আমার নাম রাফি।'],['I’m from Cumilla.','আমি কুমিল্লা থেকে।'],['I study in class nine at … School.','আমি … স্কুলে নবম শ্রেণিতে পড়ি।'],['I’m in the business studies group.','আমি ব্যবসায় শিক্ষা বিভাগে।'],['In my free time, I like reading and playing cricket.','অবসরে আমি বই পড়তে আর ক্রিকেট খেলতে পছন্দ করি।'],['I want to be an accountant.','আমি হিসাবরক্ষক হতে চাই।']],['English','বাংলা অর্থ'])
 +box('def','নমুনা (Sample)','“Hello everyone! My name is Nusrat Jahan. I’m from Rajshahi. I’m a student of class ten at Rajshahi Govt. Girls’ High School. I love drawing and listening to music. My dream is to become a doctor. Thank you!”'),
 []),
L('Meeting Others: অন্যের পরিচয় জানা ও পরিচয় করিয়ে দেওয়া',[],T([['What’s your name?','তোমার নাম কী?'],['Where are you from?','তুমি কোথা থেকে এসেছ?'],['Which class are you in?','তুমি কোন ক্লাসে পড়ো?'],['What do you like to do?','তুমি কী করতে পছন্দ করো?'],['This is my friend, Tanvir.','এ আমার বন্ধু তানভীর।'],['Let me introduce you to my cousin.','তোমাকে আমার কাজিনের সাথে পরিচয় করিয়ে দিই।'],['Nice to meet you. / Pleased to meet you.','তোমার সাথে পরিচিত হয়ে ভালো লাগল।'],['Nice to meet you too.','আমারও ভালো লাগল।']],['English','বাংলা অর্থ'])
 +box('def','ছোট কথোপকথন','<b>Rafi:</b> Hi! I’m Rafi. What’s your name?<br><b>Mim:</b> Hello, Rafi. I’m Mim. Nice to meet you.<br><b>Rafi:</b> Nice to meet you too. Which class are you in?<br><b>Mim:</b> I’m in class nine. And you?<br><b>Rafi:</b> Me too! Let’s be friends.'),[]),
L('Saying Goodbye: বিদায় জানানো',[],T([['Goodbye. / Bye!','বিদায়।'],['See you later. / See you tomorrow.','পরে দেখা হবে। / কাল দেখা হবে।'],['Take care.','ভালো থেকো।'],['Have a nice day!','দিনটা ভালো কাটুক!'],['It was nice talking to you.','তোমার সাথে কথা বলে ভালো লাগল।'],['Good night.','শুভ রাত্রি (ঘুমানোর আগে/রাতে বিদায়)।']],['English','বাংলা অর্থ'])+box('tip','প্র্যাকটিস টাস্ক','আয়নার সামনে দাঁড়িয়ে ৩০ সেকেন্ডে নিজের পরিচয় দাও, ফোনে রেকর্ড করে শোনো। প্রতিদিন একজন বন্ধুর সাথে ইংরেজিতে ২ মিনিট কথা বলো।'),[]),
]
mcq=[
 M('সকালে শিক্ষকের সাথে দেখা হলে কোনটি বলবে?',['Good night, sir.','Good morning, sir.','What’s up, sir?','Bye, sir.'],1),
 M('“How are you?” এর সঠিক উত্তর—',['I am Rafi.','I’m fine, thank you. And you?','Nice to meet you.','Goodbye.'],1),
 M('“Nice to meet you” এর উত্তরে বলা হয়—',['Me too fine.','Nice to meet you too.','Thank you, bye.','Good night.'],1),
 M('কোনটি informal শুভেচ্ছা?',['Good afternoon.','How do you do?','Hey! What’s up?','Good evening.'],2),
 M('“Good night” কখন বলা হয়?',['রাতে দেখা হলে','রাতে বিদায় নেওয়ার সময়','সকালে','দুপুরে'],1),
 M('“আমি নবম শ্রেণিতে পড়ি” —',['I read class nine.','I study in class nine.','I am class nine reading.','I am read in nine.'],1),
]
sa=[('Introduce yourself in five sentences.','Hello! My name is Arif Hossain. I’m from Bogura. I study in class nine at Bogura Zilla School. I like playing football and reading story books. I want to become an engineer.'),
 ('“I read in class nine” কি সঠিক?','স্বাভাবিক ইংরেজিতে বলা হয় “I study in class nine” বা “I’m in class nine”। “read” মানে কিছু পড়া (read a book), কোনো ক্লাসে অধ্যয়ন বোঝাতে “study” ব্যবহার করা ভালো।')]
W(1,'Greetings & Introductions','Unit 1',Ls,mcq,sa)
