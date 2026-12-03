"""Compile all 7 General Studies banks (1,875 Qs) and 25 Aptitude sets (625 Qs)
into 25 unique, zero-repeat, validated bilingual Part-B exam papers (2,500 Qs total).
Outputs data/papers-index.js and data/paper-01.js .. data/paper-25.js.
"""

from __future__ import annotations
import json
import os
import random
import re
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "banks"))

from schema import validate_bank  # noqa: E402
from aptitude_gen import build_aptitude_sets  # noqa: E402
import science_bank  # noqa: E402
import geography_bank  # noqa: E402
import history_bank  # noqa: E402
import polity_bank  # noqa: E402
import economy_bank  # noqa: E402
import tn_inm_bank  # noqa: E402
import current_bank  # noqa: E402


GS_QUOTA = [
    ("General Science", science_bank.QUESTIONS, 12, 300),
    ("Geography", geography_bank.QUESTIONS, 8, 200),
    ("History & Culture", history_bank.QUESTIONS, 12, 300),
    ("Indian Polity", polity_bank.QUESTIONS, 12, 300),
    ("Indian Economy", economy_bank.QUESTIONS, 10, 250),
    ("TN Heritage & INM", tn_inm_bank.QUESTIONS, 13, 325),
    ("Current Affairs & Schemes", current_bank.QUESTIONS, 8, 200),
]

PAPER_THEMES = [
    ("Model Paper 01 – CCSE4GT Pattern", "மாதிரித் தேர்வு 01 – குரூப் 4 & 2 தரம்"),
    ("Model Paper 02 – CCSE4GT Pattern", "மாதிரித் தேர்வு 02 – குரூப் 4 & 2 தரம்"),
    ("Model Paper 03 – CCSE4GT Pattern", "மாதிரித் தேர்வு 03 – குரூப் 4 & 2 தரம்"),
    ("Model Paper 04 – CCSE4GT Pattern", "மாதிரித் தேர்வு 04 – குரூப் 4 & 2 தரம்"),
    ("Model Paper 05 – CCSE4GT Pattern", "மாதிரித் தேர்வு 05 – குரூப் 4 & 2 தரம்"),
    ("Model Paper 06 – Intermediate GS & Aptitude", "மாதிரித் தேர்வு 06 – இடைநிலைத் தரம்"),
    ("Model Paper 07 – Intermediate GS & Aptitude", "மாதிரித் தேர்வு 07 – இடைநிலைத் தரம்"),
    ("Model Paper 08 – Intermediate GS & Aptitude", "மாதிரித் தேர்வு 08 – இடைநிலைத் தரம்"),
    ("Model Paper 09 – Intermediate GS & Aptitude", "மாதிரித் தேர்வு 09 – இடைநிலைத் தரம்"),
    ("Model Paper 10 – Intermediate GS & Aptitude", "மாதிரித் தேர்வு 10 – இடைநிலைத் தரம்"),
    ("Model Paper 11 – Standard TNPSC Part-B", "மாதிரித் தேர்வு 11 – பொது அறிவு & திறனறிவு"),
    ("Model Paper 12 – Standard TNPSC Part-B", "மாதிரித் தேர்வு 12 – பொது அறிவு & திறனறிவு"),
    ("Model Paper 13 – Standard TNPSC Part-B", "மாதிரித் தேர்வு 13 – பொது அறிவு & திறனறிவு"),
    ("Model Paper 14 – Standard TNPSC Part-B", "மாதிரித் தேர்வு 14 – பொது அறிவு & திறனறிவு"),
    ("Model Paper 15 – Standard TNPSC Part-B", "மாதிரித் தேர்வு 15 – பொது அறிவு & திறனறிவு"),
    ("Model Paper 16 – Advanced Analytical Set", "மாதிரித் தேர்வு 16 – உயர் சிந்தனைத் தரம்"),
    ("Model Paper 17 – Advanced Analytical Set", "மாதிரித் தேர்வு 17 – உயர் சிந்தனைத் தரம்"),
    ("Model Paper 18 – Advanced Analytical Set", "மாதிரித் தேர்வு 18 – உயர் சிந்தனைத் தரம்"),
    ("Model Paper 19 – Advanced Analytical Set", "மாதிரித் தேர்வு 19 – உயர் சிந்தனைத் தரம்"),
    ("Model Paper 20 – Advanced Analytical Set", "மாதிரித் தேர்வு 20 – உயர் சிந்தனைத் தரம்"),
    ("Model Paper 21 – Grand Revision Set", "மாதிரித் தேர்வு 21 – முழுத் திருப்புதல்"),
    ("Model Paper 22 – Grand Revision Set", "மாதிரித் தேர்வு 22 – முழுத் திருப்புதல்"),
    ("Model Paper 23 – Grand Revision Set", "மாதிரித் தேர்வு 23 – முழுத் திருப்புதல்"),
    ("Model Paper 24 – Grand Revision Set", "மாதிரித் தேர்வு 24 – முழுத் திருப்புதல்"),
    ("Model Paper 25 – Grand Revision Set", "மாதிரித் தேர்வு 25 – முழுத் திருப்புதல்"),
]


