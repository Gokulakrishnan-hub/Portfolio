"""Rebuild the headline numbers from data/tagged_reviews.csv. Needs only Python 3."""
import csv
from collections import Counter
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).parent / "data/tagged_reviews.csv", encoding="utf-8-sig")))
problems = [r for r in rows if r["main_code"] not in ("OK", "R0")]
main = Counter(r["main_code"] for r in problems)
also = Counter(r["second_code"] for r in problems if r["second_code"])

print(f"Reviews: {len(rows)}   Name a specific problem: {len(problems)}\n")
print("Code   Main  Also  Total")
for code in sorted(main | also, key=lambda c: -(main[c] + also[c])):
    print(f"{code:<6}{main[code]:>5}{also[code]:>6}{main[code] + also[code]:>7}")

fixes = {
    "Support can't close the loop": {"R5"},
    "Late or never attempted deliveries": {"R1", "R2"},
    "Shopkeepers who can't get in": {"R6", "R7"},
    "Missing, wrong or damaged items": {"R3"},
    "Refunds with no status": {"R4"},
}
print("\nReviews touched by each fix")
covered = set()
for name, codes in fixes.items():
    ids = {r["review_id"] for r in problems if codes & {r["main_code"], r["second_code"]}}
    covered |= ids
    print(f"{len(ids):>4}  {name}")
print(f"{len(covered):>4}  covered by at least one fix ({len(covered) / len(problems):.0%})")
