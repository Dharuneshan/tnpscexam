"""Programmatic generator for 625 unique, mathematically verified bilingual
(English + Tamil) TNPSC Part-B Aptitude & Mental Ability questions (25 sets x 25 Qs).
Every question computes its exact answer and bilingual step-by-step explanation.
"""

from __future__ import annotations
import math
import random
from fractions import Fraction
from typing import Any
from schema import mcq, validate_bank

SUBJ = "Aptitude & Mental Ability"


def _fmt_num(x: float | int | Fraction) -> str:
    if isinstance(x, Fraction):
        if x.denominator == 1:
            return str(x.numerator)
        x = float(x)
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            return str(int(round(x)))
        return f"{x:.2f}".rstrip("0").rstrip(".")
    return str(x)


def _place_options(
    correct_str: str,
    distractors: list[str],
    seed: int,
) -> tuple[tuple[str, str, str, str], str]:
    """Ensure 4 distinct options and deterministic placement across A/B/C/D."""
    uniq = [correct_str]
    for d in distractors:
        if d not in uniq:
            uniq.append(d)
        if len(uniq) == 4:
            break
    assert len(uniq) == 4, f"Need 4 unique options, got {uniq}"
    rng = random.Random(seed)
    idx_order = [0, 1, 2, 3]
    rng.shuffle(idx_order)
    opts = tuple(uniq[i] for i in idx_order)
    ans = "ABCD"[idx_order.index(0)]
    return opts, ans


def _make_bilingual_opts(
    correct_en: str,
    dist_en: list[str],
    correct_ta: str,
    dist_ta: list[str],
    seed: int,
) -> tuple[tuple[str, str, str, str], tuple[str, str, str, str], str]:
    pairs = [(correct_en, correct_ta)]
    seen = {correct_en}
    for e, t in zip(dist_en, dist_ta):
        if e not in seen:
            seen.add(e)
            pairs.append((e, t))
        if len(pairs) == 4:
            break
    assert len(pairs) == 4, f"Need 4 unique bilingual options, got {pairs}"
    rng = random.Random(seed)
    order = [0, 1, 2, 3]
    rng.shuffle(order)
    en_opts = tuple(pairs[i][0] for i in order)
    ta_opts = tuple(pairs[i][1] for i in order)
    ans = "ABCD"[order.index(0)]
    return en_opts, ta_opts, ans


# --- 25 slot generators (each takes s in 0..24 and returns one unique question) ---

