"""TNPSC Group II / IV General Studies - Geography Question Bank (200 Questions)."""

import sys
from pathlib import Path

_THIS_DIR = str(Path(__file__).resolve().parent)
_SCRIPTS_DIR = str(Path(__file__).resolve().parent.parent)
for _p in (_THIS_DIR, _SCRIPTS_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import validate_bank
from _geo_1 import QUESTIONS_1
from _geo_2 import QUESTIONS_2

QUESTIONS = QUESTIONS_1 + QUESTIONS_2

if __name__ == "__main__":
    validate_bank(QUESTIONS, 200, "Geography")
    from collections import Counter

    types = Counter(q["type"] for q in QUESTIONS)
    ans = Counter(q["ans"] for q in QUESTIONS)
    print(f"PASS: Validated {len(QUESTIONS)} Geography questions with 0 duplicates.")
    print("Question types:", dict(types))
    print("Answer distribution:", dict(ans))
