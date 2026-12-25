from egc_common import *
def T(rows,head): return '<div class="tw"><table><tr>'+''.join(f'<th>{h}</th>' for h in head)+'</tr>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>'
def LET(s): return '<div class="cq" style="white-space:pre-line;font-family:inherit">'+s+'</div>'
Ls=[
L('21/1: How to Describe Graphs and Charts',[292,293,294],'<p>প্রশ্নের ভাষা হুবহু কপি না করে নিজের ভাষায় (paraphrase) লেখো, সবচেয়ে গুরুত্বপূর্ণ তথ্য ও প্রবণতা (trend) তুলে ধরো, সংখ্যা নির্ভুল রাখো এবং বাক্যগঠনে বৈচিত্র্য আনো। শুরুতে একটি <b>overview</b> দাও।</p>'
 +T([['Simple past','শেষ হয়ে যাওয়া সময়','in 1950, last year'],['Present perfect','অসমাপ্ত সময়','since 1950, this year'],['Future / is expected to / is predicted to / is likely to','ভবিষ্যৎ বা অনুমিত তথ্য','in 2030, next year']],['Tense','কখন','উদাহরণ'])
 +'<p>বড় পার্থক্য: <b>many, much, far, significantly</b> (much more than)। ছোট পার্থক্য: <b>slightly, nearly as … as</b>।</p>'
 +box('tip','Bar chart দেখে যা জিজ্ঞেস করবে','১) উল্লম্ব/অনুভূমিক অক্ষ কী মাপে? ২) অন্য অক্ষে তথ্য কীভাবে ভাগ করা? ৩) বারের ভিন্ন রং কী বোঝায়? ৪) তথ্য কবে সংগৃহীত? এককগুলো (%/US$) খেয়াল করো।')
 +T([['rise, increase, grow, go up','বৃদ্ধি'],['fall, decrease, decline, drop','হ্রাস'],['fluctuate, ups and downs','ওঠানামা'],['remain stable, level off','স্থির থাকা'],['reach a peak / the lowest point','সর্বোচ্চ / সর্বনিম্ন বিন্দু'],['sharp, significant, gradual, slight','দ্রুত, উল্লেখযোগ্য, ধীরে, সামান্য']],['শব্দ','অর্থ']),
 [('trend','প্রবণতা','an upward trend'),('fluctuate','ওঠানামা করা','Prices fluctuated.'),('proportion','অনুপাত','')]),
L('21/2: Bar Charts and Line Graphs',[294,295,296],'<p>পাঠ্যবইয়ের model answer অনুযায়ী Activity-র উত্তর:</p>'
 +box('def','Activity 1 উত্তর (শূন্যস্থান)','shows → compares → double → marked → By contrast → highest → smaller → in spite of')
 +box('def','Activity 2 উত্তর (GDP growth, পাঠ্যবইয়ের answer key অনুসারে)','This graph presents the GDP growth rate of Bangladesh from 2006 to 2015. There were ups and downs in the growth rate. In 2006 it was 5.95%, and it rose to the highest level of 6.63% in 2007. After that there was a gradual decline: the rate was 6.43% in 2008, 6.19% in 2009, 5.75% in 2011 and only 5.57% in 2012, the lowest in the period. In the next two years there was a significant improvement, and the rate rose to 6.46% and 6.52%. Then it fell again to around 6.01–6.12%. Thus the growth rate fluctuated throughout the ten years.')
 +box('tip','Activity 3/4 লেখার কাঠামো','১) কী দেখানো হয়েছে (দেশ, বছর, একক)। ২) সর্বোচ্চ ও সর্বনিম্ন মান। ৩) দেশগুলোর তুলনা (much higher than, slightly lower than)। ৪) সার্বিক মন্তব্য দিয়ে শেষ। প্রশ্নের চিত্রের সংখ্যাগুলো ঠিকভাবে ব্যবহার করো।'),[]),
L('21/3: Pie Charts, Line Graphs and Tables',[297,298,299,300,301,302,303,304],'<p>দুটি চিত্র একসাথে থাকলে ভাবো: দুটি কীসের সাথে সম্পর্কিত, সম্পর্ক কী (মিল, পার্থক্য, কার্যকারণ), কোন দিকগুলো তুলে ধরবে, এবং আলাদা অনুচ্ছেদে নাকি তুলনামূলকভাবে লিখবে।</p>'
 +box('def','Activity 5 (pie charts) নমুনা শূন্যস্থান','… on housing, <b>whereas/while</b> in Japan housing accounted for just 21% … <b>However</b> … in Malaysia the actual proportion was <b>higher</b> (27%) … transport, at 20%, but this was much <b>lower</b> in Malaysia (10%). In both countries the <b>smallest</b> percentage of expenditure was on health care.')
 +box('def','Activity 6 উত্তর (পাঠ্যবইয়ের answer key অনুসারে)','The graph shows the changes, and an overall decline, in the share price of Outokumpu in a five-year period from January 2006 through December 2010. At the beginning the price was EUR 13 per share. After several fluctuations it rose suddenly in late 2006 from EUR 21 to EUR 31. This higher price did not last long, however, and it fell before rising strongly again in 2008. From mid-2008 there was a sharp downward trend through the end of the year, when it fell to the lowest point in this period at just over EUR 7. After that it recovered and, despite some fluctuations, reached a peak of EUR 17 in early 2010. Until late 2010 the trend was downward again, ending the year at just over EUR 12. Overall the company lost around EUR 1 per share.')
 +box('def','Activity 8 উত্তর (সংক্ষেপে, answer key অনুসারে)','Nokia had the largest market share in both years (about one-third in 2005), which increased by about 2.5% in 2006. Motorola was second with over 17% in 2005, rising by almost 4%. Samsung stayed third, but its share fell. Sony Ericsson and LG each had over 6% in 2005; in 2006 Sony Ericsson gained about 1% while LG lost share. BenQ Mobile had the lowest share.'),[('pie chart','বৃত্তচিত্র',''),('table','সারণি','')]),
]
mcq=[
 M('To talk about data for “since 1950”, we use the —',['simple past','present perfect','simple future','past perfect'],1),
 M('For predicted data we often say —',['is expected to','was','had been','did'],0),
 M('Which word shows a small difference?',['significantly','far','slightly','much'],2),
 M('“The price reached a peak” means it reached its —',['lowest point','highest point','average','starting point'],1),
 M('“Fluctuate” means —',['remain stable','rise and fall','fall sharply','rise steadily'],1),
]
sa=[
 ('Which tenses are used to describe graphs?','Simple past for finished time, present perfect for unfinished time, and future forms (is expected/predicted/likely to) for future or predicted data.'),
 ('What should you ask yourself when you see a bar chart?','What the axes measure, how the information is grouped, what the different shades show, when the data was collected, and which units are used.'),
]
W(21,'Describing Graphs and Charts','Unit 21',Ls,mcq,sa)