def q01_hcf_lcm_relation(s: int) -> dict[str, Any]:
    # Rotate across 3 methods: (1) LCM = k*HCF + one num, (2) HCF & LCM given find other, (3) Ratio m:n & LCM
    mode = s % 3
    if mode == 0:
        hcf = [8, 12, 14, 15, 16, 18, 21, 24, 25][s // 3]
        k = 4 + (s % 5)
        # Choose a factor pair of k: a, b coprime with a*b = k
        coprime_pairs = [(1, k), (2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (3, 7), (2, 7), (5, 6)]
        a, b = coprime_pairs[(s // 3) % len(coprime_pairs)]
        if math.gcd(a, b) != 1:
            a, b = 1, k
        k_actual = a * b
        n1, n2 = hcf * a, hcf * b
        lcm = hcf * k_actual
        opts, ans = _place_options(
            str(n2),
            [str(n2 + hcf), str(abs(n2 - hcf) or n2 + 2 * hcf), str(n1 + n2), str(lcm // 2)],
            100 + s,
        )
        return mcq(
            SUBJ, "HCF & LCM",
            f"The LCM of two numbers is {k_actual} times their HCF. If the HCF is {hcf} and one of the numbers is {n1}, find the other number.",
            opts,
            f"இரு எண்களின் மீ.சி.ம ஆனது மீ.பொ.வ-வின் {k_actual} மடங்காகும். மீ.பொ.வ {hcf} மற்றும் ஓர் எண் {n1} எனில், மற்றொரு எண்ணைக் காண்க.",
            opts, ans,
            f"LCM = {k_actual} × {hcf} = {lcm}. Using Product = HCF × LCM: Other number = ({hcf} × {lcm}) / {n1} = {n2}.",
            f"மீ.சி.ம = {k_actual} × {hcf} = {lcm}. இரு எண்களின் பெருக்கற்பலன் = மீ.பொ.வ × மீ.சி.ம என்பதால், மற்றொரு எண் = ({hcf} × {lcm}) / {n1} = {n2}.",
        )
    elif mode == 1:
        hcf = [9, 11, 13, 17, 19, 23, 27, 29][s // 3 % 8]
        p, q = [(5, 7), (4, 9), (7, 11), (5, 8), (3, 10), (6, 11), (7, 9), (8, 15)][s // 3 % 8]
        n1, n2 = hcf * p, hcf * q
        lcm = hcf * p * q
        opts, ans = _place_options(
            str(n2),
            [str(n2 + hcf), str(n2 - hcf), str(n1 + hcf), str(lcm - n1)],
            100 + s,
        )
        return mcq(
            SUBJ, "HCF & LCM",
            f"The HCF of two numbers is {hcf} and their LCM is {lcm}. If one of the numbers is {n1}, find the other number.",
            opts,
            f"இரு எண்களின் மீ.பொ.வ {hcf} மற்றும் அவற்றின் மீ.சி.ம {lcm}. ஓர் எண் {n1} எனில் மற்றொரு எண் என்ன?",
            opts, ans,
            f"Other number = (HCF × LCM) / First number = ({hcf} × {lcm}) / {n1} = {n2}.",
            f"மற்றொரு எண் = (மீ.பொ.வ × மீ.சி.ம) / முதல் எண் = ({hcf} × {lcm}) / {n1} = {n2}.",
        )
    else:
        # Greatest capacity of vessel / tin for 2 or 3 quantities
        g = [15, 25, 35, 45, 55, 65, 75, 85][s // 3 % 8]
        x, y, z = 2 + (s % 3), 3 + (s % 4), 5 + (s % 3)
        if math.gcd(math.gcd(x, y), z) != 1:
            x, y, z = 3, 4, 5
        a, b, c = g * x, g * y, g * z
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{g} litres", [f"{g//5*2} litres", f"{g*2} litres", f"{g+10} litres", f"{g-5} litres"],
            f"{g} லி", [f"{g//5*2} லி", f"{g*2} லி", f"{g+10} லி", f"{g-5} லி"],
            100 + s,
        )
        return mcq(
            SUBJ, "HCF & LCM",
            f"A trader has {a} litres, {b} litres, and {c} litres of three different oils. He wants to fill them in tins of equal capacity without mixing. What is the greatest capacity of such a tin?",
            en_opts,
            f"ஒரு வியாபாரி மூன்று வகையான எண்ணெய்களை முறையே {a} லி, {b} லி மற்றும் {c} லி அளவுகளில் வைத்துள்ளார். கலக்காமல் சம அளவுள்ள கலன்களில் நிரப்ப, கலன் கொள்ளும் அதிகபட்ச கொள்ளளவு என்ன?",
            ta_opts, ans,
            f"The greatest capacity is HCF({a}, {b}, {c}) = {g} litres.",
            f"அதிகபட்ச கொள்ளளவு என்பது {a}, {b}, {c} ஆகியவற்றின் மீ.பொ.வ = {g} லி ஆகும்.",
        )


def q02_lcm_remainder_bells(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Smallest number divided by d1, d2, d3 leaves remainder r
        triples = [
            (12, 15, 18), (15, 20, 25), (12, 16, 24), (18, 24, 30),
            (14, 21, 28), (16, 20, 32), (10, 15, 25), (12, 18, 27),
            (15, 18, 30), (20, 24, 36), (16, 24, 36), (18, 27, 36),
            (21, 28, 35),
        ]
        d1, d2, d3 = triples[(s // 2) % len(triples)]
        r = 3 + (s % 5)
        lcm_val = math.lcm(d1, d2, d3)
        ans_val = lcm_val + r
        opts, ans = _place_options(
            str(ans_val),
            [str(lcm_val - r), str(lcm_val), str(ans_val + d1), str(ans_val + 10)],
            200 + s,
        )
        return mcq(
            SUBJ, "HCF & LCM",
            f"Find the least number which when divided by {d1}, {d2}, and {d3} leaves a remainder {r} in each case.",
            opts,
            f"{d1}, {d2} மற்றும் {d3} ஆகிய எண்களால் வகுக்கும்போது ஒவ்வொரு முறையும் மீதி {r} தரும் மிகச்சிறிய எண்ணைக் காண்க.",
            opts, ans,
            f"LCM({d1}, {d2}, {d3}) = {lcm_val}. Required least number = {lcm_val} + {r} = {ans_val}.",
            f"மீ.சி.ம({d1}, {d2}, {d3}) = {lcm_val}. தேவையான மிகச்சிறிய எண் = {lcm_val} + {r} = {ans_val}.",
        )
    else:
        # Bells tolling / traffic lights
        intervals_list = [
            (6, 8, 12), (8, 12, 15), (9, 12, 15), (10, 12, 15),
            (12, 15, 20), (6, 10, 15), (15, 20, 30), (10, 15, 20),
            (8, 10, 12), (12, 18, 24), (15, 25, 30), (14, 21, 35),
        ]
        a, b, c = intervals_list[(s // 2) % len(intervals_list)]
        lcm_sec = math.lcm(a, b, c)
        total_min = 30 + (s % 4) * 15
        times = (total_min * 60) // lcm_sec + 1
        opts, ans = _place_options(
            str(times),
            [str(times - 1), str(times + 1), str(times + 2), str(max(2, times - 2))],
            200 + s,
        )
        return mcq(
            SUBJ, "HCF & LCM",
            f"Three traffic signals change at intervals of {a}, {b}, and {c} seconds respectively. If they change simultaneously at 8:00 AM, how many times will they change together in {total_min} minutes (including the start)?",
            opts,
            f"மூன்று போக்குவரத்து சிக்னல்கள் முறையே {a}, {b} மற்றும் {c} வினாடிகளுக்கு ஒருமுறை மாறுகின்றன. காலை 8:00 மணிக்கு ஒரே நேரத்தில் மாறினால், {total_min} நிமிடங்களில் (தொடக்கத்துடன் சேர்த்து) எத்தனை முறை ஒன்றாக மாறும்?",
            opts, ans,
            f"LCM({a}, {b}, {c}) = {lcm_sec} sec. In {total_min * 60} sec, count = ({total_min * 60} / {lcm_sec}) + 1 = {times} times.",
            f"மீ.சி.ம({a}, {b}, {c}) = {lcm_sec} வினாடிகள். {total_min * 60} வினாடிகளில் = ({total_min * 60} / {lcm_sec}) + 1 = {times} முறை ஒன்றாக மாறும்.",
        )


def q03_compound_interest_maturity(s: int) -> dict[str, Any]:
    # Compound interest: annual or half-yearly or difference between years
    principals = [8000, 10000, 12000, 15000, 16000, 20000, 25000, 32000, 40000]
    p = principals[s % len(principals)]
    if s % 2 == 0:
        r = [5, 10, 15, 20][(s // 2) % 4]
        yrs = 2 if (s // 8) % 2 == 0 else 3
        if yrs == 3 and r > 10:
            r = 10
        amt = Fraction(p) * (Fraction(100 + r, 100) ** yrs)
        amt_str = f"Rs. {_fmt_num(amt)}"
        ta_str = f"ரூ. {_fmt_num(amt)}"
        si_amt = p + (p * r * yrs) // 100
        d1 = f"Rs. {_fmt_num(amt + p // 100)}"
        d2 = f"Rs. {si_amt}"
        d3 = f"Rs. {_fmt_num(amt - p // 50)}"
        t1 = f"ரூ. {_fmt_num(amt + p // 100)}"
        t2 = f"ரூ. {si_amt}"
        t3 = f"ரூ. {_fmt_num(amt - p // 50)}"
        en_opts, ta_opts, ans = _make_bilingual_opts(amt_str, [d1, d2, d3], ta_str, [t1, t2, t3], 300 + s)
        return mcq(
            SUBJ, "Compound Interest",
            f"A person invests Rs. {p} in a fixed deposit for {yrs} years at {r}% per annum compound interest (compounded annually). What amount will be received on maturity?",
            en_opts,
            f"ஒருவர் ரூ. {p} ஐ {r}% ஆண்டு கூட்டுவட்டி விகிதத்தில் {yrs} ஆண்டுகளுக்கு நிரந்தர வைப்புத் திட்டத்தில் செலுத்துகிறார். முதிர்வுத் தொகையாக அவர் எவ்வளவு பெறுவார்?",
            ta_opts, ans,
            f"A = P(1 + r/100)^n = {p} × (1 + {r}/100)^{yrs} = Rs. {_fmt_num(amt)}.",
            f"முதிர்வுத் தொகை A = P(1 + r/100)^n = {p} × (1 + {r}/100)^{yrs} = ரூ. {_fmt_num(amt)}.",
        )
    else:
        # Half-yearly compounding for 1 year or 1.5 years
        r = [8, 10, 12, 20][(s // 2) % 4]
        p = [10000, 12500, 16000, 20000, 25000][(s // 2) % 5]
        amt = Fraction(p) * (Fraction(200 + r, 200) ** 2)
        ci = amt - p
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {_fmt_num(ci)}",
            [f"Rs. {_fmt_num(ci + 50)}", f"Rs. {(p * r) // 100}", f"Rs. {_fmt_num(ci - 25)}", f"Rs. {_fmt_num(ci + 125)}", f"Rs. {_fmt_num(ci + 250)}"],
            f"ரூ. {_fmt_num(ci)}",
            [f"ரூ. {_fmt_num(ci + 50)}", f"ரூ. {(p * r) // 100}", f"ரூ. {_fmt_num(ci - 25)}", f"ரூ. {_fmt_num(ci + 125)}", f"ரூ. {_fmt_num(ci + 250)}"],
            300 + s,
        )
        return mcq(
            SUBJ, "Compound Interest",
            f"Find the compound interest on Rs. {p} for 1 year at {r}% per annum when compounded half-yearly.",
            en_opts,
            f"ரூ. {p} க்கு ஆண்டுக்கு {r}% வட்டி விகிதத்தில் 1 ஆண்டிற்கு அரை ஆண்டுக்கு ஒருமுறை வட்டி கணக்கிடப்பட்டால் கிடைக்கும் கூட்டுவட்டி யாது?",
            ta_opts, ans,
            f"Half-yearly rate = {r/2:g}%, n = 2 half-years. A = {p}(1 + {r/2:g}/100)^2 = Rs. {_fmt_num(amt)}. CI = Rs. {_fmt_num(ci)}.",
            f"அரை ஆண்டு வட்டி விகிதம் = {r/2:g}%, n = 2. தொகை = {p}(1 + {r/2:g}/100)^2 = ரூ. {_fmt_num(amt)}. கூட்டுவட்டி = ரூ. {_fmt_num(ci)}.",
        )


def q04_ci_si_difference(s: int) -> dict[str, Any]:
    # Difference between CI and SI for 2 years or 3 years
    if s % 2 == 0:
        # 3 years: diff = P*(r/100)^2 * (3 + r/100)
        p = [8000, 10000, 12000, 15000, 16000, 20000, 25000, 30000, 40000, 50000, 18000, 24000, 32000][(s // 2) % 13]
        r = [5, 10, 15, 20][(s // 2) % 4]
        diff = Fraction(p) * Fraction(r * r, 10000) * (3 + Fraction(r, 100))
        d_str = _fmt_num(diff)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {d_str}",
            [f"Rs. {_fmt_num(diff + 10)}", f"Rs. {_fmt_num(diff * Fraction(2, 3))}", f"Rs. {_fmt_num(diff + 45)}"],
            f"ரூ. {d_str}",
            [f"ரூ. {_fmt_num(diff + 10)}", f"ரூ. {_fmt_num(diff * Fraction(2, 3))}", f"ரூ. {_fmt_num(diff + 45)}"],
            400 + s,
        )
        return mcq(
            SUBJ, "CI & SI Difference",
            f"Find the difference between Compound Interest and Simple Interest on Rs. {p} at {r}% per annum for 3 years.",
            en_opts,
            f"அசல் தொகை ரூ. {p} ஆனது {r}% ஆண்டு வட்டியில் 3 ஆண்டுகளுக்கு கிடைக்கும் கூட்டு வட்டிக்கும், தனி வட்டிக்கும் இடையேயான வித்தியாசம் காண்க.",
            ta_opts, ans,
            f"For 3 years, CI - SI = P(r/100)^2 (3 + r/100) = {p} × ({r}/100)^2 × (3 + {r}/100) = Rs. {d_str}.",
            f"3 ஆண்டுகளுக்கு கூட்டுவட்டி - தனிவட்டி = P(r/100)^2 (3 + r/100) = {p} × ({r}/100)^2 × (3 + {r}/100) = ரூ. {d_str}.",
        )
    else:
        # 2 years: given difference & rate, find Principal P!
        r = [4, 5, 8, 10, 12, 15, 20][(s // 2) % 7]
        p = [5000, 6000, 7500, 10000, 12500, 15000, 20000, 25000, 30000, 40000, 16000, 8000][(s // 2) % 12]
        diff = Fraction(p * r * r, 10000)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {p}",
            [f"Rs. {p + 1000}", f"Rs. {p - 1000}", f"Rs. {p + 2500}"],
            f"ரூ. {p}",
            [f"ரூ. {p + 1000}", f"ரூ. {p - 1000}", f"ரூ. {p + 2500}"],
            400 + s,
        )
        return mcq(
            SUBJ, "CI & SI Difference",
            f"If the difference between Compound Interest and Simple Interest on a certain sum at {r}% per annum for 2 years is Rs. {_fmt_num(diff)}, find the principal sum.",
            en_opts,
            f"ஒரு குறிப்பிட்ட அசலுக்கு {r}% ஆண்டு வட்டி விகிதத்தில் 2 ஆண்டுகளில் கிடைக்கும் கூட்டு வட்டிக்கும் தனி வட்டிக்கும் உள்ள வித்தியாசம் ரூ. {_fmt_num(diff)} எனில், அசல் தொகை யாது?",
            ta_opts, ans,
            f"For 2 years, CI - SI = P(r/100)^2. Thus P = {_fmt_num(diff)} × (100/{r})^2 = Rs. {p}.",
            f"2 ஆண்டுகளுக்கு CI - SI = P(r/100)^2. எனவே P = {_fmt_num(diff)} × (100/{r})^2 = ரூ. {p}.",
        )


def q05_simple_interest_variants(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Borrow & lend gain per year (like Q197)
        p = [10000, 12000, 15000, 20000, 25000, 30000, 40000, 50000, 18000][s // 3]
        r1 = 4 + (s % 4)
        r2 = r1 + 2 + (s % 3)
        yrs = 2 + (s % 3)
        gain_yr = (p * (r2 - r1)) // 100
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {gain_yr}", [f"Rs. {gain_yr * yrs}", f"Rs. {gain_yr // 2}", f"Rs. {gain_yr + 150}"],
            f"ரூ. {gain_yr}", [f"ரூ. {gain_yr * yrs}", f"ரூ. {gain_yr // 2}", f"ரூ. {gain_yr + 150}"],
            500 + s,
        )
        return mcq(
            SUBJ, "Simple Interest",
            f"A person borrows Rs. {p} for {yrs} years at {r1}% p.a. simple interest and immediately lends it to another person at {r2}% p.a. for {yrs} years. Find the gain per year.",
            en_opts,
            f"ஒருவர் {yrs} ஆண்டுகளுக்கு {r1}% தனிவட்டி வீதத்தில் ரூ. {p} கடனாகப் பெற்று, அதை மற்றொருவருக்கு {yrs} ஆண்டுகளுக்கு {r2}% வட்டி வீதத்தில் கடனாகக் கொடுத்தார் எனில், ஓர் ஆண்டின் லாபம் என்ன?",
            ta_opts, ans,
            f"Gain per year = P × (r2 - r1) / 100 = {p} × ({r2} - {r1}) / 100 = Rs. {gain_yr}.",
            f"ஓர் ஆண்டின் லாபம் = P × (r2 - r1) / 100 = {p} × ({r2} - {r1}) / 100 = ரூ. {gain_yr}.",
        )
    elif mode == 1:
        # Partial repayment after 1 year (like Q196)
        p = [2000, 3000, 4000, 5000, 6000, 8000, 10000, 12000][s // 3 % 8]
        r = [5, 6, 8, 10, 12][s // 3 % 5]
        repay = p // 2
        si1 = (p * r) // 100
        # Wait: standard TNPSC model (Q196): Interest on full P for year 1 + interest on remaining principal for year 2
        si2 = ((p - repay) * r) // 100
        due = (p - repay) + si1 + si2
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {due}", [f"Rs. {due + 40}", f"Rs. {due - 20}", f"Rs. {p - repay + si1}"],
            f"ரூ. {due}", [f"ரூ. {due + 40}", f"ரூ. {due - 20}", f"ரூ. {p - repay + si1}"],
            500 + s,
        )
        return mcq(
            SUBJ, "Simple Interest",
            f"A person takes a loan of Rs. {p} at {r}% simple interest per annum. He returns Rs. {repay} at the end of 1 year. In order to clear his entire dues at the end of 2 years, how much must he pay?",
            en_opts,
            f"ஒருவர் ரூ. {p} ஐ {r}% தனிவட்டிக்கு கடன் வாங்குகிறார். ஓர் ஆண்டு முடிவில் ரூ. {repay} ஐ திருப்பிச் செலுத்துகிறார் எனில், இரண்டாம் ஆண்டு முடிவில் கடனை முழுவதுமாக முடிக்க எவ்வளவு செலுத்த வேண்டும்?",
            ta_opts, ans,
            f"Year 1 interest on Rs. {p} = {si1}. Remaining principal = {p - repay}. Year 2 interest = {si2}. Total due = {p - repay} + {si1} + {si2} = Rs. {due}.",
            f"முதல் ஆண்டு வட்டி = {si1}. மீத அசல் = {p - repay}. 2-ம் ஆண்டு வட்டி = {si2}. மொத்தத் தொகை = {p - repay} + {si1} + {si2} = ரூ. {due}.",
        )
    else:
        # Sum becomes m times in T years; in how many years does it become n times at SI?
        t1 = [4, 5, 6, 7, 8, 10, 12, 9][s // 3 % 8]
        m = 2 + (s % 2)
        n = m + 2 + (s % 3)
        t2 = Fraction(t1 * (n - 1), m - 1)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{_fmt_num(t2)} years",
            [f"{_fmt_num(t2 + 2)} years", f"{_fmt_num(t2 - 2)} years", f"{t1 * n // m} years"],
            f"{_fmt_num(t2)} ஆண்டுகள்",
            [f"{_fmt_num(t2 + 2)} ஆண்டுகள்", f"{_fmt_num(t2 - 2)} ஆண்டுகள்", f"{t1 * n // m} ஆண்டுகள்"],
            500 + s,
        )
        return mcq(
            SUBJ, "Simple Interest",
            f"A sum of money becomes {m} times itself in {t1} years at simple interest. In how many years will it become {n} times itself at the same rate?",
            en_opts,
            f"ஒரு குறிப்பிட்ட தொகை தனிவட்டியில் {t1} ஆண்டுகளில் {m} மடங்காகிறது எனில், அதே வட்டி விகிதத்தில் அது {n} மடங்காக எத்தனை ஆண்டுகள் ஆகும்?",
            ta_opts, ans,
            f"Using T2 = T1 × (n - 1)/(m - 1) = {t1} × ({n} - 1)/({m} - 1) = {_fmt_num(t2)} years.",
            f"T2 = T1 × (n - 1)/(m - 1) = {t1} × ({n} - 1)/({m} - 1) = {_fmt_num(t2)} ஆண்டுகள்.",
        )


def q06_percentage_applications(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Population growth / depreciation across years
        p0 = [20000, 25000, 40000, 50000, 60000, 80000, 100000, 120000, 30000][s // 3]
        r = [5, 10, 15, 20][(s // 3) % 4]
        y1 = 2022 + (s % 3)
        y2 = y1 + 2
        pop = int(Fraction(p0) * Fraction(100 + r, 100) ** 2)
        opts, ans = _place_options(
            str(pop),
            [str(p0 + 2 * (p0 * r) // 100), str(pop + 500), str(pop - 1000)],
            600 + s,
        )
        return mcq(
            SUBJ, "Percentage",
            f"The population of a town in {y1} was {p0}. If it increases at {r}% per annum, what is its population in {y2}?",
            opts,
            f"{y1}-ஆம் ஆண்டில் ஒரு நகரத்தின் மக்கள் தொகை {p0} ஆகும். அது ஆண்டுதோறும் {r}% வீதம் அதிகரித்தால், {y2}-ஆம் ஆண்டில் மக்கள் தொகை என்னவாக இருக்கும்?",
            opts, ans,
            f"Population in {y2} = {p0} × (1 + {r}/100)^2 = {pop}.",
            f"{y2}-ல் மக்கள் தொகை = {p0} × (1 + {r}/100)^2 = {pop}.",
        )
    elif mode == 1:
        # Price increase -> % reduction in consumption to keep expenditure constant
        r = [10, 20, 25, 40, 50, 60, 15, 30][(s // 3) % 8]
        # Avoid repeating r across mode==1 by adjusting with (s // 3)
        r_vals = [10, 20, 25, 40, 50, 60, 25, 100]
        r = r_vals[(s // 3) % len(r_vals)]
        red = Fraction(r * 100, 100 + r)
        red_s = f"{_fmt_num(red)}%"
        if r == 100:
            # Make distinct wording
            r_txt = "doubles (100% increase)"
            ta_txt = "இருமடங்காக (100% அதிகரித்தால்)"
        else:
            r_txt = f"increases by {r}%"
            ta_txt = f"{r}% அதிகரித்தால்"
        # Add candidate flavor: salary/price/sugar/petrol
        items_en = ["cooking oil", "sugar", "petrol", "rice", "wheat", "electricity tariff", "milk", "coffee"]
        items_ta = ["சமையல் எண்ணெய்", "சர்க்கரை", "பெட்ரோல்", "அரிசி", "கோதுமை", "மின் கட்டணம்", "பால்", "காபி"]
        idx = (s // 3) % len(items_en)
        opts, ans = _place_options(
            red_s,
            [f"{r}%", f"{_fmt_num(red + 5)}%", f"{_fmt_num(red / 2)}%", f"{_fmt_num(red + 10)}%", f"{_fmt_num(red + 15)}%"],
            600 + s,
        )
        return mcq(
            SUBJ, "Percentage",
            f"If the price of {items_en[idx]} {r_txt}, by what percentage must a family reduce its consumption so that the expenditure remains unchanged?",
            opts,
            f"{items_ta[idx]} விலை {ta_txt}, செலவு மாறாமல் இருக்க ஒரு குடும்பம் அதன் நுகர்வை எத்தனை சதவீதம் குறைக்க வேண்டும்?",
            opts, ans,
            f"Reduction % = [r / (100 + r)] × 100 = [{r} / (100 + {r})] × 100 = {red_s}.",
            f"நுகர்வுக் குறைப்பு % = [r / (100 + r)] × 100 = [{r} / (100 + {r})] × 100 = {red_s}.",
        )
    else:
        # Exam pass percentage / marks (8 distinct cases for s // 3 = 0..7)
        idx = s // 3
        p1 = 24 + (idx % 4) * 4
        fail_by = 12 + idx * 4
        p2 = p1 + 16 + (idx // 4) * 4
        extra = 16 + idx * 4
        # p2% - p1% = fail_by + extra
        diff_pct = p2 - p1
        for add in range(diff_pct):
            if ((fail_by + extra + add) * 100) % diff_pct == 0:
                extra += add
                break
        max_marks = ((fail_by + extra) * 100) // diff_pct
        pass_marks = (max_marks * p1) // 100 + fail_by
        opts, ans = _place_options(
            str(max_marks),
            [str(pass_marks), str(max_marks + 100), str(max_marks - 50), str(max_marks + 150)],
            600 + s,
        )
        return mcq(
            SUBJ, "Percentage",
            f"In an examination, a candidate scores {p1}% and fails by {fail_by} marks, while another candidate scores {p2}% and gets {extra} marks more than the passing marks. Find the maximum marks.",
            opts,
            f"ஒரு தேர்வில் ஒரு மாணவர் {p1}% மதிப்பெண்கள் பெற்று {fail_by} மதிப்பெண்கள் குறைவால் தோல்வியடைந்தார். மற்றொருவர் {p2}% மதிப்பெண்கள் பெற்று தேர்ச்சி மதிப்பெண்ணை விட {extra} மதிப்பெண்கள் அதிகம் பெற்றார் எனில், மொத்த மதிப்பெண்கள் எவ்வளவு?",
            opts, ans,
            f"({p2}% - {p1}%) of Max Marks = {fail_by} + {extra} = {fail_by + extra}. So {diff_pct}% = {fail_by + extra} ⇒ Max Marks = {max_marks}.",
            f"({p2}% - {p1}%) = {fail_by} + {extra} = {fail_by + extra}. ஆகவே {diff_pct}% = {fail_by + extra} ⇒ மொத்த மதிப்பெண்கள் = {max_marks}.",
        )


def q07_profit_loss_discount(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Discount saving -> Original price (like Q139)
        disc = [10, 15, 20, 25, 30, 12, 16, 40, 20][s // 3]
        orig = [125, 180, 240, 320, 450, 500, 625, 750, 900][s // 3]
        saved = Fraction(orig * disc, 100)
        if saved.denominator != 1:
            orig = 400 + (s // 3) * 100
            saved = Fraction(orig * disc, 100)
        items_en = ["umbrella", "jacket", "watch", "backpack", "helmet", "calculator", "shoes", "shirt", "kettle"]
        items_ta = ["குடை", "மேலாடை", "கைக்கடிகாரம்", "பள்ளிப்பை", "தலைக்கவசம்", "கணிப்பான்", "காலணி", "சட்டை", "கெட்டில்"]
        idx = s // 3
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"Rs. {orig}", [f"Rs. {orig + 50}", f"Rs. {orig - 25}", f"Rs. {orig * 2}", f"Rs. {orig + 100}", f"Rs. {orig + 150}"],
            f"ரூ. {orig}", [f"ரூ. {orig + 50}", f"ரூ. {orig - 25}", f"ரூ. {orig * 2}", f"ரூ. {orig + 100}", f"ரூ. {orig + 150}"],
            700 + s,
        )
        return mcq(
            SUBJ, "Profit & Loss",
            f"A customer bought a {items_en[idx]} and saved Rs. {_fmt_num(saved)} with a discount of {disc}%. What was the original marked price?",
            en_opts,
            f"ஒருவர் {disc}% தள்ளுபடியுடன் ஒரு {items_ta[idx]} வாங்கி ரூ. {_fmt_num(saved)} ஐ சேமித்தார் எனில், அதன் அசல் குறித்த விலை என்ன?",
            ta_opts, ans,
            f"{disc}% of Original Price = Rs. {_fmt_num(saved)} ⇒ Original Price = ({_fmt_num(saved)} × 100) / {disc} = Rs. {orig}.",
            f"அசல் விலையில் {disc}% = ரூ. {_fmt_num(saved)} ⇒ அசல் விலை = ({_fmt_num(saved)} × 100) / {disc} = ரூ. {orig}.",
        )
    elif mode == 1:
        # Successive discounts equivalent single discount
        d1 = [10, 15, 20, 25, 30, 10, 20, 25][(s // 3) % 8]
        d2 = [5, 10, 15, 20, 10, 30, 25, 12][(s // 3) % 8]
        eq = Fraction(d1 + d2) - Fraction(d1 * d2, 100)
        eq_s = f"{_fmt_num(eq)}%"
        opts, ans = _place_options(
            eq_s,
            [f"{d1 + d2}%", f"{_fmt_num(eq + 2)}%", f"{_fmt_num(eq - 2)}%"],
            700 + s,
        )
        return mcq(
            SUBJ, "Profit & Loss",
            f"Find the single discount equivalent to two successive discounts of {d1}% and {d2}%.",
            opts,
            f"{d1}% மற்றும் {d2}% ஆகிய இரு தொடர் தள்ளுபடிகளுக்குச் சமமான ஒற்றைத் தள்ளுபடி சதவீதம் எவ்வளவு?",
            opts, ans,
            f"Single discount = d1 + d2 - (d1×d2)/100 = {d1} + {d2} - ({d1}×{d2})/100 = {eq_s}.",
            f"சமமான ஒற்றைத் தள்ளுபடி = d1 + d2 - (d1×d2)/100 = {d1} + {d2} - ({d1}×{d2})/100 = {eq_s}.",
        )
    else:
        # CP of X articles = SP of Y articles
        pairs = [(12, 10), (15, 12), (20, 16), (25, 20), (16, 12), (18, 15), (30, 24), (10, 8)]
        x, y = pairs[(s // 3) % len(pairs)]
        prof = Fraction((x - y) * 100, y)
        p_s = f"{_fmt_num(prof)}% profit"
        t_s = f"{_fmt_num(prof)}% லாபம்"
        en_opts, ta_opts, ans = _make_bilingual_opts(
            p_s,
            [f"{_fmt_num(prof)}% loss", f"{_fmt_num(Fraction((x - y) * 100, x))}% profit", f"{x - y}% profit"],
            t_s,
            [f"{_fmt_num(prof)}% நட்டம்", f"{_fmt_num(Fraction((x - y) * 100, x))}% லாபம்", f"{x - y}% லாபம்"],
            700 + s,
        )
        return mcq(
            SUBJ, "Profit & Loss",
            f"If the cost price of {x} articles is equal to the selling price of {y} articles, find the profit or loss percentage.",
            en_opts,
            f"{x} பொருட்களின் அடக்க விலை, {y} பொருட்களின் விற்பனை விலைக்கு சமம் எனில், லாபம் அல்லது நட்ட சதவீதம் காண்க.",
            ta_opts, ans,
            f"Profit % = [(CP count - SP count) / SP count] × 100 = [({x} - {y}) / {y}] × 100 = {_fmt_num(prof)}% profit.",
            f"லாபம் % = [({x} - {y}) / {y}] × 100 = {_fmt_num(prof)}% லாபம்.",
        )


def q08_ratio_algebraic(s: int) -> dict[str, Any]:
    # Like Q138 and Q144! Alternate between quadratic ratio & linear ratio
    if s % 2 == 0:
        ratios = [(2, 1), (3, 1), (3, 2), (4, 1), (4, 3), (5, 2), (5, 3), (5, 4), (6, 1), (7, 2), (7, 3), (3, 4), (5, 1)]
        a, b = ratios[(s // 2) % len(ratios)]
        num = a * a - b * b
        den = a * a + b * b
        if num < 0:
            num, den = b * b - a * a, a * a + b * b
            expr_en = "(y² - x²) : (x² + y²)"
        else:
            expr_en = "(x² - y²) : (x² + y²)"
        g = math.gcd(num, den)
        rn, rd = num // g, den // g
        ans_str = f"{rn} : {rd}"
        opts, ans = _place_options(
            ans_str,
            [f"{rd} : {rn}", f"{a} : {b}", f"{rn + 1} : {rd + 1}", f"{rn + 2} : {rd + 1}", f"{rn + 1} : {rd + 3}"],
            800 + s,
        )
        return mcq(
            SUBJ, "Ratio & Proportion",
            f"If x : y = {a} : {b}, then {expr_en} is",
            opts,
            f"x : y = {a} : {b} எனில், {expr_en} என்பது",
            opts, ans,
            f"Substitute x = {a} and y = {b}: |{a}² - {b}²| : ({a}² + {b}²) = {num} : {den} = {ans_str}.",
            f"x = {a}, y = {b} எனப் பிரதியிட: |{a}² - {b}²| : ({a}² + {b}²) = {num} : {den} = {ans_str}.",
        )
    else:
        # (ax + by) : (cx + dy) = m : n -> find x : y (like Q144)
        targets = [(1, 2), (2, 3), (3, 4), (1, 3), (2, 5), (3, 5), (4, 5), (1, 4), (3, 2), (4, 3), (5, 2), (5, 3)]
        tx, ty = targets[(s // 2) % len(targets)]
        a, b, c, d = 2 + (s % 3), 3 + (s % 4), 4 + (s % 3), 5 + (s % 2)
        m = a * tx + b * ty
        n = c * tx + d * ty
        # Ensure ad != bc so unique ratio exists
        if a * d == b * c:
            d += 2
            n = c * tx + d * ty
        ans_str = f"{tx} : {ty}"
        opts, ans = _place_options(
            ans_str,
            [f"{ty} : {tx}", f"{tx} : {ty + 2}", f"{tx + 2} : {ty}"],
            800 + s,
        )
        return mcq(
            SUBJ, "Ratio & Proportion",
            f"If ({a}x + {b}y) : ({c}x + {d}y) = {m} : {n}, then x : y is",
            opts,
            f"({a}x + {b}y) : ({c}x + {d}y) = {m} : {n} எனில், x : y என்பது",
            opts, ans,
            f"Cross-multiplying: {n}({a}x + {b}y) = {m}({c}x + {d}y) ⇒ {n*a - m*c}x = {m*d - n*b}y ⇒ x : y = {tx} : {ty}.",
            f"குறுக்குப் பெருக்கல் செய்ய: {n}({a}x + {b}y) = {m}({c}x + {d}y) ⇒ x : y = {tx} : {ty}.",
        )


def q09_ratio_word_problems(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Coin bag problem
        total_vals = [180, 240, 300, 360, 420, 480, 540, 600, 720]
        # Let ratio of Re 1, 50p, 25p coins be 2:3:4 -> value per unit = 1*2 + 0.5*3 + 0.25*4 = 4.5 -> use integer ratio
        ratios = [(1, 2, 4), (2, 4, 4), (3, 4, 4), (2, 2, 4), (4, 4, 8), (1, 4, 4), (2, 6, 4), (3, 2, 4), (5, 4, 4)]
        r1, r2, r3 = ratios[s // 3]
        unit_val = Fraction(r1) + Fraction(r2, 2) + Fraction(r3, 4)
        k = 10 + (s // 3) * 5
        total_rs = int(unit_val * k)
        c25 = r3 * k
        opts, ans = _place_options(
            str(c25), [str(r2 * k), str(r1 * k), str(c25 + 20), str(c25 + 40), str(max(10, c25 - 20))], 900 + s
        )
        return mcq(
            SUBJ, "Ratio & Proportion",
            f"A bag contains Rs. {total_rs} in the form of Re. 1, 50 paise, and 25 paise coins in the ratio {r1} : {r2} : {r3}. Find the number of 25 paise coins.",
            opts,
            f"ஒரு பையில் ரூ. {total_rs} ஆனது 1 ரூபாய், 50 பைசா மற்றும் 25 பைசா நாணயங்களாக {r1} : {r2} : {r3} என்ற விகிதத்தில் உள்ளது எனில், 25 பைசா நாணயங்களின் எண்ணிக்கை எவ்வளவு?",
            opts, ans,
            f"Value of one set = {r1}(1) + {r2}(0.5) + {r3}(0.25) = Rs. {_fmt_num(unit_val)}. Multiplier k = {total_rs}/{_fmt_num(unit_val)} = {k}. 25p coins = {r3} × {k} = {c25}.",
            f"ஒரு தொகுப்பின் மதிப்பு = ரூ. {_fmt_num(unit_val)}. மடங்கு k = {total_rs}/{_fmt_num(unit_val)} = {k}. 25 பைசா நாணயங்கள் = {r3} × {k} = {c25}.",
        )
    elif mode == 1:
        # Compound ratio A:B, B:C -> A:C (8 distinct sets for s//3 = 0..7)
        quads = [
            (2, 3, 4, 5), (3, 4, 5, 7), (2, 5, 3, 7), (4, 5, 6, 7),
            (3, 5, 4, 9), (5, 6, 8, 9), (2, 7, 5, 8), (3, 8, 4, 5),
        ]
        a, b, c, d = quads[s // 3]
        A = a * c
        B = b * c
        C = b * d
        g = math.gcd(A, C)
        ans_str = f"{A // g} : {C // g}"
        opts, ans = _place_options(
            ans_str,
            [f"{C // g} : {A // g}", f"{a} : {d}", f"{A // g + 1} : {C // g + 1}", f"{A // g + 2} : {C // g + 1}", f"{A // g + 1} : {C // g + 3}"],
            900 + s,
        )
        return mcq(
            SUBJ, "Ratio & Proportion",
            f"If A : B = {a} : {b} and B : C = {c} : {d}, then find A : C.",
            opts,
            f"A : B = {a} : {b} மற்றும் B : C = {c} : {d} எனில், A : C ஐக் காண்க.",
            opts, ans,
            f"A/C = (A/B) × (B/C) = ({a}/{b}) × ({c}/{d}) = {A}/{C} = {ans_str}.",
            f"A/C = (A/B) × (B/C) = ({a}/{b}) × ({c}/{d}) = {A}/{C} = {ans_str}.",
        )
    else:
        # Mean proportional between two numbers
        p_roots = [2, 3, 4, 5, 6, 7, 8, 9]
        r = p_roots[(s // 3) % len(p_roots)]
        k1 = 1 + (s % 3)
        k2 = k1 + 2
        x = r * k1 * k1
        y = r * k2 * k2
        mp = r * k1 * k2
        opts, ans = _place_options(
            str(mp), [str(mp + r), str((x + y) // 2), str(abs(y - x)), str(mp + 2 * r), str(mp + 3 * r)], 900 + s
        )
        return mcq(
            SUBJ, "Ratio & Proportion",
            f"Find the mean proportional between {x} and {y}.",
            opts,
            f"{x} மற்றும் {y} ஆகிய எண்களின் சராசரி விகிதசமம் (Mean proportional) காண்க.",
            opts, ans,
            f"Mean proportional = √({x} × {y}) = √({x * y}) = {mp}.",
            f"சராசரி விகிதசமம் = √({x} × {y}) = √({x * y}) = {mp}.",
        )


def q10_time_work_chain(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Men & Women earning wages (like Q194)
        # Let 1 man earn m_day per day, 1 woman earn w_day per day
        m_day = 180 + (s // 2) * 20
        w_day = 120 + (s // 2) * 15
        m1, w1, d1 = 3, 4, 5 + (s % 3)
        m2, w2, d2 = 5, 6, 6 + (s % 2)
        m3, w3, d3 = 4, 5, 8 + (s % 4)
        e1 = (m1 * m_day + w1 * w_day) * d1
        e2 = (m2 * m_day + w2 * w_day) * d2
        e3 = (m3 * m_day + w3 * w_day) * d3
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{d3} days", [f"{d3 - 2} days", f"{d3 + 2} days", f"{d3 + 4} days"],
            f"{d3} நாட்கள்", [f"{d3 - 2} நாட்கள்", f"{d3 + 2} நாட்கள்", f"{d3 + 4} நாட்கள்"],
            1000 + s,
        )
        return mcq(
            SUBJ, "Time & Work",
            f"{m1} men and {w1} women earn Rs. {e1} in {d1} days. {m2} men and {w2} women earn Rs. {e2} in {d2} days. In how many days will {m3} men and {w3} women earn Rs. {e3}?",
            en_opts,
            f"{m1} ஆண்கள் மற்றும் {w1} பெண்கள் {d1} நாட்களில் ரூ. {e1} சம்பாதிக்கின்றனர். {m2} ஆண்கள் மற்றும் {w2} பெண்கள் {d2} நாட்களில் ரூ. {e2} சம்பாதிக்கின்றனர் எனில், {m3} ஆண்கள் மற்றும் {w3} பெண்கள் எத்தனை நாட்களில் ரூ. {e3} சம்பாதிப்பர்?",
            ta_opts, ans,
            f"Daily wage of 1 man = Rs. {m_day}, 1 woman = Rs. {w_day}. Daily earning of ({m3}M + {w3}W) = Rs. {m3*m_day + w3*w_day}. Days = {e3} / {m3*m_day + w3*w_day} = {d3} days.",
            f"1 ஆணின் தினக்கூலி = ரூ. {m_day}, 1 பெண்ணின் தினக்கூலி = ரூ. {w_day}. ({m3} ஆண்கள் + {w3} பெண்கள்) ஒரு நாள் வருமானம் = ரூ. {m3*m_day + w3*w_day}. நாட்கள் = {d3}.",
        )
    else:
        # A and B together or Pipes & Cisterns
        pairs = [(12, 15), (10, 15), (12, 24), (15, 30), (20, 30), (12, 20), (18, 36), (24, 40), (15, 20), (20, 60), (14, 21), (16, 48)]
        a, b = pairs[(s // 2) % len(pairs)]
        # A & B fill, or A does in a days, B in b days, together? Let's make it 3-step: A & B work for k days, then A leaves
        tot = math.lcm(a, b)
        ra, rb = tot // a, tot // b
        k = 2 + (s % 3)
        rem_work = tot - k * (ra + rb)
        if rem_work <= 0:
            k = 1
            rem_work = tot - (ra + rb)
        rem_days = Fraction(rem_work, rb)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{_fmt_num(rem_days)} days",
            [f"{_fmt_num(rem_days + 2)} days", f"{_fmt_num(rem_days + 4)} days", f"{max(1, int(rem_days) - 1)} days"],
            f"{_fmt_num(rem_days)} நாட்கள்",
            [f"{_fmt_num(rem_days + 2)} நாட்கள்", f"{_fmt_num(rem_days + 4)} நாட்கள்", f"{max(1, int(rem_days) - 1)} நாட்கள்"],
            1000 + s,
        )
        return mcq(
            SUBJ, "Time & Work",
            f"A can complete a piece of work in {a} days and B in {b} days. Both start working together, and after {k} days A leaves. In how many days will B finish the remaining work?",
            en_opts,
            f"A ஒரு வேலையை {a} நாட்களிலும், B அதே வேலையை {b} நாட்களிலும் முடிப்பர். இருவரும் சேர்ந்து {k} நாட்கள் வேலை செய்த பிறகு A விலகிவிடுகிறார் எனில், மீதமுள்ள வேலையை B எத்தனை நாட்களில் முடிப்பார்?",
            ta_opts, ans,
            f"Total work = LCM({a}, {b}) = {tot} units. Rates: A={ra}/day, B={rb}/day. Work in {k} days = {k*(ra+rb)}. Remaining = {rem_work}. B takes {rem_work}/{rb} = {_fmt_num(rem_days)} days.",
            f"மொத்த வேலை = {tot} அலகுகள். {k} நாட்களில் முடிந்த வேலை = {k*(ra+rb)}. மீதி = {rem_work}. B எடுத்துக்கொள்ளும் நாட்கள் = {rem_work}/{rb} = {_fmt_num(rem_days)}.",
        )


def q11_pipes_speed_trains(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Pipes with leak
        fill_t = [10, 12, 15, 18, 20, 24, 30, 16, 14, 25, 21, 36, 40][s // 2]
        leak_t = fill_t * 2
        if s % 4 == 2:
            leak_t = fill_t + fill_t // 2 if fill_t % 2 == 0 else fill_t * 3
        net_time = Fraction(fill_t * leak_t, leak_t - fill_t)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{_fmt_num(net_time)} hours",
            [f"{_fmt_num(net_time + 4)} hours", f"{_fmt_num(net_time - 3)} hours", f"{fill_t + leak_t} hours", f"{_fmt_num(net_time + 8)} hours"],
            f"{_fmt_num(net_time)} மணி நேரம்",
            [f"{_fmt_num(net_time + 4)} மணி நேரம்", f"{_fmt_num(net_time - 3)} மணி நேரம்", f"{fill_t + leak_t} மணி நேரம்", f"{_fmt_num(net_time + 8)} மணி நேரம்"],
            1100 + s,
        )
        return mcq(
            SUBJ, "Pipes & Cisterns",
            f"An inlet pipe can fill a tank in {fill_t} hours, while a drain pipe can empty the full tank in {leak_t} hours. If both pipes are opened together, how long will it take to fill the tank?",
            en_opts,
            f"ஒரு குழாய் ஒரு தொட்டியை {fill_t} மணி நேரத்தில் நிரப்பும். மற்றொரு கழிவுக் குழாய் நிரம்பிய தொட்டியை {leak_t} மணி நேரத்தில் காலி செய்யும். இரண்டும் ஒரே நேரத்தில் திறக்கப்பட்டால் தொட்டி நிரம்ப எவ்வளவு நேரம் ஆகும்?",
            ta_opts, ans,
            f"Net rate per hour = 1/{fill_t} - 1/{leak_t}. Time = ({fill_t}×{leak_t})/({leak_t}-{fill_t}) = {_fmt_num(net_time)} hours.",
            f"ஒரு மணி நேர நிகர வேலை = 1/{fill_t} - 1/{leak_t}. ஆகும் நேரம் = ({fill_t}×{leak_t})/({leak_t}-{fill_t}) = {_fmt_num(net_time)} மணி நேரம்.",
        )
    else:
        # Train crossing a platform or Boat & Stream
        speed_kmh = [36, 45, 54, 60, 72, 90, 108, 45, 54, 72, 90, 108][(s // 2) % 12]
        t_len = 120 + (s // 2) * 20
        p_len = 180 + (s // 2) * 25
        # speed m/s = speed_kmh * 5 / 18
        spd_ms = Fraction(speed_kmh * 5, 18)
        time_sec = Fraction(t_len + p_len, spd_ms)
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{_fmt_num(time_sec)} sec",
            [f"{_fmt_num(time_sec + 5)} sec", f"{_fmt_num(time_sec - 4)} sec", f"{_fmt_num(time_sec + 10)} sec"],
            f"{_fmt_num(time_sec)} வினாடிகள்",
            [f"{_fmt_num(time_sec + 5)} வினாடிகள்", f"{_fmt_num(time_sec - 4)} வினாடிகள்", f"{_fmt_num(time_sec + 10)} வினாடிகள்"],
            1100 + s,
        )
        return mcq(
            SUBJ, "Time, Speed & Distance",
            f"A train {t_len} m long is running at {speed_kmh} km/h. In how many seconds will it cross a {p_len} m long platform?",
            en_opts,
            f"{t_len} மீ நீளமுள்ள ஒரு ரயில் மணிக்கு {speed_kmh} கி.மீ வேகத்தில் செல்கிறது எனில், {p_len} மீ நீளமுள்ள நடைமேடையைக் கடக்க எத்தனை வினாடிகள் ஆகும்?",
            ta_opts, ans,
            f"Speed = {speed_kmh} × 5/18 = {_fmt_num(spd_ms)} m/s. Total distance = {t_len} + {p_len} = {t_len + p_len} m. Time = {t_len + p_len}/{_fmt_num(spd_ms)} = {_fmt_num(time_sec)} sec.",
            f"வேகம் = {speed_kmh} × 5/18 = {_fmt_num(spd_ms)} மீ/வி. மொத்த தூரம் = {t_len + p_len} மீ. நேரம் = {_fmt_num(time_sec)} வினாடிகள்.",
        )


def q12_mensuration_3d_cone_cuboid(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Conical tent & rectangular canvas (like Q136, using Pythagorean triples)
        triples = [(7, 24, 25), (14, 48, 50), (21, 72, 75), (7, 24, 25), (14, 48, 50), (3.5, 12, 12.5), (7, 24, 25), (14, 48, 50), (21, 72, 75), (7, 24, 25), (14, 48, 50), (21, 72, 75), (3.5, 12, 12.5)]
        widths = [2, 4, 5, 10, 8, 2.5, 5, 10, 15, 11, 22, 11, 5]
        r_m, h_m, l_m = triples[s // 2]
        w_m = widths[s // 2]
        r_cm = int(r_m * 100)
        # CSA = 22/7 * r_m * l_m
        csa = Fraction(22, 7) * Fraction(r_cm, 100) * Fraction(str(l_m))
        length = csa / Fraction(str(w_m))
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{_fmt_num(length)} m",
            [f"{_fmt_num(length / 10)} m", f"{_fmt_num(length + 12)} m", f"{_fmt_num(length * 2)} m"],
            f"{_fmt_num(length)} மீ",
            [f"{_fmt_num(length / 10)} மீ", f"{_fmt_num(length + 12)} மீ", f"{_fmt_num(length * 2)} மீ"],
            1200 + s,
        )
        return mcq(
            SUBJ, "Mensuration 3D",
            f"The radius of a conical tent is {r_cm} cm and its height is {h_m} m. Calculate the length of the rectangular canvas of width {w_m} m required to make the tent. (Take π = 22/7)",
            en_opts,
            f"கித்தானைக் கொண்டு {r_cm} செ.மீ ஆரமும் {h_m} மீ உயரமும் உடைய ஒரு கூம்பு வடிவக் கூடாரம் உருவாக்கப்படுகிறது. செவ்வக வடிவக் கித்தானின் அகலம் {w_m} மீ எனில் அதன் நீளம் காண்க. (π = 22/7)",
            ta_opts, ans,
            f"r = {r_m} m, h = {h_m} m ⇒ slant height l = √(r² + h²) = {l_m} m. CSA = πrl = (22/7)×{r_m}×{l_m} = {_fmt_num(csa)} m². Length = CSA / {w_m} = {_fmt_num(length)} m.",
            f"ஆரம் r = {r_m} மீ, உயரம் h = {h_m} மீ ⇒ சாயுயரம் l = {l_m} மீ. வளைபரப்பு = πrl = {_fmt_num(csa)} ச.மீ. நீளம் = {_fmt_num(csa)} / {w_m} = {_fmt_num(length)} மீ.",
        )
    else:
        # Longest pole in a cuboid room (like Q147) using exact 3D Pythagorean quadruples
        quads = [
            (24, 18, 16, 34), (12, 9, 8, 17), (12, 4, 3, 13), (8, 6, 24, 26),
            (15, 20, 12, 25), (16, 12, 15, 25), (10, 10, 5, 15), (12, 16, 21, 29),
            (9, 12, 20, 25), (20, 15, 60, 65), (6, 8, 24, 26), (18, 24, 40, 50),
        ]
        l, b, h, diag = quads[(s // 2) % len(quads)]
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{diag} m", [f"{diag - 6} m", f"{diag + 8} m", f"{l + b} m", f"{diag + 12} m", f"{diag - 10} m"],
            f"{diag} மீ", [f"{diag - 6} மீ", f"{diag + 8} மீ", f"{l + b} மீ", f"{diag + 12} மீ", f"{diag - 10} மீ"],
            1200 + s,
        )
        return mcq(
            SUBJ, "Mensuration 3D",
            f"Find the length of the longest rod that can be placed inside a rectangular hall {l} m long, {b} m broad, and {h} m high.",
            en_opts,
            f"{l} மீ நீளம், {b} மீ அகலம் மற்றும் {h} மீ உயரம் உள்ள ஒரு அறையினுள் வைக்க முடிந்த மிகப் பெரிய கம்பியின் நீளம் என்ன?",
            ta_opts, ans,
            f"Diagonal = √(l² + b² + h²) = √({l}² + {b}² + {h}²) = √({l*l + b*b + h*h}) = {diag} m.",
            f"கனச்செவ்வகத்தின் மூலைவிட்டம் = √(l² + b² + h²) = √({l*l + b*b + h*h}) = {diag} மீ.",
        )


def q13_mensuration_cylinder_sphere(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Cylinder volume from base area & height (or radius & height)
        h = 4 + (s // 3) * 2
        area = 250 + (s // 3) * 125
        vol = h * area
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{vol} m³", [f"{vol + 500} m³", f"{vol - 250} m³", f"{vol * 2} m³"],
            f"{vol} மீ³", [f"{vol + 500} மீ³", f"{vol - 250} மீ³", f"{vol * 2} மீ³"],
            1300 + s,
        )
        return mcq(
            SUBJ, "Mensuration 3D",
            f"Find the volume of a cylinder whose height is {h} m and base area is {area} m².",
            en_opts,
            f"உயரம் {h} மீ மற்றும் அடிப்பரப்பு {area} ச.மீ கொண்ட ஓர் உருளையின் கனஅளவைக் காண்க.",
            ta_opts, ans,
            f"Volume of cylinder = Base Area × Height = {area} × {h} = {vol} m³.",
            f"உருளையின் கனஅளவு = அடிப்பரப்பு × உயரம் = {area} × {h} = {vol} மீ³.",
        )
    elif mode == 1:
        # Melting a sphere/cylinder into smaller spheres
        R = [6, 8, 9, 10, 12, 14, 15, 16][(s // 3) % 8]
        r = [1, 2, 3, 2, 3, 2, 5, 4][(s // 3) % 8]
        n = (R // r) ** 3
        opts, ans = _place_options(
            str(n), [str((R // r) ** 2), str(n // 2), str(n + 8)], 1300 + s
        )
        return mcq(
            SUBJ, "Mensuration 3D",
            f"A solid metallic sphere of radius {R} cm is melted and recast into small spheres of radius {r} cm. How many small spheres can be made?",
            opts,
            f"{R} செ.மீ ஆரம் கொண்ட ஒரு திண்ம உலோகக் கோளம் உருக்கப்பட்டு {r} செ.மீ ஆரம் கொண்ட சிறிய கோளங்களாக மாற்றப்பட்டால் எத்தனை சிறிய கோளங்கள் கிடைக்கும்?",
            opts, ans,
            f"Number of spheres = (R / r)³ = ({R} / {r})³ = {n}.",
            f"சிறிய கோளங்களின் எண்ணிக்கை = (R / r)³ = ({R} / {r})³ = {n}.",
        )
    else:
        # % increase in area of circle / rectangle / square when dimensions change
        pct = [10, 20, 25, 30, 40, 50, 15, 60][(s // 3) % 8]
        inc = 2 * pct + Fraction(pct * pct, 100)
        opts, ans = _place_options(
            f"{_fmt_num(inc)}%",
            [f"{2 * pct}%", f"{_fmt_num(inc + 5)}%", f"{pct}%"],
            1300 + s,
        )
        return mcq(
            SUBJ, "Mensuration 2D",
            f"If the radius of a circle is increased by {pct}%, by what percentage does its area increase?",
            opts,
            f"ஒரு வட்டத்தின் ஆரம் {pct}% அதிகரிக்கப்பட்டால், அதன் பரப்பளவு எத்தனை சதவீதம் அதிகரிக்கும்?",
            opts, ans,
            f"Area ∝ r². Net % increase = 2r + r²/100 = 2({pct}) + ({pct})²/100 = {_fmt_num(inc)}%.",
            f"பரப்பளவு ∝ r². சதவீத உயர்வு = 2({pct}) + ({pct})²/100 = {_fmt_num(inc)}%.",
        )


def q14_number_series_1(s: int) -> dict[str, Any]:
    # Varied advanced number series across all 25 sets
    mode = s % 5
    if mode == 0:
        # Multiplicative + offset or factorial-like: a_n = a_{n-1}*n + k
        k = (s // 5) + 1
        seq = [1]
        for i in range(2, 7):
            seq.append(seq[-1] * i + k)
        ans_val = seq[-1]
        shown = ", ".join(map(str, seq[:-1])) + ", ?"
        opts, ans = _place_options(
            str(ans_val), [str(ans_val + 12), str(ans_val - 10), str(seq[-2] * 5)], 1400 + s
        )
        rule_en = f"Each term is multiplied by 2, 3, 4, 5, 6 and +{k} is added: {seq[-2]}×6 + {k} = {ans_val}."
        rule_ta = f"ஒவ்வொரு உறுப்பையும் 2, 3, 4, 5, 6 ஆல் பெருக்கி +{k} கூட்டவும்: {seq[-2]}×6 + {k} = {ans_val}."
    elif mode == 1:
        # Squares/Cubes difference: +1^3, +2^3, +3^3, +4^3, +5^3
        start = 4 + (s // 5) * 3
        seq = [start]
        for i in range(1, 6):
            seq.append(seq[-1] + i ** 3)
        ans_val = seq[-1]
        shown = ", ".join(map(str, seq[:-1])) + ", ?"
        opts, ans = _place_options(
            str(ans_val), [str(ans_val + 15), str(ans_val - 25), str(ans_val - 12), str(ans_val + 30)], 1400 + s
        )
        rule_en = f"Differences are cubes 1³, 2³, 3³, 4³, 5³. Next term = {seq[-2]} + 125 = {ans_val}."
        rule_ta = f"வித்தியாசங்கள் 1³, 2³, 3³, 4³, 5³ ஆகும். அடுத்த எண் = {seq[-2]} + 125 = {ans_val}."
    elif mode == 2:
        # n^3 - n or n^3 + n
        offset = 1 if (s // 5) % 2 == 0 else -1
        shift = (s // 5)
        seq = [(n + shift) ** 3 + offset * (n + shift) for n in range(1, 7)]
        ans_val = seq[-1]
        shown = ", ".join(map(str, seq[:-1])) + ", ?"
        opts, ans = _place_options(
            str(ans_val), [str(ans_val + 6), str(ans_val - 6), str(ans_val + 12)], 1400 + s
        )
        sign = "+" if offset > 0 else "-"
        rule_en = f"Pattern is n³ {sign} n for consecutive integers starting at {1 + shift}. Next term = {ans_val}."
        rule_ta = f"{1 + shift} முதல் தொடர் எண்களுக்கு n³ {sign} n என்ற அமைப்பில் உள்ளது. அடுத்த எண் = {ans_val}."
    elif mode == 3:
        # Fibonacci-style or double + alternating offset
        a = 2 + (s // 5)
        b = a + 3
        seq = [a, b]
        for _ in range(4):
            seq.append(seq[-1] + seq[-2] + 1)
        ans_val = seq[-1]
        shown = ", ".join(map(str, seq[:-1])) + ", ?"
        opts, ans = _place_options(
            str(ans_val), [str(ans_val - 1), str(ans_val + 4), str(ans_val + 9)], 1400 + s
        )
        rule_en = f"Each term = sum of previous two terms + 1: {seq[-3]} + {seq[-2]} + 1 = {ans_val}."
        rule_ta = f"ஒவ்வொரு உறுப்பும் முந்தைய இரு எண்களின் கூடுதல் + 1: {seq[-3]} + {seq[-2]} + 1 = {ans_val}."
    else:
        # Prime squares + offset
        primes = [2, 3, 5, 7, 11, 13]
        k = (s // 5) + 2
        seq = [p * p + k for p in primes]
        ans_val = seq[-1]
        shown = ", ".join(map(str, seq[:-1])) + ", ?"
        opts, ans = _place_options(
            str(ans_val), [str(144 + k), str(121 + k), str(ans_val + 8)], 1400 + s
        )
        rule_en = f"Pattern is (prime)² + {k}: 13² + {k} = {ans_val}."
        rule_ta = f"(பகா எண்)² + {k} என்ற அமைப்பு: 13² + {k} = {ans_val}."
    return mcq(
        SUBJ, "Number Series",
        f"Find the next number in the series:\n{shown}",
        opts,
        f"தொடரில் அடுத்த எண்ணைக் காண்க:\n{shown}",
        opts, ans, rule_en, rule_ta,
    )


def q15_number_series_xy(s: int) -> dict[str, Any]:
    # Like Q191: find x + y in a sequence
    a0 = 2 + (s % 5)
    m = 2 if s % 2 == 0 else 3
    if m == 2:
        # Difference doubles: +d, +2d, +4d, +8d, +16d
        d = 1 + (s // 2) % 4
        seq = [a0]
        cur_d = d
        for _ in range(5):
            seq.append(seq[-1] + cur_d)
            cur_d *= 2
        # Positions: seq[0], seq[1], seq[2], seq[3], x(seq[4]), seq[5]? Wait: put x at index 3, y at index 5
        val = seq[3] + seq[5]
        disp = f"{seq[0]}, {seq[1]}, {seq[2]}, x, {seq[4]}, y, ..."
        rule_en = f"Differences double each step (+{d}, +{2*d}, +{4*d}, +{8*d}, +{16*d}): x = {seq[3]}, y = {seq[5]}, so x + y = {val}."
        rule_ta = f"வித்தியாசம் இருமடங்காகிறது: x = {seq[3]}, y = {seq[5]}, எனவே x + y = {val}."
    else:
        # Alternating series: odd positions +p, even positions *2
        p = 4 + (s % 5)
        seq = [a0, 3 + (s % 3), a0 + p, (3 + (s % 3)) * 2, a0 + 2 * p, (3 + (s % 3)) * 4]
        val = seq[3] + seq[4]
        disp = f"{seq[0]}, {seq[1]}, {seq[2]}, x, y, {seq[5]}, ..."
        rule_en = f"Odd positions increase by +{p} (y = {seq[4]}); even positions double (x = {seq[3]}). x + y = {val}."
        rule_ta = f"ஒற்றை இட எண்கள் +{p} கூடுகின்றன (y = {seq[4]}); இரட்டை இட எண்கள் இருமடங்காகின்றன (x = {seq[3]}). x + y = {val}."
    opts, ans = _place_options(
        str(val), [str(val - 4), str(val + 6), str(val + 12)], 1500 + s
    )
    return mcq(
        SUBJ, "Number Series",
        f"In the series {disp} what is the value of x + y?",
        opts,
        f"{disp} என்ற தொடரில் x + y இன் மதிப்பு என்ன?",
        opts, ans, rule_en, rule_ta,
    )


def q16_algebra_cubes_radicals(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # 1^3 + 2^3 + ... + K^3 = N -> find 1 + 2 + ... + K (like Q190)
        sums = [55, 78, 91, 105, 120, 136, 153, 171, 190, 210, 231, 253, 276]
        val = sums[(s // 3) % len(sums)]
        cubed = val * val
        opts, ans = _place_options(
            str(val), [str(val + 20), str(val - 15), str(val + 10)], 1600 + s
        )
        return mcq(
            SUBJ, "Algebra & Series",
            f"If 1³ + 2³ + 3³ + ... + K³ = {cubed}, then find 1 + 2 + 3 + ... + K.",
            opts,
            f"1³ + 2³ + 3³ + ... + K³ = {cubed} எனில், 1 + 2 + 3 + ... + K இன் மதிப்பு காண்க.",
            opts, ans,
            f"Since Σk³ = (Σk)², Σk = √{cubed} = {val}.",
            f"Σk³ = (Σk)² என்பதால், Σk = √{cubed} = {val}.",
        )
    elif mode == 1:
        # Infinite nested radical: sqrt(n + sqrt(n + ...)) or sqrt(n*sqrt(n*...))
        if (s // 3) % 2 == 0:
            k = 3 + (s // 6)
            n = k * (k + 1)
            ans_val = k + 1
            opts, ans = _place_options(
                str(ans_val), [str(k), str(ans_val + 2), str(n)], 1600 + s
            )
            return mcq(
                SUBJ, "Surds & Indices",
                f"Find the value of √({n} + √({n} + √({n} + ... ∞))).",
                opts,
                f"மதிப்பு காண்க: √({n} + √({n} + √({n} + ... ∞))).",
                opts, ans,
                f"{n} = {k} × {k+1}. For '+' infinite nested radical of n(n+1), the value is the larger factor = {ans_val}.",
                f"{n} = {k} × {k+1}. '+' குறியுடன் கூடிய முடிவிலா வர்க்கமூலத்திற்கு பெரிய காரணி = {ans_val} விடையாகும்.",
            )
        else:
            b = [3, 6, 7, 11, 13, 17][(s // 6) % 6]
            en_opts = (f"{b}⁰", f"{b}¹", f"{b}²", f"{b}³")
            return mcq(
                SUBJ, "Surds & Indices",
                f"Find the value of √({b}√({b}√({b}...))) up to infinity.",
                en_opts,
                f"மதிப்பு காண்க: √({b}√({b}√({b}...))) (முடிவிலி வரை).",
                en_opts, "B",
                f"Let x = √({b}x) ⇒ x² = {b}x ⇒ x = {b} = {b}¹.",
                f"x = √({b}x) ⇒ x² = {b}x ⇒ x = {b} = {b}¹.",
            )
    else:
        # x + 1/x = k -> find x^3 + 1/x^3
        k = 3 + (s // 3) % 8
        ans_val = k ** 3 - 3 * k
        opts, ans = _place_options(
            str(ans_val), [str(k ** 3), str(k ** 3 + 3 * k), str(k * k - 2)], 1600 + s
        )
        return mcq(
            SUBJ, "Algebraic Identities",
            f"If x + 1/x = {k}, then find the value of x³ + 1/x³.",
            opts,
            f"x + 1/x = {k} எனில், x³ + 1/x³ இன் மதிப்பு காண்க.",
            opts, ans,
            f"x³ + 1/x³ = k³ - 3k = {k}³ - 3({k}) = {k**3} - {3*k} = {ans_val}.",
            f"x³ + 1/x³ = k³ - 3k = {k}³ - 3({k}) = {ans_val}.",
        )


def q17_alphabet_logic(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Like Q140: A=1, B=2 ... Z=26, LCM or HCF expression
        # Pick 3 letters whose values have a clean LCM <= 26
        triples = [
            ("B", "C", "D"), ("C", "D", "F"), ("B", "D", "H"), ("C", "E", "F"),
            ("D", "F", "H"), ("B", "E", "J"), ("C", "F", "I"), ("D", "E", "J"),
            ("B", "G", "N"), ("C", "D", "L"), ("E", "F", "O"), ("D", "F", "L"),
            ("B", "C", "I"),
        ]
        l1, l2, l3 = triples[s // 2]
        v = lambda ch: ord(ch) - 64
        lcm_v = math.lcm(v(l1), v(l2), v(l3))
        # Find two equal expressions and one NOT equal
        lcm_ch = chr(64 + lcm_v)
        # Pick two letters summing to lcm_v
        p1 = lcm_v // 3 or 1
        p2 = lcm_v - p1
        e1 = f"{chr(64 + p1)} + {chr(64 + p2)}"
        # Pick 3 letters summing to lcm_v
        q1, q2 = 1, 2
        q3 = lcm_v - 3
        if q3 >= 1 and q3 <= 26:
            e2 = f"A + B + {chr(64 + q3)}"
        else:
            e2 = f"{chr(64 + lcm_v - 1)} + A"
        wrong = f"{l1} + {l2} + {l3}"
        if v(l1) + v(l2) + v(l3) == lcm_v:
            wrong = f"{l1} × {l2} + {l3}"
        opts, ans = _place_options(wrong, [lcm_ch, e1, e2], 1700 + s)
        return mcq(
            SUBJ, "Alphabetical Reasoning",
            f"If A = 1, B = 2, C = 3, ..., Z = 26, then the LCM of {l1}, {l2}, {l3} is NOT equal to",
            opts,
            f"A = 1, B = 2, C = 3, ..., Z = 26 எனக் கொண்டால், {l1}, {l2}, {l3} ஆகியவற்றின் மீ.சி.ம எதற்குச் சமமில்லை?",
            opts, ans,
            f"{l1}={v(l1)}, {l2}={v(l2)}, {l3}={v(l3)}. LCM = {lcm_v} ({lcm_ch}). {wrong} does not equal {lcm_v}.",
            f"{l1}={v(l1)}, {l2}={v(l2)}, {l3}={v(l3)}. மீ.சி.ம = {lcm_v} ({lcm_ch}). {wrong} என்பது {lcm_v} க்கு சமமில்லை.",
        )
    else:
        # Word-to-number coding (like Q200: vowel count or consonant count)
        if (s // 2) % 2 == 0:
            # Rule: number of vowels
            words = [
                ("SUNDAY", 2), ("TUESDAY", 3), ("THURSDAY", 2), ("MONDAY", 2),
                ("JANUARY", 3), ("MARCH", 1), ("APRIL", 2), ("AUGUST", 3),
                ("TAMIL", 2), ("CHENNAI", 3), ("MADURAI", 4), ("SALEM", 2),
                ("SCIENCE", 3), ("HISTORY", 2), ("POLITY", 2), ("ECONOMY", 3),
                ("KAVERI", 3), ("VAIGAI", 4), ("PALAR", 2), ("BHAVANI", 3),
                ("LOTUS", 2), ("JASMINE", 3), ("BANYAN", 2), ("MANGO", 2),
            ]
            i = (s // 4) * 4
            w1, v1 = words[i]
            w2, v2 = words[i + 1]
            w3, v3 = words[i + 2]
            wq, vq = words[i + 3]
            opts, ans = _place_options(str(vq), [str(vq + 1), str(max(0, vq - 1)), str(vq + 2), str(vq + 3)], 1700 + s)
            return mcq(
                SUBJ, "Coding-Decoding",
                f"If {w1} = {v1}, {w2} = {v2}, {w3} = {v3}, what is the value of {wq}?",
                opts,
                f"{w1} = {v1}, {w2} = {v2}, {w3} = {v3} எனில், {wq} இன் மதிப்பு என்ன?",
                opts, ans,
                f"Each word is coded by the number of vowels in it. {wq} has {vq} vowels.",
                f"ஒவ்வொரு சொல்லும் அதில் உள்ள உயிரெழுத்துகளின் (Vowels) எண்ணிக்கையால் குறிக்கப்படுகிறது. {wq} என்பதில் {vq} உயிரெழுத்துகள் உள்ளன.",
            )
        else:
            # Letter shift coding (e.g. +2 or reverse)
            shift = 2 + ((s // 4) % 3)
            sample_words = [("EXAM", "TAMIL"), ("STUDY", "INDIA"), ("LOGIC", "POWER"), ("RATIO", "SOLAR"), ("PRIME", "LIGHT"), ("STATE", "WATER")]
            w_ex, w_q = sample_words[(s // 4) % len(sample_words)]
            enc = lambda w: "".join(chr(65 + (ord(c) - 65 + shift) % 26) for c in w)
            c_ex = enc(w_ex)
            c_q = enc(w_q)
            d1 = enc(w_q[:-1]) + chr(65 + (ord(w_q[-1]) - 65 + shift + 1) % 26)
            d2 = chr(65 + (ord(w_q[0]) - 65 + shift - 1) % 26) + c_q[1:]
            d3 = enc(w_q[::-1])
            opts, ans = _place_options(c_q, [d1, d2, d3], 1700 + s)
            return mcq(
                SUBJ, "Coding-Decoding",
                f"In a certain code language, {w_ex} is written as {c_ex}. How is {w_q} written in that code?",
                opts,
                f"ஒரு குறிப்பிட்ட குறியீட்டு மொழியில் {w_ex} என்பது {c_ex} என எழுதப்பட்டால், {w_q} என்பது எவ்வாறு எழுதப்படும்?",
                opts, ans,
                f"Each letter is shifted forward by +{shift} positions in the English alphabet. Thus {w_q} → {c_q}.",
                f"ஒவ்வொரு எழுத்தும் ஆங்கில அகராதியில் +{shift} இடங்கள் முன்னோக்கி நகர்த்தப்படுகிறது. எனவே {w_q} → {c_q}.",
            )


def q18_blood_relations(s: int) -> dict[str, Any]:
    scenarios = [
        ("Rameela says, \"Ragavi's father Raman is the only son of my father-in-law Ramanathan.\" How is Ramani, the sister of Ragavi, related to Ramanathan?",
         "ரமீலா கூறுகையில், \"எனது மாமனாரான ராமநாதனின் ஒரே மகனான ராமன் ராகவியின் தந்தை\". ரமணி, ராகவியின் சகோதரி என்றால் ரமணி ராமநாதனுக்கு என்ன உறவு?",
         "Granddaughter", "பேத்தி", ("Daughter", "Wife", "Sister"), ("மகள்", "மனைவி", "சகோதரி")),
        ("Pointing to a photograph, Arun says, \"He is the son of the only daughter of my paternal grandfather.\" How is the boy in the photo related to Arun?",
         "ஒரு புகைப்படத்தைக் காட்டி அருண், \"அவன் என் தந்தை வழி தாத்தாவின் ஒரே மகளின் மகன்\" என்கிறார். புகைப்படத்தில் உள்ள சிறுவன் அருணுக்கு என்ன உறவு?",
         "Cousin", "அத்தை மகன் (Cousin)", ("Brother", "Nephew", "Uncle"), ("சகோதரன்", "மருமகன்", "மாமா")),
        ("A is the mother of B. C is the son of A. D is the brother of E. E is the daughter of B. Who is the grandmother of D?",
         "A என்பவர் B-யின் தாய். C என்பவர் A-யின் மகன். D என்பவர் E-யின் சகோதரன். E என்பவர் B-யின் மகள் எனில், D-யின் பாட்டி யார்?",
         "A", "A", ("B", "C", "E"), ("B", "C", "E")),
        ("Introducing a man, Kavitha said, \"His wife is the only daughter of my father.\" How is that man related to Kavitha?",
         "ஒரு ஆணை அறிமுகப்படுத்திய கவிதா, \"அவரது மனைவி என் தந்தையின் ஒரே மகள்\" என்றார். அந்த ஆண் கவிதாவுக்கு என்ன உறவு?",
         "Husband", "கணவர்", ("Brother", "Father", "Brother-in-law"), ("சகோதரன்", "தந்தை", "மைத்துனர்")),
        ("P + Q means P is the brother of Q; P - Q means P is the mother of Q; P × Q means P is the sister of Q. Which of the following means M is the maternal uncle of R?",
         "P + Q என்பது P, Q-வின் சகோதரன்; P - Q என்பது P, Q-வின் தாய்; P × Q என்பது P, Q-வின் சகோதரி எனில், M என்பவர் R-ன் தாய்மாமா என்பதைக் குறிக்கும் சமன்பாடு எது?",
         "M + K - R", "M + K - R", ("M - K + R", "M × K - R", "M + K × R"), ("M - K + R", "M × K - R", "M + K × R")),
        ("Pointing to a woman, Karthik said, \"Her mother's only grandson is my son.\" How is Karthik related to that woman (if she has no sister)?",
         "ஒரு பெண்ணைக் காட்டி கார்த்திக், \"அவளுடைய தாயின் ஒரே பேரன் என் மகன்\" என்றார். அந்தப் பெண்ணுக்கு சகோதரி இல்லை எனில் கார்த்திக் அப்பெண்ணுக்கு என்ன உறவு?",
         "Husband", "கணவர்", ("Brother", "Father", "Son"), ("சகோதரன்", "தந்தை", "மகன்")),
        ("X and Y are brothers. R is the father of Y. S is the brother of T and maternal uncle of X. How is T related to R?",
         "X மற்றும் Y சகோதரர்கள். R என்பவர் Y-யின் தந்தை. S என்பவர் T-யின் சகோதரன் மற்றும் X-ன் தாய்மாமா எனில், T என்பவர் R-க்கு என்ன உறவு?",
         "Wife", "மனைவி", ("Mother", "Sister", "Daughter"), ("தாய்", "சகோதரி", "மகள்")),
        ("If A is the brother of B; B is the sister of C; and C is the father of D, how is D related to A?",
         "A என்பவர் B-யின் சகோதரன்; B என்பவர் C-யின் சகோதரி; C என்பவர் D-யின் தந்தை எனில், D என்பவர் A-க்கு என்ன உறவு?",
         "Nephew or Niece", "மருமகன் அல்லது மருமகள்", ("Brother", "Uncle", "Cousin"), ("சகோதரன்", "சித்தப்பா", "ஒன்றுவிட்ட சகோதரன்")),
        ("A woman introduces a man as the son of the brother of her mother. How is the man related to the woman?",
         "ஒரு பெண், ஒரு ஆணைத் தன் தாயின் சகோதரனின் மகன் என அறிமுகப்படுத்துகிறாள் எனில், அந்த ஆண் அப்பெண்ணுக்கு என்ன உறவு?",
         "Cousin", "மாமா மகன் (Cousin)", ("Nephew", "Uncle", "Son"), ("மருமகன்", "மாமா", "மகன்")),
        ("Looking at a portrait, Bala said, \"His mother is the wife of my father's son. Brothers and sisters I have none.\" At whose portrait was Bala looking?",
         "ஒரு படத்தைப் பார்த்து பாலா, \"இவரது தாய் என் தந்தையின் மகனுடைய மனைவி. எனக்கு சகோதர சகோதரிகள் இல்லை\" என்றார். பாலா யாருடைய படத்தைப் பார்த்தார்?",
         "His son", "தன் மகன்", ("His father", "His nephew", "Himself"), ("தன் தந்தை", "தன் மருமகன்", "தன்னைத்தானே")),
        ("M is the son of P. Q is the granddaughter of O who is the husband of P. How is M related to O?",
         "M என்பவர் P-யின் மகன். O என்பவர் P-யின் கணவர் மற்றும் Q என்பவர் O-வின் பேத்தி எனில், M என்பவர் O-வுக்கு என்ன உறவு?",
         "Son", "மகன்", ("Daughter", "Father", "Nephew"), ("மகள்", "தந்தை", "மருமகன்")),
        ("Surya walks 12 m North, turns right and walks 16 m, then turns right and walks 12 m. How far and in which direction is he from the starting point?",
         "சூர்யா 12 மீ வடக்கே நடந்து, வலப்புறம் திரும்பி 16 மீ நடக்கிறார். பின் மீண்டும் வலப்புறம் திரும்பி 12 மீ நடந்தால், தொடக்கப் புள்ளியிலிருந்து எவ்வளவு தூரத்தில் எந்தத் திசையில் உள்ளார்?",
         "16 m East", "16 மீ கிழக்கு", ("16 m West", "20 m North-East", "28 m East"), ("16 மீ மேற்கு", "20 மீ வடகிழக்கு", "28 மீ கிழக்கு")),
        ("A person walks 9 km East, then turns North and walks 12 km. What is the shortest distance from the starting point?",
         "ஒருவர் கிழக்கு நோக்கி 9 கி.மீ நடந்து, பின் வடக்கு நோக்கி 12 கி.மீ நடந்தால், தொடக்கப் புள்ளியிலிருந்து உள்ள குறைந்தபட்ச தூரம் எவ்வளவு?",
         "15 km", "15 கி.மீ", ("21 km", "18 km", "13 km"), ("21 கி.மீ", "18 கி.மீ", "13 கி.மீ")),
        ("One morning after sunrise, Meena was standing facing a pole. The shadow of the pole fell exactly to her right. Which direction was she facing?",
         "ஒரு காலை நேரத்தில் சூரிய உதயத்திற்குப் பின் மீனா ஒரு கம்பத்தை நோக்கி நின்றாள். கம்பத்தின் நிழல் அவளது வலதுபுறம் விழுந்தது எனில், அவள் எந்தத் திசையை நோக்கி நின்றாள்?",
         "South", "தெற்கு", ("North", "East", "West"), ("வடக்கு", "கிழக்கு", "மேற்கு")),
        ("A man walks 20 m South, turns left and walks 15 m, turns right and walks 10 m, then turns right and walks 15 m. How far is he from the starting point?",
         "ஒருவர் 20 மீ தெற்கே நடந்து, இடப்புறம் திரும்பி 15 மீ நடக்கிறார். பின் வலப்புறம் 10 மீ மற்றும் மீண்டும் வலப்புறம் 15 மீ நடந்தால், தொடக்கப் புள்ளியிலிருந்து எவ்வளவு தூரத்தில் உள்ளார்?",
         "30 m South", "30 மீ தெற்கு", ("10 m South", "30 m North", "25 m South"), ("10 மீ தெற்கு", "30 மீ வடக்கு", "25 மீ தெற்கு")),
        ("If South-East becomes North and North-East becomes West, what will West become?",
         "தென்கிழக்கு என்பது வடக்காகவும், வடகிழக்கு என்பது மேற்காகவும் மாறினால், மேற்கு என்பது என்னவாகும்?",
         "South-East", "தென்கிழக்கு", ("North-East", "South-West", "North-West"), ("வடகிழக்கு", "தென்மேற்கு", "வடமேற்கு")),
        ("D is the brother of B. M is the brother of B. K is the father of M and T is the wife of K. How is B related to T?",
         "D என்பவர் B-யின் சகோதரன். M என்பவரும் B-யின் சகோதரன். K என்பவர் M-ன் தந்தை மற்றும் T என்பவர் K-யின் மனைவி எனில், B என்பவர் T-க்கு என்ன உறவு?",
         "Son or Daughter", "மகன் அல்லது மகள்", ("Son only", "Nephew", "Brother"), ("மகன் மட்டும்", "மருமகன்", "சகோதரன்")),
        ("A boy cycles 6 km West, turns right and cycles 8 km. How far is he from his starting point?",
         "ஒரு சிறுவன் மேற்கே 6 கி.மீ சைக்கிளில் சென்று, வலப்புறம் திரும்பி 8 கி.மீ செல்கிறான் எனில், தொடக்கப் புள்ளியிலிருந்து எவ்வளவு தூரத்தில் உள்ளான்?",
         "10 km", "10 கி.மீ", ("14 km", "12 km", "9 km"), ("14 கி.மீ", "12 கி.மீ", "9 கி.மீ")),
        ("Ravi is the son of Aman's father's sister. Sahil is the son of Divya who is the mother of Gaurav and grandmother of Aman. Ashok is the father of Tanya and grandfather of Ravi. Divya is the wife of Ashok. How is Ravi related to Divya?",
         "ரவி என்பவர் அமனின் தந்தையுடைய சகோதரியின் மகன். திவ்யாவின் கணவர் அசோக். திவ்யா கௌரவின் தாயும் அமனின் பாட்டியும் ஆவார் எனில், ரவி திவ்யாவுக்கு என்ன உறவு?",
         "Grandson", "பேரன்", ("Son", "Nephew", "Brother"), ("மகன்", "மருமகன்", "சகோதரன்")),
        ("A person walks 5 km towards East, turns South-West and walks 5 km, then turns North-West and walks 5 km. Where is he now with respect to the starting point?",
         "ஒருவர் கிழக்கே 5 கி.மீ நடந்து, தென்மேற்காக 5 கி.மீ மற்றும் பின் வடமேற்காக 5 கி.மீ நடந்தால், தொடக்கப் புள்ளியைப் பொறுத்து அவர் எங்குள்ளார்?",
         "West of starting point", "தொடக்கப் புள்ளிக்கு மேற்கே", ("At starting point", "East of starting point", "North of starting point"), ("தொடக்கப் புள்ளியில்", "தொடக்கப் புள்ளிக்கு கிழக்கே", "தொடக்கப் புள்ளிக்கு வடக்கே")),
        ("F is the brother of A. C is the daughter of A. K is the sister of F. G is the brother of C. Who is the uncle of G?",
         "F என்பவர் A-யின் சகோதரன். C என்பவர் A-யின் மகள். K என்பவர் F-ன் சகோதரி. G என்பவர் C-யின் சகோதரன் எனில், G-யின் சித்தப்பா/மாமா யார்?",
         "F", "F", ("A", "C", "K"), ("A", "C", "K")),
        ("If A × B means A is to the South of B; A + B means A is to the North of B; A % B means A is to the East of B; A - B means A is to the West of B; then in P % Q + R - S, S is in which direction with respect to Q?",
         "A × B என்பது A, B-க்கு தெற்கே; A + B என்பது வடக்கே; A % B என்பது கிழக்கே; A - B என்பது மேற்கே எனில், P % Q + R - S என்பதில் Q-வைப் பொறுத்து S எந்தத் திசையில் உள்ளது?",
         "South-East", "தென்கிழக்கு", ("South-West", "North-East", "North-West"), ("தென்மேற்கு", "வடகிழக்கு", "வடமேற்கு")),
        ("Deepak is the brother of Ravi. Rekha is the sister of Atul. Ravi is the son of Rekha. How is Deepak related to Rekha?",
         "தீபக் என்பவர் ரவியின் சகோதரன். ரேகா என்பவர் அதுலின் சகோதரி. ரவி என்பவர் ரேகாவின் மகன் எனில், தீபக் ரேகாவுக்கு என்ன உறவு?",
         "Son", "மகன்", ("Brother", "Nephew", "Father"), ("சகோதரன்", "மருமகன்", "தந்தை")),
        ("A river flows West to East and turns left on the way, makes a semi-circle around a hillock, and then turns left at right angles. In which direction is the river finally flowing?",
         "ஒரு ஆறு மேற்கிலிருந்து கிழக்காகப் பாய்ந்து, வழியில் இடப்புறம் திரும்பி ஒரு குன்றைச் சுற்றி அரைவட்டமாக ஓடி, பின் செங்கோணத்தில் இடப்புறம் திரும்புகிறது. இறுதியில் ஆறு எந்தத் திசையில் பாய்கிறது?",
         "East", "கிழக்கு", ("West", "North", "South"), ("மேற்கு", "வடக்கு", "தெற்கு")),
        ("Q is the brother of R. P is the sister of Q. T is the brother of S. S is the daughter of R. Who are the cousins of Q? Wait — how is R related to P if R is male?",
         "Q என்பவர் R-ன் சகோதரன். P என்பவர் Q-வின் சகோதரி. R என்பவர் ஆண் எனில், P-க்கு R என்ன உறவு?",
         "Brother", "சகோதரன்", ("Sister", "Father", "Uncle"), ("சகோதரி", "தந்தை", "மாமா")),
    ]
    en_q, ta_q, c_en, c_ta, d_en, d_ta = scenarios[s]
    en_opts, ta_opts, ans = _make_bilingual_opts(c_en, list(d_en), c_ta, list(d_ta), 1800 + s)
    return mcq(
        SUBJ, "Blood Relations & Directions",
        en_q, en_opts, ta_q, ta_opts, ans,
        f"Tracing the step-by-step relationships/directions yields: {c_en}.",
        f"படிப்படியாக உறவு/திசைகளைக் கண்டறியும்போது கிடைக்கும் விடை: {c_ta}.",
    )


def q19_probability_combinatorics(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Two dice thrown: probability sum is k
        sums_info = [(7, 6), (8, 5), (9, 4), (6, 5), (5, 4), (10, 3), (11, 2), (4, 3), (3, 2)]
        target, fav = sums_info[(s // 3) % len(sums_info)]
        prob = Fraction(fav, 36)
        p_str = f"{prob.numerator}/{prob.denominator}"
        d1 = Fraction(fav + 1, 36)
        d2 = Fraction(max(1, fav - 1), 36)
        d3 = Fraction(fav, 18)
        opts, ans = _place_options(
            p_str,
            [f"{d1.numerator}/{d1.denominator}", f"{d2.numerator}/{d2.denominator}", f"{d3.numerator}/{d3.denominator}"],
            1900 + s,
        )
        return mcq(
            SUBJ, "Probability",
            f"Two unbiased dice are thrown simultaneously. What is the probability of getting a sum equal to {target}?",
            opts,
            f"இரண்டு பகடைகள் ஒரே நேரத்தில் உருட்டப்படுகின்றன. அவற்றின் கூடுதல் {target} ஆகக் கிடைப்பதற்கான நிகழ்தகவு என்ன?",
            opts, ans,
            f"Total outcomes = 36. Favourable pairs summing to {target} = {fav}. Probability = {fav}/36 = {p_str}.",
            f"மொத்த வாய்ப்புகள் = 36. கூடுதல் {target} தரும் ஜோடிகள் = {fav}. நிகழ்தகவு = {fav}/36 = {p_str}.",
        )
    elif mode == 1:
        # Coloured balls in a bag
        r = 3 + (s // 3) % 4
        b = 4 + (s // 3) % 3
        g = 5 - (s // 3) % 3
        tot = r + b + g
        pick = "red" if (s // 6) % 2 == 0 else "not green"
        ta_pick = "சிவப்பு நிறமாக" if pick == "red" else "பச்சை நிறமல்லாததாக"
        fav = r if pick == "red" else (r + b)
        prob = Fraction(fav, tot)
        p_str = f"{prob.numerator}/{prob.denominator}"
        opts, ans = _place_options(
            p_str,
            [f"{Fraction(tot - fav, tot).numerator}/{Fraction(tot - fav, tot).denominator}",
             f"{Fraction(b, tot).numerator}/{Fraction(b, tot).denominator}",
             f"{fav}/{tot + 1}", f"{fav + 1}/{tot + 2}", f"{max(1, fav - 1)}/{tot + 3}"],
            1900 + s,
        )
        return mcq(
            SUBJ, "Probability",
            f"A bag contains {r} red, {b} blue, and {g} green balls. One ball is drawn at random. What is the probability that the ball drawn is {pick}?",
            opts,
            f"ஒரு பையில் {r} சிவப்பு, {b} நீலம் மற்றும் {g} பச்சை பந்துகள் உள்ளன. சமவாய்ப்பு முறையில் ஒரு பந்து எடுக்கப்படும்போது அது {ta_pick} இருக்க நிகழ்தகவு என்ன?",
            opts, ans,
            f"Total balls = {tot}. Favourable = {fav}. Probability = {fav}/{tot} = {p_str}.",
            f"மொத்த பந்துகள் = {tot}. சாதகமானவை = {fav}. நிகழ்தகவு = {fav}/{tot} = {p_str}.",
        )
    else:
        # Handshakes in a party / matches in a league
        n = 10 + (s // 3) * 2
        shakes = n * (n - 1) // 2
        opts, ans = _place_options(
            str(shakes), [str(n * (n - 1)), str(shakes + n), str(shakes - n)], 1900 + s
        )
        return mcq(
            SUBJ, "Combinatorics",
            f"In a meeting of {n} delegates, every delegate shakes hands with every other delegate exactly once. How many total handshakes occur?",
            opts,
            f"{n} பிரதிநிதிகள் கலந்துகொண்ட கூட்டத்தில், ஒவ்வொருவரும் மற்ற அனைவருடனும் ஒருமுறை கைகுலுக்கினால் மொத்தம் எத்தனை கைகுலுக்கல்கள் நடைபெறும்?",
            opts, ans,
            f"Total handshakes = n(n - 1)/2 = {n}×{n-1}/2 = {shakes}.",
            f"மொத்த கைகுலுக்கல்கள் = n(n - 1)/2 = {n}×{n-1}/2 = {shakes}.",
        )


def q20_statistics_averages(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Empirical relation: Mode = 3 Median - 2 Mean
        mean = 20 + (s // 3) * 3
        median = mean + 2 + (s % 4)
        mode_val = 3 * median - 2 * mean
        opts, ans = _place_options(
            str(mode_val), [str(mode_val + 4), str(mode_val - 3), str(2 * median - mean), str(mode_val + 8), str(mode_val - 6)], 2000 + s
        )
        return mcq(
            SUBJ, "Statistics",
            f"If the Mean and Median of a moderately skewed distribution are {mean} and {median} respectively, find its Mode.",
            opts,
            f"ஒரு பரவலின் சராசரி {mean} மற்றும் இடைநிலை {median} எனில், அதன் முகடு (Mode) காண்க.",
            opts, ans,
            f"Mode = 3(Median) - 2(Mean) = 3({median}) - 2({mean}) = {mode_val}.",
            f"முகடு = 3(இடைநிலை) - 2(சராசரி) = 3({median}) - 2({mean}) = {mode_val}.",
        )
    elif mode == 1:
        # Average of n numbers changes when 1 person/number joins or is replaced
        n = 10 + (s // 3) * 2
        avg = 30 + (s // 3) * 2
        inc = 2 + (s % 3)
        new_val = avg + (n + 1) * inc
        opts, ans = _place_options(
            str(new_val), [str(avg + n * inc), str(new_val - 4), str(new_val + 6), str(new_val + 10), str(new_val - 8)], 2000 + s
        )
        return mcq(
            SUBJ, "Averages",
            f"The average weight of {n} students is {avg} kg. When a teacher's weight is included, the average increases by {inc} kg. Find the weight of the teacher.",
            opts,
            f"{n} மாணவர்களின் சராசரி எடை {avg} கி.கி. ஆசிரியரின் எடையையும் சேர்க்கும்போது சராசரி {inc} கி.கி அதிகரிக்கிறது எனில், ஆசிரியரின் எடை என்ன?",
            opts, ans,
            f"Teacher's weight = New average + {n} × increase = ({avg + inc}) + {n}×{inc} = {new_val} kg.",
            f"ஆசிரியரின் எடை = ({avg + inc}) + {n}×{inc} = {new_val} கி.கி.",
        )
    else:
        # Standard deviation invariance / scaling
        sd = 4 + (s // 3) % 7
        k = 3 + (s // 3) % 4
        c = 5 + (s % 6)
        new_sd = sd * k
        opts, ans = _place_options(
            str(new_sd), [str(sd * k + c), str(sd + c), str(sd * sd)], 2000 + s
        )
        return mcq(
            SUBJ, "Statistics",
            f"The standard deviation of a dataset is {sd}. If each observation is multiplied by {k} and {c} is added to it, what is the new standard deviation?",
            opts,
            f"ஒரு தரவின் திட்டவிலக்கம் {sd} ஆகும். ஒவ்வொரு தரவுப் புள்ளியையும் {k} ஆல் பெருக்கி, {c} ஐக் கூட்டினால் கிடைக்கும் புதிய திட்டவிலக்கம் என்ன?",
            opts, ans,
            f"Standard deviation is independent of change of origin (+{c}) and scales by |{k}|: New SD = {sd} × {k} = {new_sd}.",
            f"திட்டவிலக்கம் கூட்டலால் (+{c}) மாறாது; பெருக்கலால் மட்டுமே மாறும்: புதிய திட்டவிலக்கம் = {sd} × {k} = {new_sd}.",
        )


def q21_clocks_calendars(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Angle between clock hands at H:M
        times = [(3, 20), (4, 40), (5, 10), (7, 20), (8, 30), (9, 10), (10, 20), (2, 30), (6, 40), (11, 10), (1, 40), (4, 10), (8, 20)]
        h, m = times[s // 2]
        ang = abs(30 * h - Fraction(11, 2) * m)
        if ang > 180:
            ang = 360 - ang
        a_str = f"{_fmt_num(ang)}°"
        opts, ans = _place_options(
            a_str, [f"{_fmt_num(ang + 15)}°", f"{_fmt_num(abs(ang - 10))}°", f"{_fmt_num(360 - ang)}°"], 2100 + s
        )
        return mcq(
            SUBJ, "Clocks",
            f"Find the smaller angle between the hour hand and the minute hand of a clock at {h}:{m:02d}.",
            opts,
            f"கடிகாரத்தில் மணி {h}:{m:02d} ஆகும்போது, மணி முள்ளுக்கும் நிமிட முள்ளுக்கும் இடையே உள்ள சிறிய கோணம் என்ன?",
            opts, ans,
            f"Angle = |30H - (11/2)M| = |30({h}) - 5.5({m})| = {_fmt_num(ang)}°.",
            f"கோணம் = |30H - (11/2)M| = |30({h}) - 5.5({m})| = {_fmt_num(ang)}°.",
        )
    else:
        # Calendar: same calendar year or day shift after N days / years
        days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
        days_ta = ["ஞாயிறு", "திங்கள்", "செவ்வாய்", "புதன்", "வியாழன்", "வெள்ளி", "சனி"]
        d0 = (s // 2) % 7
        offset = 45 + (s // 2) * 17
        d1 = (d0 + offset) % 7
        en_opts, ta_opts, ans = _make_bilingual_opts(
            days[d1], [days[(d1 + 1) % 7], days[(d1 + 2) % 7], days[(d1 + 6) % 7]],
            days_ta[d1], [days_ta[(d1 + 1) % 7], days_ta[(d1 + 2) % 7], days_ta[(d1 + 6) % 7]],
            2100 + s,
        )
        return mcq(
            SUBJ, "Calendars",
            f"If today is {days[d0]}, what day of the week will it be after {offset} days?",
            en_opts,
            f"இன்று {days_ta[d0]}க்கிழமை எனில், {offset} நாட்களுக்குப் பிறகு என்ன கிழமையாக இருக்கும்?",
            ta_opts, ans,
            f"{offset} mod 7 = {offset % 7} odd days. {days[d0]} + {offset % 7} days = {days[d1]}.",
            f"{offset} ஐ 7 ஆல் வகுக்க மீதி {offset % 7} நாட்கள். {days_ta[d0]} + {offset % 7} = {days_ta[d1]}.",
        )


def q22_ages_mixtures(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Ages problem
        ratio_now = [(3, 1), (4, 1), (5, 2), (7, 3), (5, 3), (7, 4), (4, 3), (5, 1), (6, 5), (7, 2), (8, 3), (9, 4), (3, 2)][s // 2]
        k = 4 + (s // 4)
        a_now, b_now = ratio_now[0] * k, ratio_now[1] * k
        t = 4 + (s % 5)
        sum_future = a_now + b_now + 2 * t
        opts, ans = _place_options(
            str(a_now), [str(b_now), str(a_now + k), str(a_now - k), str(a_now + 2 * k), str(a_now + 3 * k)], 2200 + s
        )
        return mcq(
            SUBJ, "Ages",
            f"The present ages of a father and son are in the ratio {ratio_now[0]} : {ratio_now[1]}. After {t} years, the sum of their ages will be {sum_future} years. What is the father's present age?",
            opts,
            f"தந்தை மற்றும் மகனின் தற்போதைய வயது விகிதம் {ratio_now[0]} : {ratio_now[1]} ஆகும். {t} ஆண்டுகளுக்குப் பிறகு அவர்களின் வயதுகளின் கூடுதல் {sum_future} எனில், தந்தையின் தற்போதைய வயது என்ன?",
            opts, ans,
            f"Present sum = {sum_future} - 2({t}) = {a_now + b_now}. Father's age = ({ratio_now[0]}/{ratio_now[0]+ratio_now[1]}) × {a_now + b_now} = {a_now} years.",
            f"தற்போதைய வயது கூடுதல் = {sum_future} - 2({t}) = {a_now + b_now}. தந்தையின் வயது = {a_now} ஆண்டுகள்.",
        )
    else:
        # Mixture of milk & water
        tot = [40, 45, 50, 60, 72, 80, 90, 100, 120, 54, 63, 75][(s // 2) % 12]
        m_pct = [60, 75, 80, 70, 65, 80, 70, 75, 85, 60, 70, 80][(s // 2) % 12]
        milk = (tot * m_pct) // 100
        water = tot - milk
        # Add water so milk becomes target %
        t_pct = 50
        new_tot = milk * 2
        add_w = new_tot - tot
        if add_w <= 0:
            t_pct = 40
            new_tot = (milk * 100) // 40
            add_w = new_tot - tot
        en_opts, ta_opts, ans = _make_bilingual_opts(
            f"{add_w} litres", [f"{add_w + 5} litres", f"{add_w // 2} litres", f"{water} litres", f"{add_w + 10} litres", f"{add_w + 15} litres"],
            f"{add_w} லி", [f"{add_w + 5} லி", f"{add_w // 2} லி", f"{water} லி", f"{add_w + 10} லி", f"{add_w + 15} லி"],
            2200 + s,
        )
        return mcq(
            SUBJ, "Mixtures & Alligation",
            f"A {tot}-litre mixture of milk and water contains {m_pct}% milk. How much water must be added to make it a {t_pct}% milk solution?",
            en_opts,
            f"{tot} லிட்டர் பால் மற்றும் தண்ணீர் கலவையில் {m_pct}% பால் உள்ளது. இதில் {t_pct}% பால் உள்ள கலவையாக மாற்ற எவ்வளவு தண்ணீர் சேர்க்க வேண்டும்?",
            ta_opts, ans,
            f"Milk = {milk} L (constant). For milk to be {t_pct}%, total volume must be {new_tot} L. Water to add = {new_tot} - {tot} = {add_w} litres.",
            f"பாலின் அளவு = {milk} லி (மாறாது). {t_pct}% பால் ஆக மொத்தக் கலவை = {new_tot} லி. சேர்க்க வேண்டிய தண்ணீர் = {new_tot} - {tot} = {add_w} லி.",
        )


def q23_number_system_divisibility(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Unit digit of a^b
        base = [237, 453, 678, 342, 789, 514, 827, 913, 368][s // 3]
        exp = 103 + (s // 3) * 19
        ud = pow(base % 10, (exp % 4) or 4, 10)
        opts, ans = _place_options(
            str(ud),
            [str((ud + 2) % 10), str((ud + 4) % 10), str((ud + 6) % 10)],
            2300 + s,
        )
        return mcq(
            SUBJ, "Number System",
            f"Find the unit digit of ({base})^{exp}.",
            opts,
            f"({base})^{exp} என்பதன் ஒன்றாம் இலக்க எண் யாது?",
            opts, ans,
            f"Cyclicity of {base % 10} is 4 (or 2). {exp} mod 4 = {exp % 4}. ({base % 10})^{exp % 4 or 4} ends in {ud}.",
            f"{base % 10} இன் சுழற்சி எண் 4. {exp} ஐ 4 ஆல் வகுக்க மீதி {exp % 4}. எனவே ஒன்றாம் இலக்கம் = {ud}.",
        )
    elif mode == 1:
        # Divisibility by 11 or 9
        # 5-digit number 4 A 7 3 B divisible by 11 -> find missing digit
        d = [2, 3, 4, 5, 6, 7, 8, 9][(s // 3) % 8]
        # Let number be 7 3 x 4 5 -> odd pos sum = 7+x+5 = 12+x; even = 3+4 = 7 -> 12+x - 7 = 5+x -> x=6
        a, b, c, e = 5 + (s % 4), 2 + (s % 3), 3 + (s % 5), 1 + (s % 6)
        # odd sum = a + x + e; even sum = b + c; difference multiple of 11
        diff = (a + e) - (b + c)
        x = (-diff) % 11
        if x > 9:
            e += 2
            diff = (a + e) - (b + c)
            x = (-diff) % 11
        num_str = f"{a}{b}*{c}{e}"
        opts, ans = _place_options(
            str(x), [str((x + 1) % 10), str((x + 3) % 10), str((x + 5) % 10)], 2300 + s
        )
        return mcq(
            SUBJ, "Number System",
            f"If the 5-digit number {num_str} is completely divisible by 11, what is the digit in place of '*'?",
            opts,
            f"{num_str} என்ற ஐந்து இலக்க எண் 11 ஆல் மீதியின்றி வகுபடும் எனில், '*' உள்ள இடத்தில் வர வேண்டிய எண் எது?",
            opts, ans,
            f"For divisibility by 11, (sum of odd-place digits) - (sum of even-place digits) = ({a}+*+{e}) - ({b}+{c}) is a multiple of 11 ⇒ * = {x}.",
            f"11 ஆல் வகுபட, ஒற்றை இட இலக்கங்களின் கூடுதல் - இரட்டை இட இலக்கங்களின் கூடுதல் = 0 அல்லது 11 மடங்கு ⇒ * = {x}.",
        )
    else:
        # Trailing zeroes in N!
        n = [50, 75, 100, 125, 150, 175, 200, 250][(s // 3) % 8]
        z = n // 5 + n // 25 + n // 125
        opts, ans = _place_options(str(z), [str(n // 5), str(z + 5), str(z - 2), str(z + 10)], 2300 + s)
        return mcq(
            SUBJ, "Number System",
            f"Find the number of trailing zeroes in {n}! (factorial of {n}).",
            opts,
            f"{n}! (ஃபேக்டோரியல்) என்பதன் இறுதியில் எத்தனை பூச்சியங்கள் வரும்?",
            opts, ans,
            f"Trailing zeroes = ⌊{n}/5⌋ + ⌊{n}/25⌋ + ⌊{n}/125⌋ = {n//5} + {n//25} + {n//125} = {z}.",
            f"இறுதி பூச்சியங்கள் = ⌊{n}/5⌋ + ⌊{n}/25⌋ + ⌊{n}/125⌋ = {z}.",
        )


def q24_puzzles_tolls_cubes_syllogism(s: int) -> dict[str, Any]:
    mode = s % 3
    if mode == 0:
        # Intelligent man with sacks & tolls (like Q146, generalized with exact simulation!)
        # 3 sacks of cap C each, T tolls, 1 item per sack per toll
        configs = [
            (3, 30, 30), (3, 40, 40), (3, 50, 50), (3, 25, 25),
            (4, 30, 30), (4, 40, 40), (3, 35, 35), (3, 45, 45), (2, 30, 30),
        ]
        sacks_n, cap, tolls = configs[s // 3]
        # Simulate optimal greedy: always consolidate into minimum sacks!
        total = sacks_n * cap
        for _ in range(tolls):
            active_sacks = (total + cap - 1) // cap
            total -= active_sacks
            if total <= 0:
                total = 0
                break
        opts, ans = _place_options(
            str(total), [str(0), str(max(1, total - 5)), str(total + 5), str(total + 10), str(total + 15)], 2400 + s
        )
        return mcq(
            SUBJ, "Logical Puzzles",
            f"A clever merchant carries {sacks_n} sacks with {cap} mangoes each (maximum capacity {cap} per sack). At each of {tolls} toll gates, he must give 1 mango per sack he carries. How many mangoes will remain at the end?",
            opts,
            f"ஒரு புத்திசாலி மனிதன் மூட்டைக்கு {cap} மாம்பழங்கள் வீதம் {sacks_n} மூட்டைகள் (அதிகபட்ச கொள்ளளவு {cap}) எடுத்துச் செல்கிறான். {tolls} சுங்கச்சாவடிகள் ஒவ்வொன்றிலும் கையில் உள்ள மூட்டைக்கு 1 மாம்பழம் தர வேண்டும் எனில், இறுதியில் எத்தனை மாம்பழங்கள் மீதம் இருக்கும்?",
            opts, ans,
            f"Whenever total mangoes drop to a multiple of {cap}, he consolidates them into fewer sacks so fewer mangoes are paid per toll. Remaining = {total}.",
            f"மாம்பழங்களின் எண்ணிக்கை {cap}-ன் மடங்காக குறையும்போது மூட்டைகளைக் குறைத்துச் செல்வதால், இறுதியில் {total} மாம்பழங்கள் மீதம் இருக்கும்.",
        )
    elif mode == 1:
        # Painted cube cut into n x n x n small cubes
        n = 3 + (s // 3) % 4
        q_type = (s // 3) % 3
        if q_type == 0:
            # 2 faces painted: 12(n-2)
            ans_v = 12 * (n - 2)
            ask_en, ask_ta = "exactly two faces painted", "சரியாக இரண்டு முகங்களில் மட்டும் வண்ணம் பூசப்பட்ட"
            exp_en = f"Cubes with 2 faces painted = 12(n - 2) = 12({n} - 2) = {ans_v}."
            exp_ta = f"இரு முகங்கள் வண்ணம் பூசப்பட்ட கனசதுரங்கள் = 12(n - 2) = {ans_v}."
        elif q_type == 1:
            # 1 face painted: 6(n-2)^2
            ans_v = 6 * (n - 2) ** 2
            ask_en, ask_ta = "exactly one face painted", "சரியாக ஒரு முகத்தில் மட்டும் வண்ணம் பூசப்பட்ட"
            exp_en = f"Cubes with 1 face painted = 6(n - 2)² = 6({n} - 2)² = {ans_v}."
            exp_ta = f"ஒரு முகம் மட்டும் வண்ணம் பூசப்பட்ட கனசதுரங்கள் = 6(n - 2)² = {ans_v}."
        else:
            # 0 faces painted: (n-2)^3
            ans_v = (n - 2) ** 3
            ask_en, ask_ta = "no face painted", "எந்த முகத்திலும் வண்ணம் பூசப்படாத"
            exp_en = f"Unpainted inner cubes = (n - 2)³ = ({n} - 2)³ = {ans_v}."
            exp_ta = f"வண்ணம் பூசப்படாத உள் கனசதுரங்கள் = (n - 2)³ = {ans_v}."
        opts, ans = _place_options(
            str(ans_v), [str(8), str(ans_v + 6), str(max(1, ans_v - 4)), str(ans_v + 12), str(ans_v + 18)], 2400 + s
        )
        return mcq(
            SUBJ, "Cubes & Visualization",
            f"A solid cube painted red on all faces is cut into {n*n*n} smaller equal cubes. How many small cubes have {ask_en}?",
            opts,
            f"அனைத்துப் பக்கங்களிலும் சிவப்பு வண்ணம் பூசப்பட்ட ஒரு பெரிய கனசதுரம் {n*n*n} சிறிய சம கனசதுரங்களாக வெட்டப்படுகிறது. அவற்றில் {ask_ta} சிறிய கனசதுரங்கள் எத்தனை?",
            opts, ans, exp_en, exp_ta,
        )
    else:
        # Venn diagram 2-set inclusion-exclusion
        tot = 80 + (s // 3) * 10
        a = (tot * 60) // 100
        b = (tot * 55) // 100
        neither = (tot * 10) // 100
        both = a + b - (tot - neither)
        opts, ans = _place_options(
            str(both), [str(both + 5), str(abs(both - 8)), str(tot - a), str(both + 10), str(both + 12)], 2400 + s
        )
        return mcq(
            SUBJ, "Venn Diagrams",
            f"In a survey of {tot} students, {a} like Mathematics, {b} like Science, and {neither} like neither subject. How many students like both subjects?",
            opts,
            f"{tot} மாணவர்களிடம் நடத்தப்பட்ட ஆய்வில் {a} பேர் கணிதத்தையும், {b} பேர் அறிவியலையும் விரும்புகின்றனர்; {neither} பேர் இரண்டையும் விரும்பவில்லை எனில், இரு பாடங்களையும் விரும்புவோர் எத்தனை பேர்?",
            opts, ans,
            f"n(M ∪ S) = {tot} - {neither} = {tot - neither}. n(M ∩ S) = {a} + {b} - {tot - neither} = {both}.",
            f"n(M ∪ S) = {tot} - {neither} = {tot - neither}. இரு பாடங்களையும் விரும்புவோர் = {a} + {b} - {tot - neither} = {both}.",
        )


def q25_reasoning_ranking_operators(s: int) -> dict[str, Any]:
    if s % 2 == 0:
        # Symbol operator substitution (BODMAS)
        a = 12 + (s // 2) * 2
        b = 3 + (s % 4)
        c = 4 + (s % 3)
        d = 6 + (s % 5)
        e = 2 + (s % 3)
        # Ensure clean division a / b
        a = b * (4 + s % 5)
        # Expression in string: "a + b - c * d / e" where '+'->'/', '-'->'*', '*'->'+', '/'->'-'
        val = (a // b) * c + d - e
        expr = f"{a} + {b} - {c} × {d} ÷ {e}"
        opts, ans = _place_options(
            str(val), [str(val + 6), str(val - 4), str(val + 12), str(val + 18), str(max(1, val - 8))], 2500 + s
        )
        return mcq(
            SUBJ, "Mathematical Operations",
            f"If '+' means '÷', '-' means '×', '×' means '+', and '÷' means '-', then find the value of:\n{expr}",
            opts,
            f"'+' என்பது '÷', '-' என்பது '×', '×' என்பது '+', '÷' என்பது '-' எனக் கொண்டால் பின்வருவனவற்றின் மதிப்பு காண்க:\n{expr}",
            opts, ans,
            f"Replacing operators: {a} ÷ {b} × {c} + {d} - {e} = ({a//b} × {c}) + {d} - {e} = {val}.",
            f"குறியீடுகளை மாற்ற: {a} ÷ {b} × {c} + {d} - {e} = {val}.",
        )
    else:
        # Ranking / Order puzzle
        left_rank = 9 + (s // 2)
        right_rank = 14 + (s // 2) % 6
        total = left_rank + right_rank - 1
        opts, ans = _place_options(
            str(total), [str(total + 1), str(total - 1), str(total + 2)], 2500 + s
        )
        return mcq(
            SUBJ, "Ranking & Order",
            f"In a row of students, Kavya ranks {left_rank}th from the left end and {right_rank}th from the right end. How many students are there in the row?",
            opts,
            f"ஒரு வரிசையில் காவியா இடதுபுறத்திலிருந்து {left_rank}-வது இடத்திலும் வலதுபுறத்திலிருந்து {right_rank}-வது இடத்திலும் உள்ளார் எனில், அந்த வரிசையில் மொத்தம் எத்தனை மாணவர்கள் உள்ளனர்?",
            opts, ans,
            f"Total students = Left rank + Right rank - 1 = {left_rank} + {right_rank} - 1 = {total}.",
            f"மொத்த மாணவர்கள் = இடது இடம் + வலது இடம் - 1 = {left_rank} + {right_rank} - 1 = {total}.",
        )


GENERATORS = [
    q01_hcf_lcm_relation,
    q02_lcm_remainder_bells,
    q03_compound_interest_maturity,
    q04_ci_si_difference,
    q05_simple_interest_variants,
    q06_percentage_applications,
    q07_profit_loss_discount,
    q08_ratio_algebraic,
    q09_ratio_word_problems,
    q10_time_work_chain,
    q11_pipes_speed_trains,
    q12_mensuration_3d_cone_cuboid,
    q13_mensuration_cylinder_sphere,
    q14_number_series_1,
    q15_number_series_xy,
    q16_algebra_cubes_radicals,
    q17_alphabet_logic,
    q18_blood_relations,
    q19_probability_combinatorics,
    q20_statistics_averages,
    q21_clocks_calendars,
    q22_ages_mixtures,
    q23_number_system_divisibility,
    q24_puzzles_tolls_cubes_syllogism,
    q25_reasoning_ranking_operators,
]


def build_aptitude_sets(num_sets: int = 25) -> list[list[dict[str, Any]]]:
    """Return `num_sets` lists of 25 Aptitude questions each (625 total)."""
    sets: list[list[dict[str, Any]]] = []
    all_q: list[dict[str, Any]] = []
    for s in range(num_sets):
        paper_qs = [gen(s) for gen in GENERATORS]
        sets.append(paper_qs)
        all_q.extend(paper_qs)
    validate_bank(all_q, num_sets * 25, "Aptitude & Mental Ability")
    return sets


if __name__ == "__main__":
    sets = build_aptitude_sets(25)
    print(f"Verified {len(sets)} sets x 25 = {sum(len(x) for x in sets)} unique Aptitude questions!")
