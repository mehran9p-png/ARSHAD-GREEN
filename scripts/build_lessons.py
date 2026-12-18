"""Assemble lessons.js from immutable data/lessons.json and completed subject modules."""
import importlib
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

BASELINE_PATH = Path(
    "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/564e40fd-9fd8-4423-b082-8c224abb5052/scratch/baseline_guides.json"
)

SUBJECT_MODULES = [
    (5, "lessons_src.s5_finance"),
    (6, "lessons_src.s6_risk"),
    (7, "lessons_src.s7_accounting"),
    (4, "lessons_src.s4_economics"),
    (2, "lessons_src.s2_math"),
    (3, "lessons_src.s3_management"),
    (1, "lessons_src.s1_islam"),
    (0, "lessons_src.s0_language"),
]

BOOK_COUNTS = {0: 2, 1: 3, 2: 3, 3: 4, 4: 3, 5: 3, 6: 4, 7: 3}


def dump(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def validate_svg(path: Path):
    txt = path.read_text(encoding="utf-8")
    root = ET.fromstring(txt)
    assert root.tag.endswith("svg"), f"{path} root tag is not svg"
    has_title = any(el.tag.endswith("title") and (el.text or "").strip() for el in root.iter())
    assert has_title, f"{path} missing <title>"


def validate_guide(s_idx, lid, topic, qs, guide, strict=True):
    fig, title, alt, cap, chapter, lines = guide
    assert isinstance(title, str) and title.strip(), f"{topic}: empty title"
    assert isinstance(alt, str) and len(alt.strip()) > 10, f"{topic}: short alt"
    assert isinstance(cap, str) and len(cap.strip()) > 15, f"{topic}: short caption"
    assert isinstance(lines, list) and len(lines) >= 15, f"{topic}: too few lines"

    if isinstance(fig, str):
        fpath = ROOT / "figures" / fig
        assert fpath.is_file(), f"{topic}: missing hero figure {fpath}"
        if fpath.suffix == ".svg":
            validate_svg(fpath)
    else:
        assert not strict, f"{topic}: strict guide must specify explicit figure filename, got {fig!r}"

    inline_figs = []
    q_ids = {q["id"] for q in qs}
    c_plus = c_try = c_snare = c_key = c_check = c_eq = 0

    for idx, line in enumerate(lines):
        assert isinstance(line, str) and line.strip(), f"{topic} line {idx}: empty"
        if strict:
            for bad_tok in ("صبر کنید", "برای امتحان مستقیم", "؟ اگر کل سود"):
                assert bad_tok not in line, f"{topic} line {idx}: draft hesitation artifact {bad_tok!r}"
        if line.startswith("**"):
            continue
        ch = line[0]
        if ch == "§":
            parts = line[1:].split("|")
            assert len(parts) in (3, 4, 5), f"{topic} line {idx}: bad § fields: {line}"
            src, falt, fcap = parts[0], parts[1], parts[2]
            fpath = ROOT / "figures" / src
            assert fpath.is_file(), f"{topic}: missing inline figure {fpath}"
            if fpath.suffix == ".svg":
                validate_svg(fpath)
            assert len(falt.strip()) > 10, f"{topic}: short inline alt in {src}"
            assert len(fcap.strip()) > 15, f"{topic}: short inline cap in {src}"
            inline_figs.append(src)
        elif ch == "!":
            qid, *rest = line[1:].split("|")
            assert rest and rest[0].strip(), f"{topic}: empty snare body on {line}"
            assert qid in q_ids, f"{topic} (lid={lid}): snare {qid} not in topic questions"
            c_snare += 1
        elif ch == "+":
            c_plus += 1
        elif ch == "^":
            parts = line[1:].split("|")
            assert len(parts) >= 2 and parts[0].strip() and parts[1].strip(), f"{topic}: bad ^ line {line}"
            c_try += 1
        elif ch == "?":
            parts = line[1:].split("|")
            assert len(parts) >= 2 and parts[0].strip() and parts[1].strip(), f"{topic}: bad ? line {line}"
            c_check += 1
        elif ch == "*":
            c_key += 1
        elif ch in ("=", "&", "~"):
            c_eq += 1

    if strict:
        assert isinstance(chapter, list) and len(chapter) == BOOK_COUNTS[s_idx], (
            f"{topic}: expected {BOOK_COUNTS[s_idx]} book-chapter bullets, got {chapter!r}"
        )
        assert all(isinstance(x, str) and len(x.strip()) > 10 for x in chapter), f"{topic}: empty chapter bullet"
        assert c_plus >= 2, f"{topic}: expected >=2 worked examples (+), got {c_plus}"
        assert c_try >= 3, f"{topic}: expected >=3 exercises (^), got {c_try}"
        assert c_snare >= 2, f"{topic}: expected >=2 snares (!), got {c_snare}"
        assert c_key >= 1, f"{topic}: expected >=1 key box (*), got {c_key}"
        assert c_check >= 3, f"{topic}: expected >=3 self-checks (?), got {c_check}"
        if s_idx in (5, 6):
            assert 3 <= c_check <= 5, f"{topic}: Finance/Risk requires 3..5 (?) checks, got {c_check}"
        total_figs = 1 + len(inline_figs)
        if len(qs) >= 20:
            assert total_figs >= 2, f"{topic} ({len(qs)} Qs): needs >=2 figures, got {total_figs}"
        else:
            assert total_figs >= 1, f"{topic}: needs >=1 figure"


def main():
    bank = json.loads((ROOT / "data" / "bank.json").read_text(encoding="utf-8"))
    lessons = json.loads((ROOT / "data" / "lessons.json").read_text(encoding="utf-8"))
    baseline = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))

    Q = bank["Q"]
    lesson_names = list(lessons.keys())
    assert len(lesson_names) == 49
    qs_by_topic = {t: [q for q in Q if q["topic"] == t] for t in lesson_names}

    finance_guides = dict(baseline["FinanceGuides"])
    risk_guides = dict(baseline["RiskGuides"])
    study_books = dict(baseline["StudyBooks"])
    study_guides = dict(baseline["StudyGuides"])

    loaded_subjects = []
    for s_idx, mod_name in SUBJECT_MODULES:
        try:
            mod = importlib.import_module(mod_name)
        except ModuleNotFoundError:
            continue
        if hasattr(mod, "verify"):
            mod.verify()
        guides = mod.GUIDES
        expected_topics = [t for t in lesson_names if qs_by_topic[t][0]["s"] == s_idx]
        assert set(guides.keys()) == set(expected_topics), (
            f"{mod_name}: topic mismatch {set(guides.keys()) ^ set(expected_topics)}"
        )
        for t in expected_topics:
            lid = lesson_names.index(t)
            validate_guide(s_idx, lid, t, qs_by_topic[t], guides[t], strict=True)
            if s_idx == 5:
                finance_guides[t] = guides[t]
            elif s_idx == 6:
                risk_guides[t] = guides[t]
            else:
                study_guides[str(lid)] = guides[t]
        loaded_subjects.append((s_idx, mod_name, len(expected_topics)))

    # Validate non-strict baseline subjects as well
    for lid, t in enumerate(lesson_names):
        s_idx = qs_by_topic[t][0]["s"]
        if any(si == s_idx for si, _, _ in loaded_subjects):
            continue
        g = finance_guides[t] if s_idx == 5 else risk_guides[t] if s_idx == 6 else study_guides[str(lid)]
        validate_guide(s_idx, lid, t, qs_by_topic[t], g, strict=False)

    out_text = (
        f"const Lessons={dump(lessons)};\n"
        f"const FinanceGuides={dump(finance_guides)};\n"
        f"const RiskGuides={dump(risk_guides)};\n"
        f"const StudyBooks={dump(study_books)};\n"
        f"const StudyGuides={dump(study_guides)};\n"
    )
    (ROOT / "lessons.js").write_text(out_text, encoding="utf-8")

    # Word count summary
    def words(g):
        return sum(len(l.split()) for l in g[5])

    total_w = 0
    for lid, t in enumerate(lesson_names):
        s_idx = qs_by_topic[t][0]["s"]
        g = finance_guides[t] if s_idx == 5 else risk_guides[t] if s_idx == 6 else study_guides[str(lid)]
        total_w += words(g)

    print(
        f"Built lessons.js ({len(out_text)} bytes, {total_w} words). "
        f"Updated subjects: {[m[1] for m in loaded_subjects]}"
    )


if __name__ == "__main__":
    main()
