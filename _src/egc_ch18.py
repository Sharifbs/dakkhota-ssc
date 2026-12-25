from egc_common import *
def LET(s): return '<div class="cq" style="white-space:pre-line;font-family:inherit">'+s+'</div>'
Ls=[
L('18/1: Narrative Writing',[268,269,270,271],'<p><b>Short composition</b> কয়েকটি ঘনিষ্ঠভাবে সম্পর্কিত paragraph নিয়ে গঠিত। এতে লেখকের মতামত স্পষ্ট ও সুবিন্যস্তভাবে প্রকাশ পায়। দৈর্ঘ্যে paragraph-এর চেয়ে বড়, কিন্তু কাঠামো একই রকম। তিনটি অংশ: <b>Introduction</b> (কী আলোচনা হবে), <b>Body</b> (ভাবের বিস্তার), <b>Conclusion</b> (সংক্ষিপ্ত সারাংশ; নতুন ভাব নয়)।</p><p>Gulliver’s Travels-এর অংশ এবং Rashed-এর দাদার মৃত্যুর স্মৃতি narrative writing-এর উদাহরণ: অতীত কাল, সময়ানুক্রম, ব্যক্তিগত অনুভূতি।</p>'
 +'<p><b>নমুনা: A Sweet Memory of My Life (Activity 1)</b></p>'+LET('Some memories stay fresh in our minds forever. For me, the sweetest one is the day I received the best student award in class six.\n\nIt was the annual prize-giving ceremony of our school. The field was decorated with colourful flags, and parents filled the chairs. I was sitting with my classmates, not expecting anything special. Suddenly the Head Teacher announced, “The best student award goes to Nabila Rahman.” For a moment I could not believe my ears. My friends pushed me forward, and I walked to the stage with trembling legs. The chief guest handed me a crest and a set of books and patted me on the head. When I looked at the audience, I saw my mother wiping tears of joy.\n\nThat evening my father bought sweets for the whole neighbourhood. The award taught me that hard work is always rewarded. Whenever I feel discouraged, I remember that day and find new strength.'),
 [('introduction','ভূমিকা',''),('body','মূল অংশ',''),('conclusion','উপসংহার','')]),
L('18/2: Descriptive Writing',[271,272,273,274,275,276,277],'<p>Descriptive composition-এ কোনো ভ্রমণ, স্থান বা কল্পিত পরিস্থিতির বিশদ ছবি আঁকা হয় (নমুনা: Cox’s Bazar ভ্রমণ)। কল্পনাভিত্তিক বিষয়ে (“Imagine that you have become…”) সাধারণত conditional/would ব্যবহৃত হয়।</p>'
 +'<p><b>নমুনা: If I Were the Education Minister (Activity 4)</b></p>'+LET('If I were the Education Minister of Bangladesh, my first goal would be to make English learning practical and enjoyable for school students.\n\nFirstly, I would ensure that every school has trained English teachers. Regular training would help them use communicative methods instead of making students memorize answers. Secondly, I would introduce speaking and listening tests in public examinations, so that students practise all four skills. Thirdly, I would set up English language clubs and libraries with easy storybooks, newspapers and audio-visual materials in every school. In addition, I would use television, radio and online platforms to provide free English lessons for students in remote areas.\n\nFinally, I would reduce the pressure of memorization and encourage creative writing. I believe these steps would help our students learn English with confidence and prepare them for the global world.'),[('imaginary','কাল্পনিক','')]),
]
mcq=[
 M('A short composition consists of —',['one sentence','several related paragraphs','one paragraph only','a list of points'],1),
 M('The conclusion of a composition should —',['introduce new ideas','sum up what is discussed','ask questions only','repeat the title'],1),
 M('Narrative writing is generally written in the —',['future tense','past tense','imperative mood','passive voice only'],1),
]
sa=[
 ('What are the three parts of a short composition?','Introduction, which presents the ideas; body, which develops them; and conclusion, which briefly sums up without adding new ideas.'),
 ('How is a short composition different from a paragraph?','It is longer and made of several related paragraphs, but its structure is similar to that of a paragraph.'),
]
W(18,'Short Composition','Unit 18',Ls,mcq,sa)
