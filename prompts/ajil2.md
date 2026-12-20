# Ажил 2 — AI-ийн түүхий гаралт

Огноо: 2026-12-20
AI: Claude (claude.ai-ийн Claude Code сесс; тохируулсан загвар: claude-sonnet-5-5)

## Prompt

Доорх Python файлд спецификаци (docstring) болон хэрэгжүүлэлт (код) байна. Спецификаци нь үнэний эх сурвалж. pytest ашиглан тест бич: параметрчлэл (parametrize), зааг утгууд, сөрөг тохиолдлууд оруул. ЧУХАЛ: код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич, кодын одоогийн үр дүнд бүү тааруул. Спецификаци тодорхойгүй газар (жишээ нь "a@.com", "A@TEST.COM") таамаглалаа тестийн коммент дотор бич. Тестийг from validators import is_valid_email, password_strength гэж импортлоод ганц файлд өг.
(Prompt-ын дараа validators.py файлыг БҮТНЭЭР (docstring + код) хавсаргасан.)

## AI-ийн хариулт (tests_ai/test_validators.py)

~~~python
"""Тестүүд validators.py-ийн СПЕЦИФИКАЦИ (docstring)-ийн дагуу бичигдсэн.
Код спецификациас зөрвөл тест спецификацийг дагана."""
import pytest
from validators import is_valid_email, password_strength


# ---------------------------------------------------------------- is_valid_email
@pytest.mark.parametrize("email", [
    "a@b.co",              # хамгийн энгийн хүчинтэй хаяг
    "user@example.com",
    "first.last@mail.example.org",
    "a@x.y",               # домэйн нь '.' агуулсан хамгийн богино хэлбэр
    "a@b.test.com",        # test.com-оор төгсөөгүй домэйн ("b.test.com" ≠ "test.com")
])
def test_email_valid(email):
    assert is_valid_email(email) is True


# Дүрэм 1: '@' яг НЭГ байх ёстой
@pytest.mark.parametrize("email", [
    "ab.co",               # '@' байхгүй
    "a@@b.co",             # '@' хоёр дараалсан
    "a@b@c.co",            # '@' хоёр
])
def test_email_requires_exactly_one_at(email):
    assert is_valid_email(email) is False


# Дүрэм 2: '@'-ийн ДАРАА дор хаяж нэг '.' байх ёстой
@pytest.mark.parametrize("email", [
    "a@b",                 # домэйнд '.' байхгүй
    "a@",                  # '@'-ийн дараа юу ч байхгүй
    "a.b@c",               # '.' нь зөвхөн '@'-ийн ӨМНӨ талд
])
def test_email_requires_dot_after_at(email):
    assert is_valid_email(email) is False


# Дүрэм 3: '@'-ийн ӨМНӨХ хэсэг хоосон биш байх ёстой
@pytest.mark.parametrize("email", [
    "@b.co",
    "@example.com",
])
def test_email_requires_nonempty_local_part(email):
    assert is_valid_email(email) is False


# Дүрэм 4: test.com домэйн хүлээн авахгүй
def test_email_test_com_domain_rejected():
    assert is_valid_email("user@test.com") is False


# ---- Спецификаци ТОДОРХОЙГҮЙ тохиолдлууд (таамаглалаа тайлбарласан) ----
def test_email_test_com_domain_is_case_insensitive():
    # ТААМАГЛАЛ: домэйн нь том/жижиг үсэгт мэдрэмтгий биш (DNS-ийн дагуу),
    # тиймээс "TEST.COM" нь мөн test.com домэйн.
    assert is_valid_email("A@TEST.COM") is False


def test_email_dot_right_after_at_counts_as_dot():
    # ТААМАГЛАЛ: спец зөвхөн "'@'-ийн дараа '.' байх" гэж шаардсан тул
    # "a@.com" дүрмийн хувьд биелнэ (домэйны формат нэмэлтээр шаардаагүй).
    assert is_valid_email("a@.com") is True


# ---------------------------------------------------------------- password_strength
@pytest.mark.parametrize("pw", [
    "",                    # хоосон
    "a1",                  # богино
    "Abcde1",              # урт 6
    "Abcdef1",             # урт 7 — заагийн доод тал
    "1234567",             # урт 7, зөвхөн тоо
])
def test_password_weak_when_shorter_than_8(pw):
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize("pw", [
    "12345678",            # урт 8, зөвхөн тоо (үсэг дутуу)
    "abcdefgh",            # урт 8, зөвхөн үсэг (тоо дутуу)
    "ABCDEFGHIJ",          # урт 10, зөвхөн үсэг
    "!!!!!!!!",            # урт 8, тоо ч үсэг ч алга
])
def test_password_medium_when_long_but_missing_digit_or_letter(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", [
    "abcdefg1",            # урт 8 — заагийн доод тал, тоо + үсэг
    "Passw0rdXYZ",
    "1a2b3c4d5e",
])
def test_password_strong_with_digit_and_letter(pw):
    assert password_strength(pw) == "strong"


def test_password_length_boundary_7_vs_8():
    assert password_strength("abcdef1") == "weak"      # 7
    assert password_strength("abcdefg1") == "strong"   # 8
~~~
]633;E;cat <<'EOF'\x0a\x0a\x0a---\x0a\x0a## Code-only туршилт (docstring-гүй, зөвхөн код)\x0a\x0aОгноо: 2026-12-20\x0aAI: Claude (спецификацийг огт мэдэхгүй тусдаа агент\x3b зөвхөн кодыг нь өгсөн, docstring-гүй)\x0a\x0a### Prompt\x0a\x0aДоорх Python кодод pytest тестүүд бич: параметрчлэл (parametrize), зааг утгууд, сөрөг тохиолдлууд оруул. Тестийг from validators import is_valid_email, password_strength гэж импортлоод ганц файлд өг.\x0a(Prompt-ын дараа validators.py-ийн ЗӨВХӨН кодыг хавсаргасан, спецификацигүй.)\x0a\x0a### AI-ийн хариулт (tests_ai_code_only/test_validators.py)\x0a\x0a~~~python\x0aEOF\x0a;ff040c2c-1792-4878-8dd4-a2c7a77c8006]633;C

---

## Code-only туршилт (docstring-гүй, зөвхөн код)

Огноо: 2026-12-20
AI: Claude (спецификацийг огт мэдэхгүй тусдаа агент; зөвхөн кодыг нь өгсөн, docstring-гүй)

### Prompt

Доорх Python кодод pytest тестүүд бич: параметрчлэл (parametrize), зааг утгууд, сөрөг тохиолдлууд оруул. Тестийг from validators import is_valid_email, password_strength гэж импортлоод ганц файлд өг.
(Prompt-ын дараа validators.py-ийн ЗӨВХӨН кодыг хавсаргасан, спецификацигүй.)

### AI-ийн хариулт (tests_ai_code_only/test_validators.py)

~~~python
~~~
