#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ туслах
REQUIRED = ("staff_id", "lastname", "firstname", "unit_id", "unit_name",
            "job_title", "education", "email", "hire_date", "updated_at")
OPTIONAL = ("ext_phone", "room")
JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш",
              "Мэргэжилтэн", "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч",
              "Инженер", "Менежер"}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
STALE_BEFORE = date(2024, 9, 1)


def is_placeholder(v):
    """Хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй' (v/ү алдаатай ч)."""
    t = v.strip().lower().replace("v", "ү")
    return t in ("", "-", "0", "мэдээлэл байхгүй")


def parse_date(v):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        return None
    try:
        return date.fromisoformat(v)
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    owner = {}
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
        person = (r["lastname"], r["firstname"])
        sid = r["staff_id"]
        if sid in owner and owner[sid] != person:
            found.append((n, f"U2 {sid} өөр хүнд давхар олгогдсон"))
        owner.setdefault(sid, person)
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, r in rows:
        for f in REQUIRED:
            if is_placeholder(r[f]):
                found.append((n, f"C1 {f} заавал талбар хоосон"))
        for f in OPTIONAL:
            if r[f] != "" and is_placeholder(r[f]):
                found.append((n, f"C2 {f} орлуулагч утга {r[f]!r}"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, r in rows:
        v = r["staff_id"]
        if not is_placeholder(v) and not re.fullmatch(r"S\d{5}", v):
            found.append((n, f"V1 staff_id формат {v!r}"))
        v = r["email"]
        if not is_placeholder(v):
            if v.count("@") > 1 and re.search(r"[,; ]", v.strip()):
                found.append((n, f"V2 нэг нүдэнд олон email {v!r}"))
            elif not re.fullmatch(r"[^@\s,;]+@[^@\s,;.]+(\.[^@\s,;.]+)+", v):
                found.append((n, f"V3 email формат {v!r}"))
        v = r["ext_phone"]
        if not is_placeholder(v) and not re.fullmatch(r"\d{4}", v):
            found.append((n, f"V4 ext_phone формат {v!r}"))
        v = r["room"]
        if not is_placeholder(v) and not re.fullmatch(r"\d{3}[а-яөү]?", v):
            found.append((n, f"V5 room формат {v!r}"))
        for f in ("hire_date", "updated_at"):
            v = r[f]
            if not is_placeholder(v) and parse_date(v) is None:
                found.append((n, f"V6 {f} огноо биш/формат {v!r}"))
        d = parse_date(r["hire_date"])
        if d and d > AS_OF:
            found.append((n, f"V7 hire_date ирээдүйд {r['hire_date']}"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, r in rows:
        for f in ("lastname", "firstname"):
            v = r[f]
            if is_placeholder(v):
                continue
            if re.search(r"[A-Za-z]", v):
                found.append((n, f"S1 {f} латин үсэг холилдсон {v!r}"))
            if v != v.strip() or "  " in v:
                found.append((n, f"S2 {f} илүү зай {v!r}"))
        v = r["job_title"]
        if not is_placeholder(v) and v not in JOB_TITLES:
            found.append((n, f"S3 job_title жагсаалтаас гадуур {v!r}"))
        v = r["education"]
        if not is_placeholder(v) and v not in EDUCATION:
            found.append((n, f"S4 education жагсаалтаас гадуур {v!r}"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад алга {uid!r}"))
        elif r["unit_name"] != units[uid]:
            found.append((n, f"A2 {uid} нэр таарахгүй {r['unit_name']!r}"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"])
        if d and d < STALE_BEFORE:
            found.append((n, f"T1 updated_at хуучирсан {r['updated_at']}"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    c = Counter(tuple(r[q] for q in qi) for _, r in rows)
    return [n for n, r in rows if c[tuple(r[q] for q in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
