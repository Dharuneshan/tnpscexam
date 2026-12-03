"""Combined General Science question bank (300 Qs: Physics 100, Chemistry 100, Biology 100)."""

from __future__ import annotations
import sys
from collections import Counter
from pathlib import Path

_BANKS_DIR = Path(__file__).resolve().parent
_SCRIPTS_DIR = _BANKS_DIR.parent
for _p in (str(_SCRIPTS_DIR), str(_BANKS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import validate_bank
from _sci_phy import PHYSICS_QUESTIONS
from _sci_chem import CHEMISTRY_QUESTIONS
from _sci_bio import BIOLOGY_QUESTIONS

QUESTIONS: list[dict] = [
    *PHYSICS_QUESTIONS,
    *CHEMISTRY_QUESTIONS,
    *BIOLOGY_QUESTIONS,
]

validate_bank(QUESTIONS, 300, "General Science")

if __name__ == "__main__":
    type_counts = Counter(q["type"] for q in QUESTIONS)
    ans_counts = Counter(q["ans"] for q in QUESTIONS)
    subj_counts = Counter(q["subject"] for q in QUESTIONS)
    print(f"Validated {len(QUESTIONS)}/300 General Science questions with 0 duplicates/errors.")
    print("Subject:", dict(subj_counts))
    print("Types:", dict(type_counts))
    print("Answers:", dict(sorted(ans_counts.items())))
