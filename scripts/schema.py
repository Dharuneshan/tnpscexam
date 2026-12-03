"""Question schema helpers and strict validation for TNPSC Part-B bilingual papers."""

from __future__ import annotations
import re
from typing import Any


def _clean(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip())


def mcq(
    subject: str,
    subtopic: str,
    en_q: str,
    en_opts: tuple[str, str, str, str],
    ta_q: str,
    ta_opts: tuple[str, str, str, str],
    ans: str,
    exp_en: str,
    exp_ta: str,
    qtype: str = "mcq",
) -> dict[str, Any]:
    """Create a standard or statement MCQ with automatic (E) option."""
    assert ans in ("A", "B", "C", "D"), f"Invalid answer {ans} for {en_q}"
    assert len(set(en_opts)) == 4, f"Duplicate EN options in: {en_q}"
    assert len(set(ta_opts)) == 4, f"Duplicate TA options in: {ta_q}"
    return {
        "subject": subject,
        "subtopic": subtopic,
        "type": qtype,
        "en": {
            "q": en_q.strip(),
            "options": {
                "A": en_opts[0],
                "B": en_opts[1],
                "C": en_opts[2],
                "D": en_opts[3],
                "E": "Answer not known",
            },
        },
        "ta": {
            "q": ta_q.strip(),
            "options": {
                "A": ta_opts[0],
                "B": ta_opts[1],
                "C": ta_opts[2],
                "D": ta_opts[3],
                "E": "விடை தெரியவில்லை",
            },
        },
        "ans": ans,
        "expEn": exp_en.strip(),
        "expTa": exp_ta.strip(),
    }


def match_q(
    subject: str,
    subtopic: str,
    en_title: str,
    ta_title: str,
    en_left: tuple[str, str, str, str],
    en_right: tuple[str, str, str, str],
    ta_left: tuple[str, str, str, str],
    ta_right: tuple[str, str, str, str],
    codes: tuple[str, str, str, str],
    ans: str,
    exp_en: str,
    exp_ta: str,
) -> dict[str, Any]:
    """Create a TNPSC-style Match the Following (a,b,c,d -> 1,2,3,4) question."""
    assert ans in ("A", "B", "C", "D"), f"Invalid answer {ans}"
    assert len(set(codes)) == 4, f"Duplicate match codes in {en_title}"
    return {
        "subject": subject,
        "subtopic": subtopic,
        "type": "match",
        "en": {
            "q": en_title.strip(),
            "match": {
                "left": list(en_left),
                "right": list(en_right),
            },
            "options": {
                "A": codes[0],
                "B": codes[1],
                "C": codes[2],
                "D": codes[3],
                "E": "Answer not known",
            },
        },
        "ta": {
            "q": ta_title.strip(),
            "match": {
                "left": list(ta_left),
                "right": list(ta_right),
            },
            "options": {
                "A": codes[0],
                "B": codes[1],
                "C": codes[2],
                "D": codes[3],
                "E": "விடை தெரியவில்லை",
            },
        },
        "ans": ans,
        "expEn": exp_en.strip(),
        "expTa": exp_ta.strip(),
    }


def ar_q(
    subject: str,
    subtopic: str,
    en_a: str,
    en_r: str,
    ta_a: str,
    ta_r: str,
    ans: str,
    exp_en: str,
    exp_ta: str,
) -> dict[str, Any]:
    """Create a TNPSC-style Assertion [A] and Reason [R] question."""
    assert ans in ("A", "B", "C", "D"), f"Invalid AR answer {ans}"
    en_text = (
        "Consider the following statement (Assertion and Reason type):\n"
        f"Assertion [A] : {en_a.strip()}\n"
        f"Reason [R]    : {en_r.strip()}"
    )
    ta_text = (
        "கீழ்க்கண்ட வாக்கியங்களைக் கவனி (கூற்று மற்றும் காரணம் வகை):\n"
        f"கூற்று [A]  : {ta_a.strip()}\n"
        f"காரணம் [R] : {ta_r.strip()}"
    )
    en_opts = (
        "[A] is true, but [R] is false",
        "Both [A] and [R] are true, and [R] is the correct explanation of [A]",
        "[A] is false, [R] is true",
        "Both [A] and [R] are true, but [R] is not the correct explanation of [A]",
    )
    ta_opts = (
        "[A] சரி, ஆனால் [R] தவறு",
        "[A] மற்றும் [R] இரண்டும் சரி, மற்றும் [R] என்பது [A] விற்கான சரியான விளக்கம்",
        "[A] தவறு, [R] சரி",
        "[A] மற்றும் [R] இரண்டும் சரி, ஆனால் [R] என்பது [A] விற்கான சரியான விளக்கம் அல்ல",
    )
    return mcq(
        subject=subject,
        subtopic=subtopic,
        en_q=en_text,
        en_opts=en_opts,
        ta_q=ta_text,
        ta_opts=ta_opts,
        ans=ans,
        exp_en=exp_en,
        exp_ta=exp_ta,
        qtype="ar",
    )


def stmt_q(
    subject: str,
    subtopic: str,
    en_prompt: str,
    en_stmts: list[str],
    en_opts: tuple[str, str, str, str],
    ta_prompt: str,
    ta_stmts: list[str],
    ta_opts: tuple[str, str, str, str],
    ans: str,
    exp_en: str,
    exp_ta: str,
) -> dict[str, Any]:
    """Create a multi-statement (i), (ii), (iii)... question."""
    labels = ["(i)", "(ii)", "(iii)", "(iv)"]
    en_body = en_prompt.strip() + "\n" + "\n".join(
        f"{labels[i]} {s.strip()}" for i, s in enumerate(en_stmts)
    )
    ta_body = ta_prompt.strip() + "\n" + "\n".join(
        f"{labels[i]} {s.strip()}" for i, s in enumerate(ta_stmts)
    )
    return mcq(
        subject=subject,
        subtopic=subtopic,
        en_q=en_body,
        en_opts=en_opts,
        ta_q=ta_body,
        ta_opts=ta_opts,
        ans=ans,
        exp_en=exp_en,
        exp_ta=exp_ta,
        qtype="statement",
    )


def validate_bank(questions: list[dict[str, Any]], expected_count: int, label: str) -> None:
    """Verify count, uniqueness, and required fields of a question bank."""
    assert len(questions) == expected_count, (
        f"{label}: expected {expected_count} questions, got {len(questions)}"
    )
    seen_en: dict[str, int] = {}
    seen_ta: dict[str, int] = {}
    for idx, q in enumerate(questions):
        en_key = _clean(q["en"]["q"]).lower()
        ta_key = _clean(q["ta"]["q"]).lower()
        if "match" in q["en"]:
            en_key += "|" + "|".join(q["en"]["match"]["left"])
            ta_key += "|" + "|".join(q["ta"]["match"]["left"])
        assert en_key not in seen_en, f"{label} duplicate EN at {idx} vs {seen_en[en_key]}: {en_key[:90]}"
        assert ta_key not in seen_ta, f"{label} duplicate TA at {idx} vs {seen_ta[ta_key]}: {ta_key[:90]}"
        seen_en[en_key] = idx
        seen_ta[ta_key] = idx
        assert q["ans"] in ("A", "B", "C", "D")
        assert q["expEn"] and q["expTa"]
        for opt_key in ("A", "B", "C", "D", "E"):
            assert q["en"]["options"][opt_key]
            assert q["ta"]["options"][opt_key]
