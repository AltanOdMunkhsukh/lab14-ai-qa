import pytest

from validators import is_valid_email, password_strength


# ---------------------------------------------------------------------------
# is_valid_email
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b",
        "first.last@company.org",
        "user+tag@example.co.uk",
        "@",                      # зөвхөн "@" агуулсан (одоогийн хэрэгжилтээр хүчинтэй)
        "user@",                  # домэйнгүй ч "@" байгаа
        "@example.com",           # локал хэсэггүй ч "@" байгаа
        "user@test.org",          # test.com биш домэйн
        "user@mytest.com",        # "@test.com" -ээр төгсөөгүй
        "user@test.com.au",       # "@test.com"-оор төгсөөгүй
    ],
)
def test_is_valid_email_accepts(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "plainaddress",
        "user.example.com",
        "",                       # хоосон мөр (зааг утга)
        " ",                      # зөвхөн хоосон зай
        "user#example.com",       # буруу тусгаарлагч
    ],
)
def test_is_valid_email_rejects_missing_at(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize(
    "email",
    [
        "user@test.com",
        "a@test.com",
        "first.last@test.com",
        "@test.com",              # зөвхөн хориглосон домэйн
        "USER@test.com",          # локал хэсгийн том жижиг үсэг хамаарахгүй
    ],
)
def test_is_valid_email_rejects_blocked_domain(email):
    assert is_valid_email(email) is False


def test_is_valid_email_blocked_domain_is_case_sensitive():
    # Одоогийн хэрэгжилт домэйныг том жижиг үсгээр ялгадаг
    assert is_valid_email("user@TEST.COM") is True


def test_is_valid_email_blocked_domain_with_trailing_space_not_blocked():
    # endswith("@test.com") биелэхгүй тул хүчинтэй гэж тооцогдоно
    assert is_valid_email("user@test.com ") is True


def test_is_valid_email_returns_bool():
    assert isinstance(is_valid_email("user@example.com"), bool)
    assert isinstance(is_valid_email("nope"), bool)
    assert isinstance(is_valid_email("user@test.com"), bool)


@pytest.mark.parametrize("bad_input", [None, 123, 4.5, ["a@b.com"]])
def test_is_valid_email_non_string_raises(bad_input):
    # "@" in <non-iterable/non-str> нь TypeError өгнө;
    # жагсаалтын хувьд "@" жагсаалтад байхгүй тул False буцаахгүй, өөр замаар шалгана
    if isinstance(bad_input, list):
        assert is_valid_email(bad_input) is False
    else:
        with pytest.raises(TypeError):
            is_valid_email(bad_input)


# ---------------------------------------------------------------------------
# password_strength
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "pw",
    [
        "",                       # хоосон
        "a",
        "1",
        "abc123",
        "abcdefg",                # 7 тэмдэгт, зөвхөн үсэг
        "1234567",                # 7 тэмдэгт, зөвхөн тоо
        "abc1234",                # 7 тэмдэгт, үсэг+тоо (зааг: 8-аас богино)
        "!@#$%^&",                # 7 тэмдэгт тусгай тэмдэгт
    ],
)
def test_password_strength_weak_when_shorter_than_8(pw):
    assert len(pw) < 8
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefgh",               # яг 8, зөвхөн үсэг
        "ABCDEFGH",               # яг 8, зөвхөн том үсэг
        "12345678",               # яг 8, зөвхөн тоо
        "abcdefghijklmnop",       # урт, зөвхөн үсэг
        "1234567890123456",       # урт, зөвхөн тоо
        "!@#$%^&*",               # 8 тусгай тэмдэгт (үсэг ч тоо ч биш)
        "!@#$%^&*()_+",           # урт, зөвхөн тусгай тэмдэгт
        "        ",               # 8 хоосон зай
    ],
)
def test_password_strength_medium(pw):
    assert len(pw) >= 8
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize(
    "pw",
    [
        "abcdefg1",               # яг 8, үсэг+тоо
        "1bcdefgh",
        "Passw0rd",
        "a1234567",
        "1234567a",
        "abcd1234efgh5678",       # урт
        "Abc123!@#",              # тусгай тэмдэгттэй
        "пароль12",               # кирилл үсэг + тоо (isalpha() үнэн)
    ],
)
def test_password_strength_strong(pw):
    assert len(pw) >= 8
    assert password_strength(pw) == "strong"


@pytest.mark.parametrize(
    "pw, expected",
    [
        ("a" * 7, "weak"),             # 7 -> weak
        ("a" * 8, "medium"),           # 8 -> medium
        ("a" * 7 + "1", "strong"),     # 8 -> strong
        ("a" * 6 + "1", "weak"),       # 7 -> weak (тоотой ч гэсэн)
        ("1" * 7, "weak"),
        ("1" * 8, "medium"),
    ],
)
def test_password_strength_length_boundary(pw, expected):
    assert password_strength(pw) == expected


def test_password_strength_whitespace_counts_toward_length():
    # 4 үсэг + 4 хоосон зай = 8 тэмдэгт, тоо байхгүй
    assert password_strength("abcd    ") == "medium"
    # үсэг + тоо + хоосон зай = 8 тэмдэгт
    assert password_strength("ab 1 2 3") == "strong"


def test_password_strength_unicode_digits():
    # Араб-Энэтхэг тоо isdigit() үнэн байдаг
    assert password_strength("abcdefg٣") == "strong"


def test_password_strength_returns_known_values():
    for pw in ["", "abcdefgh", "abcdefg1"]:
        assert password_strength(pw) in {"weak", "medium", "strong"}


@pytest.mark.parametrize("bad_input", [None, 12345678, 3.14])
def test_password_strength_non_sized_input_raises(bad_input):
    with pytest.raises(TypeError):
        password_strength(bad_input)
