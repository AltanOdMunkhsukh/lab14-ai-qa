# Ажил 4: Synthetic өгөгдөл

## v1 — ChatGPT (GPT-6), 2026-12-20

Prompt:

~~~
20 мөр зохиомол хэрэглэгчийн өгөгдлийг CSV форматаар үүсгэ. Баганууд: name,email,age,country,role. PII агуулаагүй, бодит мэт боловч бүрэн зохиомол байх ёстой. Зөвхөн CSV-г буцаа.
~~~

Хариулт: users-v1.csv (users.csv-ийн анхны хувилбар). Шалгалт: results/check-v1.txt

## v1 (харьцуулалт) — Gemini, 2026-12-20

Ижил prompt. Хариулт:

~~~
name,email,age,country,role
Bat-Erdene Bold,bat.erdene.bold@example.com,29,Mongolia,Software Engineer
Saranjargal Ganbaatar,saran.ganbaatar@example.org,34,Mongolia,Product Manager
Temuulen Munkh,temuulen.m@example.net,25,Mongolia,UX Designer
Anujin Enkhtaivan,anujin.e@example.com,31,Mongolia,Data Analyst
Khuslen Bayar,khuslen.bayar@example.org,27,Mongolia,QA Engineer
Liam O'Connor,liam.oconnor@example.net,38,Ireland,DevOps Engineer
Sofia Martinez,sofia.martinez@example.com,30,Spain,Marketing Specialist
Kenji Takahashi,kenji.takahashi@example.org,42,Japan,Solutions Architect
Amara Okafor,amara.okafor@example.net,28,Nigeria,Frontend Developer
Elena Popescu,elena.popescu@example.com,35,Romania,Project Manager
Lucas Lindqvist,lucas.lindqvist@example.org,33,Sweden,Backend Developer
Priya Nair,priya.nair@example.net,26,India,Business Analyst
Mateo Silva,mateo.silva@example.com,40,Brazil,Engineering Manager
Hanna Kowalska,hanna.kowalska@example.org,29,Poland,Content Strategist
Omar Al-Mansoor,omar.almansoor@example.net,36,Jordan,Security Engineer
Chloe Tremblay,chloe.tremblay@example.com,24,Canada,Junior Developer
Noah Van Der Berg,noah.vanderberg@example.org,32,Netherlands,Sales Manager
Mei-Ling Chen,meiling.chen@example.net,31,Taiwan,Research Scientist
David Kim,david.kim@example.com,37,South Korea,Database Administrator
Zara Petrov,zara.petrov@example.org,28,Bulgaria,HR Coordinator
~~~

## v2 — ChatGPT (GPT-6), 2026-12-20

v1-ийн сул тал: бүх нэр англи боловч улс нь өөр өөр, нас зөвхөн 21–36, role нь албан тушаал (системийн эрх биш).

Prompt:

~~~
20 мөр зохиомол хэрэглэгчийн өгөгдлийг CSV форматаар үүсгэ. Баганууд: name,email,age,country,role. Шаардлага: (1) PII агуулахгүй, бүрэн зохиомол; (2) email бүр давтагдашгүй, зөвхөн example.com домэйнтэй, нэртэй таарсан; (3) age нь 18–75 хооронд бүхэл тоо, жигд тархсан (залуу, дунд, ахмад насны хүмүүс бүгд орсон); (4) name нь country-тэйгээ тохирсон нэр байх, дор хаяж 5 мөр Mongolia; (5) role нь зөвхөн admin, editor, viewer гэсэн 3 утгын нэг; (6) хоосон талбар байхгүй. Зөвхөн CSV-г буцаа, тайлбар бүү бич.
~~~

Хариулт: users.csv (одоогийн хувилбар). Шалгалт: results/check-v2.txt
