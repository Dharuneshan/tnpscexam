"""Combined TN Heritage & Indian National Movement Question Bank (325 TNPSC Part-B bilingual questions)."""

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
from _tn_1 import QUESTIONS as TN_PART_1
from _tn_2 import QUESTIONS as TN_PART_2
from _tn_3 import QUESTIONS as TN_PART_3

QUESTIONS = TN_PART_1 + TN_PART_2 + TN_PART_3

validate_bank(QUESTIONS, 325, "TN Heritage & INM")


if __name__ == "__main__":
    assert len(QUESTIONS) == 325
    assert all(q["subject"] == "TN Heritage & INM" for q in QUESTIONS)
    types = Counter(q["type"] for q in QUESTIONS)
    ans = Counter(q["ans"] for q in QUESTIONS)
    print(f"TN Heritage & INM bank validated successfully: {len(QUESTIONS)}/325 questions.")
    print(f"Question types: {dict(types)}")
    print(f"Answer distribution: {dict(ans)}")
