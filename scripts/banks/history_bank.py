"""Combined History & Culture of India question bank (300 Qs) for TNPSC Part-B."""

from __future__ import annotations
import sys
from pathlib import Path

_BANKS_DIR = Path(__file__).resolve().parent
_SCRIPTS_DIR = _BANKS_DIR.parent
for _p in (str(_SCRIPTS_DIR), str(_BANKS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from schema import validate_bank
from _his_anc import QUESTIONS as ANCIENT_QUESTIONS
from _his_med import QUESTIONS as MEDIEVAL_QUESTIONS
from _his_mod import QUESTIONS as MODERN_HERITAGE_QUESTIONS

QUESTIONS = ANCIENT_QUESTIONS + MEDIEVAL_QUESTIONS + MODERN_HERITAGE_QUESTIONS

if __name__ == "__main__":
    validate_bank(QUESTIONS, 300, "History & Culture")
    from collections import Counter

    print(f"Validated {len(QUESTIONS)}/300 History & Culture questions successfully.")
    print("Types:", dict(Counter(q["type"] for q in QUESTIONS)))
    print("Answers:", dict(Counter(q["ans"] for q in QUESTIONS)))
    print("Subtopics:", dict(Counter(q["subtopic"] for q in QUESTIONS)))
