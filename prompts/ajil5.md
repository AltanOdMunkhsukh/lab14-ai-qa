# Ажил 5б: AI-тай дүрмийн харьцуулалт

Оролт: DATA_DICTIONARY.md + staff.csv-ийн эхний 10 мөр (`head -n 11 staff.csv`). Бүх утга зохиомол.

Prompt (хоёр AI-д ижил):

~~~
Доорх нь ажилтны жагсаалтын өгөгдлийн толь (спецификаци) болон датасетийн эхний 10 мөр. Бүх утга зохиомол. Энэ датасетэд зориулсан өгөгдлийн чанарын шалгах дүрмүүдийн жагсаалт гарга. Дүрэм бүрд: код, дүрэм, аль багана, ISO/IEC 25012-ийн аль хэмжүүр (Uniqueness, Completeness, Validity, Consistency, Accuracy, Timeliness).
~~~

## ChatGPT (GPT-6), 2026-12-20 — 27 дүрэм

| Код | Дүрэм | Багана | Хэмжүүр |
|---|---|---|---|
| DQ01 | staff_id хоосон, -, 0, мэдээлэл байхгүй зэрэг орлуулагч утгагүй байна | staff_id | Completeness |
| DQ02 | staff_id нь S + яг 5 оронтой тоо | staff_id | Validity |
| DQ03 | staff_id давхардсан бол өөр хүний мэдээлэлтэй доод мөр зөрчил | staff_id, lastname, firstname | Uniqueness |
| DQ04 | lastname хоосон/орлуулагч утгагүй | lastname | Completeness |
| DQ05 | lastname зөвхөн кирилл + зураас, илүү зайгүй | lastname | Validity |
| DQ06 | firstname хоосон/орлуулагч утгагүй | firstname | Completeness |
| DQ07 | firstname зөвхөн кирилл + зураас, илүү зайгүй | firstname | Validity |
| DQ08 | unit_id хоосон/орлуулагч утгагүй | unit_id | Completeness |
| DQ09 | unit_id units.csv-д бүртгэлтэй | unit_id | Accuracy |
| DQ10 | unit_name хоосон/орлуулагч утгагүй | unit_name | Completeness |
| DQ11 | unit_name нь units.csv дахь нэртэй яг таарна | unit_id, unit_name | Accuracy |
| DQ12 | job_title хоосон/орлуулагч утгагүй | job_title | Completeness |
| DQ13 | job_title 11 албан тушаалын нэг | job_title | Validity |
| DQ14 | education хоосон/орлуулагч утгагүй | education | Completeness |
| DQ15 | education зөвхөн Бакалавр, Магистр, Доктор | education | Validity |
| DQ16 | email хоосон/орлуулагч утгагүй | email | Completeness |
| DQ17 | Нэг нүдэнд яг нэг имэйл | email | Validity |
| DQ18 | локал@домэйн.tld хэлбэр | email | Validity |
| DQ19 | ext_phone утгатай үед яг 4 орон | ext_phone | Validity |
| DQ20 | room утгатай үед 3 орон + нэг кирилл жижиг үсэг байж болно | room | Validity |
| DQ21 | hire_date хоосон/орлуулагч утгагүй | hire_date | Completeness |
| DQ22 | hire_date YYYY-MM-DD, бодит огноо | hire_date | Validity |
| DQ23 | hire_date 2026-09-01-ээс хойшгүй | hire_date | Validity |
| DQ24 | updated_at хоосон/орлуулагч утгагүй | updated_at | Completeness |
| DQ25 | updated_at YYYY-MM-DD, бодит огноо | updated_at | Validity |
| DQ26 | updated_at < 2024-09-01 бол хуучирсан | updated_at | Timeliness |
| DQ27 | Бүх багана өмнөх мөртэй ижил бол доод мөр хуулбар | Бүх багана | Uniqueness |

Тодруулах асуултууд (GPT-6): ижил staff_id, ижил нэр, бусад нь өөр бол давхардал уу; email-ийн зөвшөөрсөн домэйн бий юу; updated_at нь as-of-оос хойш байж болох уу; ext_phone, room орлуулагч утга агуулж болох уу.
Анхаарах зүйл (GPT-6): «ext_phone, room нь заавал биш тул хоосон байх нь зөрчил биш».

## Gemini, 2026-12-20 — 17 дүрэм

| Код | Дүрэм | Багана | Хэмжүүр |
|---|---|---|---|
| DQ-U01 | Бүх баганаар өмнөх мөртэй давхцвал доод мөр зөрчил | Бүх багана | Uniqueness |
| DQ-U02 | Ижил staff_id өөр овог/нэртэй хүнд бол доод мөр зөрчил | staff_id | Uniqueness |
| DQ-C01 | Заавал талбар хоосон, зөвхөн зай, -, 0, мэдээлэл байхгүй (буруу бичлэгтэй ч) | 10 заавал талбар | Completeness |
| DQ-C02 | Заавал биш талбарт орлуулагч утга (хоосон нь зөрчил биш) | ext_phone, room | Completeness |
| DQ-V01 | staff_id ^S\d{5}$ | staff_id | Validity |
| DQ-V02 | job_title 11 албан тушаалын нэг | job_title | Validity |
| DQ-V03 | education яг Бакалавр, Магистр, Доктор | education | Validity |
| DQ-V04 | email нэг нүдэнд яг нэг, локал@домэйн.tld | email | Validity |
| DQ-V05 | ext_phone ^\d{4}$ | ext_phone | Validity |
| DQ-V06 | room ^\d{3}[а-яөүё]?$ | room | Validity |
| DQ-V07 | hire_date YYYY-MM-DD, бодит, as-of-оос хойш биш | hire_date | Validity |
| DQ-V08 | updated_at YYYY-MM-DD, бодит огноо | updated_at | Validity |
| DQ-S01 | lastname, firstname зөвхөн кирилл + -, илүү зайгүй | lastname, firstname | Consistency |
| DQ-S02 | education, job_title-д ижил утгыг өөр бичлэг/хэв/синонимоор хольж бичээгүй | job_title, education | Consistency |
| DQ-A01 | unit_id units.csv-д байна | unit_id | Accuracy |
| DQ-A02 | unit_name нь units.csv-ийн нэртэй яг таарна | unit_name | Accuracy |
| DQ-T01 | updated_at < 2024-09-01 бол хуучирсан | updated_at | Timeliness |

Тодруулах асуултууд (Gemini): ижил хүний давхар мөр (ижил ID) яах вэ; updated_at < hire_date зөрчил үү; email-д кирилл/тодорхой домэйн; room-д ө/ү/ё орох уу; units.csv-д давхардал/хоосон мөр бий юү.
