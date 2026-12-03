"""Combined Indian Economy Question Bank (250 bilingual TNPSC Part-B MCQs)."""

from pathlib import Path
import sys

_BANKS_DIR = str(Path(__file__).resolve().parent)
_SCRIPTS_DIR = str(Path(__file__).resolve().parent.parent)
for _p in (_BANKS_DIR, _SCRIPTS_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import validate_bank
from _eco_1 import QUESTIONS_1
from _eco_2 import QUESTIONS_2

QUESTIONS = QUESTIONS_1 + QUESTIONS_2

validate_bank(QUESTIONS, 250, "Indian Economy")

if __name__ == "__main__":
    from collections import Counter

    print(f"Indian Economy bank validated: {len(QUESTIONS)}/250 questions passed.")
    print("Type distribution:", dict(Counter(q["type"] for q in QUESTIONS)))
    print("Answer distribution:", dict(Counter(q["ans"] for q in QUESTIONS)))
    print("Subtopic distribution:", dict(Counter(q["subtopic"] for q in QUESTIONS)))
