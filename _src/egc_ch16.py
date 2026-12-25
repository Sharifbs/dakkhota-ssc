from egc_common import *
def LET(s): return '<div class="cq" style="white-space:pre-line;font-family:inherit">'+s+'</div>'
Ls=[
L('16/1: How to Write an E-mail',[237,238,239,240,241],'<p>কার্যকর e-mail-এর <b>পাঁচটি টিপস</b>:</p>'
 +ol(['<b>Clear purpose</b>: কেন লিখছ তা স্পষ্ট হতে হবে।','<b>Subject line</b>: অর্থপূর্ণ ও সরাসরি; এটি দেখেই প্রাপক পড়বে কিনা ঠিক করে।','<b>পরিচয় নিশ্চিত করো</b>: sender হিসেবে পুরো নাম; initial বা ডাকনাম এড়াও।','<b>সরাসরি মূল কথায় যাও</b>: সংক্ষিপ্ত বাক্য ও অনুচ্ছেদ, active voice (“We are sending your order today”)। Reply হলে আগে প্রশ্নের উত্তর দাও।','<b>পাঠযোগ্য রাখো</b>: সঠিক বানান ও ব্যাকরণ, সাধারণ font, সব capital বা উজ্জ্বল রং নয়; অনুচ্ছেদের মাঝে ফাঁকা লাইন; পাঠানোর আগে পড়ে দেখো।'])
 +'<p>বিষয় অস্পষ্ট বা প্রেরক অপরিচিত হলে e-mail প্রায়ই অপঠিত থেকে যায় বা মুছে ফেলা হয়।</p>'
 +'<p><b>নমুনা (formal)</b></p>'+LET('To: headteacher@pzs.edu.bd\nSubject: Request for leave for three days (12–14 March)\n\nDear Sir,\nI am writing to request leave from 12 to 14 March as I have to attend my elder sister’s wedding in Sylhet.\nI will collect the class notes from my friends and complete all homework after I return.\nThank you for your kind consideration.\n\nYours obediently,\nTanvir Ahmed\nClass IX (Science), Roll 05')
 +'<p><b>নমুনা (informal)</b></p>'+LET('To: probir.das@example.com\nSubject: Holiday plan — hill tracts trip?\n\nHi Probir,\nHope you’re doing well in Bogura! I’ve finally got a week off next month. How about a trip to Bandarban and Rangamati, and then a couple of days at Cox’s Bazar? I’ll book the bus tickets if you’re in.\nLet me know by Friday.\n\nMissing you,\nRafi'),
 [('subject line','বিষয়বস্তু লাইন','Subject: Leave application'),('concise','সংক্ষিপ্ত','short and clear')]),
]
mcq=[
 M('Which part of an e-mail helps the receiver decide whether to read it?',['signature','subject line','attachment','greeting'],1),
 M('An effective e-mail should be —',['long and decorative','concise and clear','written in capital letters','full of abbreviations'],1),
 M('Which voice is preferred in e-mails?',['passive','active','reported','mixed'],1),
 M('Why should you use your full name as sender?',['to look formal','so the receiver recognizes you','to fill space','it is a rule of grammar'],1),
]
sa=[
 ('Mention the five tips for writing an effective e-mail.','Have a clear purpose, use a meaningful subject line, make your identity clear, get to the point concisely, and make the e-mail readable with correct language and simple format.'),
 ('Why are some e-mails bypassed?','Because the subject line does not look important, the sender is unfamiliar, or the e-mail is hard to read, so the receiver ignores it or keeps it for later.'),
]
W(16,'E-mails','Unit 16',Ls,mcq,sa)
