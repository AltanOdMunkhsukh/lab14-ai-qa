"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_uniqueness, check_completeness, check_validity,
                         check_consistency, check_accuracy, check_timeliness, k_anonymity)


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def codes(found):
    return [(n, why.split()[0]) for n, why in found]


# U2
def test_u2_same_id_other_person_found():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сүх", email="sukh.d@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_exact_duplicate_is_not_u2():
    assert codes(check_uniqueness(rows_of(row(), row()))) == [(3, "U1")]


# Completeness
def test_c_placeholders_found():
    rows = rows_of(row(email=""), row(room="мэдээлэл байхгvй"), row(ext_phone="0"), row(room=" "))
    assert [n for n, _ in check_completeness(rows)] == [2, 3, 4, 5]


def test_c_empty_optional_is_clean():
    assert check_completeness(rows_of(row(ext_phone="", room=""), row())) == []


# Validity
def test_v_bad_formats_found():
    rows = rows_of(row(email="a@b.edu; c@b.edu"), row(email="a@@b.edu"), row(ext_phone="123"),
                   row(room="30"), row(hire_date="2019/03/15"), row(hire_date="2026-09-02"))
    assert [c for _, c in codes(check_validity(rows))] == ["V2", "V3", "V4", "V5", "V6", "V7"]


def test_v_clean_and_boundary_values_pass():
    rows = rows_of(row(), row(room="321а", hire_date="2026-09-01"), row(email=""))
    assert check_validity(rows) == []


# Consistency
def test_s_latin_space_and_education_found():
    rows = rows_of(row(firstname="Tэмүүлэн"), row(lastname="Бат "), row(education="Магистр "))
    assert [c for _, c in codes(check_consistency(rows))] == ["S1", "S2", "S4"]


def test_s_hyphen_name_is_clean():
    assert check_consistency(rows_of(row(lastname="Бат-Эрдэнэ"), row())) == []


# Accuracy
def test_a_unknown_unit_and_wrong_name_found():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Программ хангамжийн тэнхим"))
    assert [c for _, c in codes(check_accuracy(rows, UNITS))] == ["A1", "A2"]


def test_a_matching_unit_is_clean():
    assert check_accuracy(rows_of(row()), UNITS) == []


# Timeliness
def test_t_before_boundary_is_stale():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_t_boundary_day_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"))) == []


# k-anonymity
def test_k1_unique_combo():
    rows = rows_of(row(), row(), row(job_title="Профессор"))
    assert k_anonymity(rows) == [4]
