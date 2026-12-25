from egc_common import *
def LET(s): return '<div class="cq" style="white-space:pre-line;font-family:inherit">'+s+'</div>'
Ls=[
L('20/1: Writing Summaries',[282,283,284,285],'<p><b>Summary</b> হলো অন্যের লেখার মূল তথ্য বা যুক্তি নিজের ভাষায় সংক্ষেপে বলা। ব্যস্ত পাঠককে দ্রুত ধারণা দেয়, বোঝার ক্ষমতা যাচাই করে।</p>'
 +ul(['মূল লেখা মনোযোগ দিয়ে পড়ো; প্রধান পয়েন্ট দাগাও বা নোট নাও।','নোট দেখে নিজের ভাষায় পূর্ণ বাক্যে লেখো।','সাধারণত মূলের প্রায় <b>এক-তৃতীয়াংশ</b> দৈর্ঘ্য (১৫০ শব্দ → প্রায় ৫০ শব্দ)।','উদাহরণ, পুনরাবৃত্তি, অপ্রয়োজনীয় বিবরণ বাদ দাও; নিজের মতামত যোগ করো না।','উদ্ধৃতি দিলে quotation mark ও সূত্র দাও, নইলে তা <b>plagiarism</b>।'])
 +box('def','নমুনা: The Lion and the Mouse','A mouse, whose life had once been spared by a lion, later returned the kindness by freeing the lion from a hunter’s net.'),
 [('summary','সারাংশ',''),('plagiarism','লেখা চুরি','using others’ words as your own')]),
L('20/2: Practice in Summarizing',[285,286,287,288,289,290,291],'<p>নিচে পাঠ্যবইয়ের activity-গুলোর উত্তর দেওয়া হলো।</p>'
 +box('def','Activity 1: Reasons for Reading (নমুনা সারাংশ)','We read for different purposes such as pleasure, information and instruction, and we read different materials at different speeds. Difficult texts and directions need slow, careful reading, while light material can be read quickly.')
 +box('def','Activity 2 উত্তর','i) c. has a complicated brain ii) d. a switchboard with billions of connections iii) d. it can’t be forced to harm a human being')
 +box('def','Activity 3 উত্তর','(a) perform/do (b) designation (c) Tony (d) artificial (e) nearly as complicated as / like (f) homes (g) accept / believe (h) fear')
 +box('def','Activity 4 উত্তর','<b>Key words:</b> farms, small towns, depend on each other, invent their own pleasures, read aloud, sang together, modern families, apart, recreational facilities.<br><b>Summary:</b> A hundred and fifty years ago, families on farms and in small towns had no modern entertainment, so they created their own fun together by reading, playing and singing. Modern families, however, seldom do things together; members go out separately and depend on recreational facilities for entertainment.')
 +box('def','Activity 5: Strange Dreams Come True (নমুনা)','In the past, people dreamed of things that seemed impossible, such as flying in the sky, travelling deep under the sea and seeing things invisible to the eye. Those dreams seemed strange then. Through science and human effort, these dreams have now come true. The poem shows that today’s dreams can become tomorrow’s reality.'),[]),
]
mcq=[
 M('A summary is usually about — of the original.',['half','one-third','two-thirds','one-tenth'],1),
 M('Using another writer’s words without acknowledgement is —',['paraphrasing','summarizing','plagiarism','quoting'],2),
 M('A summary should be written in —',['the original words','your own words','note form only','dialogue'],1),
 M('In a summary you should NOT —',['include main points','use complete sentences','add your own opinion','shorten the text'],2),
]
sa=[
 ('What is a summary?','A restatement of the main information or argument of someone else’s writing in one’s own words, shorter than the original.'),
 ('How long should a summary usually be?','About one-third of the original; for example, a 150-word passage would have a summary of about 50 words.'),
 ('Why are summaries useful?','They give busy readers a quick overview, show that the writer has understood the text, and help the writer understand the material better.'),
]
W(20,'Writing Summaries','Unit 20',Ls,mcq,sa)
