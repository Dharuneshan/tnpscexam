"""Combined 200-question TNPSC Part-B General Studies bank: Current Affairs & Schemes."""

from __future__ import annotations
import sys
from pathlib import Path
from typing import Any

_BANKS_DIR = str(Path(__file__).resolve().parent)
_SCRIPTS_DIR = str(Path(__file__).resolve().parent.parent)
for _p in (_BANKS_DIR, _SCRIPTS_DIR):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import mcq, match_q, ar_q, stmt_q, validate_bank

try:
    from ._cur_1 import QUESTIONS as _Q1
    from ._cur_2 import QUESTIONS as _Q2
except ImportError:
    from _cur_1 import QUESTIONS as _Q1
    from _cur_2 import QUESTIONS as _Q2

QUESTIONS: list[dict[str, Any]] = [*_Q1, *_Q2]

__all__ = ["QUESTIONS", "mcq", "match_q", "ar_q", "stmt_q", "validate_bank"]


if __name__ == "__main__":
    from collections import Counter

    validate_bank(QUESTIONS, 200, "Current Affairs & Schemes")
    ans_counts = Counter(q["ans"] for q in QUESTIONS)
    type_counts = Counter(q["type"] for q in QUESTIONS)
    sub_counts = Counter(q["subject"] for q in QUESTIONS)
    print(f"Validated {len(QUESTIONS)}/200 questions for 'Current Affairs & Schemes'.")
    print("Subjects:", dict(sub_counts))
    print("Types:", dict(type_counts))
    print("Answers:", dict(ans_counts))
