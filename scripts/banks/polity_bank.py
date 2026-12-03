"""Combined Indian Polity Question Bank (300 TNPSC Part-B bilingual questions)."""

from __future__ import annotations
import os
import sys
from collections import Counter

_THIS_DIR = os.path.dirname(os.path.abspath(__file__))
_SCRIPTS_DIR = os.path.abspath(os.path.join(_THIS_DIR, ".."))
for _p in (_SCRIPTS_DIR, _THIS_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import validate_bank
from _pol_1 import POL_PART_1
from _pol_2 import POL_PART_2
from _pol_3 import POL_PART_3

QUESTIONS = POL_PART_1 + POL_PART_2 + POL_PART_3

validate_bank(QUESTIONS, 300, "Indian Polity")


if __name__ == "__main__":
    assert len(QUESTIONS) == 300
    assert all(q["subject"] == "Indian Polity" for q in QUESTIONS)
    types = Counter(q["type"] for q in QUESTIONS)
    ans = Counter(q["ans"] for q in QUESTIONS)
    subtopics = Counter(q["subtopic"] for q in QUESTIONS)
    print(f"Indian Polity bank validated successfully: {len(QUESTIONS)}/300 questions.")
    print(f"Question types: {dict(types)}")
    print(f"Answer distribution: {dict(ans)}")
    print(f"Subtopics ({len(subtopics)}): {dict(subtopics)}")
