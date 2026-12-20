#!/usr/bin/env python3
"""Хэрэглээ: python3 check_data.py users.csv [хүлээгдэх_мөрийн_тоо]"""
import csv
import re
import sys

EXPECTED_ROWS = 20
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def load(path):
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]  # толгой = 1


def main(path, expected):
    rows = load(path)
    problems = 0

    # 1. мөрийн тоо
    if len(rows) != expected:
        print(f"Мөрийн тоо: {len(rows)} (хүлээгдэж буй {expected})")
        problems += 1

    # 2. хоосон талбар (мөр бүр, багана бүр)
    for n, r in rows:
        for col, val in r.items():
            if col is None:          # илүү багана
                continue
            if val is None or val.strip() == "":
                print(f"Мөр {n}: {col} хоосон")
                problems += 1

    # 3. и-мэйлийн давхардал (том/жижиг үсэг ялгахгүй, хоосныг алгасна)
    first_seen = {}
    for n, r in rows:
        email = (r.get("email") or "").strip().lower()
        if not email:
            continue
        if email in first_seen:
            print(f"Мөр {first_seen[email]}, {n}: {email} давхардсан")
            problems += 1
        else:
            first_seen[email] = n

    # 4. и-мэйлийн формат (ЗӨВХӨН утга байгаа үед; хоосныг 2-т тооцсон)
    for n, r in rows:
        email = (r.get("email") or "").strip()
        if email and not EMAIL_RE.match(email):
            print(f"Мөр {n}: {email} — и-мэйлийн формат буруу")
            problems += 1

    # 5. насны муж: 0 < age < 120 (тоо биш бол ч асуудал)
    for n, r in rows:
        raw = (r.get("age") or "").strip()
        if not raw:                  # хоосныг 2-т тооцсон
            continue
        try:
            age = int(raw)
        except ValueError:
            print(f"Мөр {n}: age={raw} — тоо биш")
            problems += 1
            continue
        if not (0 < age < 120):
            print(f"Мөр {n}: age={age} — мужаас гадуур")
            problems += 1

    print(f"\nАсуудал: {problems}")
    return problems


if __name__ == "__main__":
    exp = int(sys.argv[2]) if len(sys.argv) > 2 else EXPECTED_ROWS
    sys.exit(1 if main(sys.argv[1], exp) else 0)