def main() -> None:
    num_papers = 25
    data_dir = ROOT / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # 1. Validate each GS bank and shuffle deterministically inside each bank
    shuffled_gs: dict[str, list[dict[str, Any]]] = {}
    all_questions: list[dict[str, Any]] = []

    for idx, (subj, bank, per_paper, total_expected) in enumerate(GS_QUOTA):
        validate_bank(bank, total_expected, subj)
        items = list(bank)
        rng = random.Random(4200 + idx)
        rng.shuffle(items)
        shuffled_gs[subj] = items
        all_questions.extend(items)

    # 2. Generate and validate Aptitude sets
    apt_sets = build_aptitude_sets(num_papers)
    for s in apt_sets:
        all_questions.extend(s)

    # 3. Global cross-subject uniqueness validation across all 2,500 questions!
    validate_bank(all_questions, num_papers * 100, "ALL 25 PAPERS GLOBAL")

    # 4. Assemble 25 papers of 100 questions each
    papers_index = []
    for p_idx in range(num_papers):
        paper_num = p_idx + 1
        paper_id = f"paper-{paper_num:02d}"
        gs_questions: list[dict[str, Any]] = []
        subject_counts: dict[str, int] = {}

        for subj, _, per_paper, _ in GS_QUOTA:
            slice_qs = shuffled_gs[subj][p_idx * per_paper : (p_idx + 1) * per_paper]
            gs_questions.extend(slice_qs)
            subject_counts[subj] = per_paper

        # Interleave GS questions deterministically so subjects are naturally mixed
        rng_p = random.Random(9000 + p_idx)
        rng_p.shuffle(gs_questions)

        apt_questions = list(apt_sets[p_idx])
        subject_counts["Aptitude & Mental Ability"] = len(apt_questions)

        combined = gs_questions + apt_questions
        assert len(combined) == 100

        # Assign Part-B question numbers 101..200 and unique IDs
        final_qs = []
        for q_i, q in enumerate(combined):
            q_copy = json.loads(json.dumps(q, ensure_ascii=False))
            q_copy["id"] = f"P{paper_num:02d}-Q{q_i + 1:03d}"
            q_copy["num"] = 101 + q_i
            q_copy["seq"] = q_i + 1
            final_qs.append(q_copy)

        title_en, title_ta = PAPER_THEMES[p_idx]
        difficulty = (
            "Intermediate"
            if paper_num <= 10
            else ("Intermediate–Advanced" if paper_num <= 18 else "Advanced")
        )
        difficulty_ta = (
            "இடைநிலை"
            if paper_num <= 10
            else ("இடைநிலை–உயர்நிலை" if paper_num <= 18 else "உயர்நிலை")
        )

        paper_obj = {
            "id": paper_id,
            "paperNo": paper_num,
            "code": f"CCSE4GT-PB/SET-{paper_num:02d}",
            "titleEn": title_en,
            "titleTa": title_ta,
            "difficulty": difficulty,
            "difficultyTa": difficulty_ta,
            "questionCount": 100,
            "totalMarks": 150,
            "marksPerQuestion": 1.5,
            "subjectCounts": subject_counts,
            "questions": final_qs,
        }

        out_path = data_dir / f"{paper_id}.js"
        payload = json.dumps(paper_obj, ensure_ascii=False, separators=(",", ":"))
        out_path.write_text(
            f"window.EXAM_PAPERS_CACHE=window.EXAM_PAPERS_CACHE||{{}};"
            f"window.EXAM_PAPERS_CACHE[{json.dumps(paper_id)}]={payload};\n",
            encoding="utf-8",
        )

        papers_index.append(
            {
                "id": paper_id,
                "paperNo": paper_num,
                "code": paper_obj["code"],
                "titleEn": title_en,
                "titleTa": title_ta,
                "difficulty": difficulty,
                "difficultyTa": difficulty_ta,
                "questionCount": 100,
                "totalMarks": 150,
                "subjectCounts": subject_counts,
            }
        )

    index_path = data_dir / "papers-index.js"
    index_path.write_text(
        f"window.PAPERS_INDEX={json.dumps(papers_index, ensure_ascii=False, indent=2)};\n",
        encoding="utf-8",
    )
    print(f"SUCCESS: Built {len(papers_index)} papers (2,500 unique bilingual questions) in {data_dir}")


if __name__ == "__main__":
    main()
