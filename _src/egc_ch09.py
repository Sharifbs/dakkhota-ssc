from egc_common import *
exec(open('/home/claude/egc/parts/u9a.py').read()); exec(open('/home/claude/egc/parts/u9b.py').read())
Ls=LA+LB
mcq=[
 M('A clause must have —',['a subject only','a verb only','a subject and a predicate','a conjunction'],2),
 M('“The movie that you recommended was good.” The underlined clause is a/an —',['noun clause','adjective clause','adverb clause','principal clause'],1),
 M('“May you live long!” is a/an — sentence.',['assertive','imperative','optative','exclamatory'],2),
 M('“While we walked along the beach, it started raining.” is a — sentence.',['simple','compound','complex','compound-complex'],2),
 M('Nobody came, ___?',['did he','didn’t they','did they','didn’t he'],2),
 M('He hardly works, ___?',['doesn’t he','does he','is he','isn’t he'],1),
 M('Let’s go out, ___?',['will you','shall we','don’t we','won’t we'],1),
 M('I am right, ___?',['am I not','aren’t I','isn’t it','am not I'],1),
 M('Run fast ___ you should miss the train.',['so that','lest','unless','if'],1),
 M('He came to school ___ his illness.',['despite of','in spite of','although','because'],1),
 M('___ is your name? — My name is Rafi.',['Who','What','Which','Whose'],1),
 M('Which punctuation mark is used in “father-in-law”?',['dash','hyphen','comma','colon'],1),
]
sa=[
 ('What is the difference between an independent and a subordinate clause?','An independent clause expresses a complete thought and can stand alone as a sentence; a subordinate clause has a subject and predicate but cannot stand alone because its meaning is incomplete.'),
 ('Name the five kinds of sentences according to meaning.','Assertive, interrogative, imperative, optative and exclamatory.'),
 ('What is a compound sentence? Give an example.','A sentence with two or more independent clauses joined by connectors like and, but, or: I wanted to go to the concert, but I didn’t get a ticket.'),
 ('Write the rules for tag questions with “nobody” and “nothing”.','Both are negative, so the tag is affirmative; with nobody the tag pronoun is “they” (Nobody came, did they?) and with nothing it is “it” (Nothing was easy, was it?).'),
 ('When do we use a semicolon?','To show a pause longer than a comma, especially between two independent clauses or before words like however, therefore, yet: He worked hard; yet he failed.'),
]
W(9,'Sentences','Unit 9',Ls,mcq,sa)
