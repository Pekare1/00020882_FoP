"""
============================================================
  Gratitude Practices and Positive Daily Outlook Assessment
============================================================
  WEB VERSION — Streamlit
  Deploy: push to GitHub, connect to share.streamlit.io

  Variable types used:
    int, str, float, list, tuple, dict, bool, set, frozenset, range
============================================================
"""

import streamlit as st
import json
import csv
import os
import re
import io
from datetime import datetime
from typing import Optional

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG  (must be first Streamlit call)
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Gratitude Assessment",
    page_icon="🌿",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,600;1,400&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #F4EFE6;
    font-family: 'DM Sans', sans-serif;
}
[data-testid="stAppViewContainer"] > .main { background: transparent; }
[data-testid="stHeader"] { background: transparent; }
section[data-testid="stSidebar"] { display: none; }
.block-container { padding-top: 1.6rem; padding-bottom: 4rem; max-width: 780px; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #253D30 0%, #162619 60%, #324F41 100%);
    border-radius: 18px;
    padding: 42px 38px 36px;
    margin-bottom: 1.8rem;
    position: relative;
    overflow: hidden;
    box-shadow: 0 6px 30px rgba(20,38,25,.22);
}
.hero::after {
    content:"🌿"; font-size:128px;
    position:absolute; right:-8px; top:-18px;
    opacity:.09; line-height:1; pointer-events:none;
}
.hero-label {
    font-size:.73rem; color:#6FAD82; letter-spacing:.13em;
    text-transform:uppercase; margin:0 0 10px;
}
.hero-title {
    font-family:'Cormorant Garamond',serif;
    font-size:2.4rem; font-weight:300; color:#E6DCC8; line-height:1.2; margin:0;
}
.hero-title em { font-style:italic; color:#A5C4AF; }

/* ── Cards ── */
.card {
    background:#FDFAF3;
    border:1px solid #DDD4BF;
    border-radius:14px;
    padding:24px 28px;
    margin-bottom:1.1rem;
    box-shadow:0 2px 10px rgba(0,0,0,.04);
}
.card-title {
    font-family:'Cormorant Garamond',serif;
    font-size:1.18rem; font-weight:600; color:#253D30; margin-bottom:4px;
}
.card-body { font-size:.87rem; color:#527060; margin:4px 0 0; line-height:1.6; }

/* ── Section label ── */
.slabel {
    display:block; font-size:.72rem; font-weight:500;
    letter-spacing:.11em; text-transform:uppercase;
    color:#789E87; margin-bottom:.9rem;
}

/* ── Progress bar ── */
.pb-bg {
    background:#DDD4BF; border-radius:100px;
    height:6px; overflow:hidden; margin-bottom:4px;
}
.pb-fill {
    background:linear-gradient(90deg,#789E87,#253D30);
    height:100%; border-radius:100px;
}
.pb-label { font-size:.77rem; color:#789E87; text-align:right; }

/* ── Question card ── */
.qcard {
    background:#FDFAF3;
    border-left:3px solid #789E87;
    border-radius:0 11px 11px 0;
    padding:15px 19px 11px;
    margin-bottom:.25rem;
    box-shadow:0 2px 8px rgba(0,0,0,.04);
}
.qnum { font-size:.69rem; font-weight:500; letter-spacing:.1em;
    text-transform:uppercase; color:#789E87; margin-bottom:4px; }
.qtext {
    font-family:'Cormorant Garamond',serif;
    font-size:1.05rem; color:#1E2E22; line-height:1.45; margin:0;
}

/* ── Result card ── */
.rcard {
    background:linear-gradient(135deg,#253D30 0%,#162619 100%);
    border-radius:18px; padding:40px; text-align:center;
    box-shadow:0 8px 30px rgba(20,38,25,.25); margin:1.1rem 0 1.5rem;
}
.r-emoji { font-size:3.4rem; margin-bottom:11px; }
.r-state {
    font-family:'Cormorant Garamond',serif;
    font-size:1.75rem; font-weight:300; color:#E6DCC8; margin-bottom:5px;
}
.r-score { font-size:.83rem; color:#789E87; letter-spacing:.07em; margin-bottom:14px; }
.r-desc  { font-size:.92rem; color:#A5C4AF; line-height:1.65;
    max-width:470px; margin:0 auto; }

/* ── Widget tweaks ── */
div[data-testid="stRadio"] label {
    font-family:'DM Sans',sans-serif !important;
    font-size:.91rem !important; color:#2E4435 !important;
}
div[data-testid="stRadio"] > div { gap:.22rem !important; }

.stTextInput input {
    border:1px solid #C5BCAA !important; border-radius:10px !important;
    background:#FDFAF3 !important; font-family:'DM Sans',sans-serif !important;
    font-size:.92rem !important; color:#1E2E22 !important; padding:10px 13px !important;
}
.stTextInput input:focus {
    border-color:#789E87 !important;
    box-shadow:0 0 0 3px rgba(120,158,135,.15) !important;
}
div.stButton > button {
    background:linear-gradient(135deg,#253D30,#324F41) !important;
    color:#E6DCC8 !important; border:none !important; border-radius:11px !important;
    font-family:'DM Sans',sans-serif !important; font-size:.88rem !important;
    font-weight:500 !important; padding:11px 26px !important;
    letter-spacing:.04em !important;
    box-shadow:0 4px 12px rgba(37,61,48,.24) !important;
}
div.stButton > button:hover {
    box-shadow:0 6px 18px rgba(37,61,48,.34) !important;
}
.stDownloadButton > button {
    background:#FDFAF3 !important; color:#253D30 !important;
    border:1.5px solid #789E87 !important; border-radius:11px !important;
    font-family:'DM Sans',sans-serif !important; font-weight:500 !important;
}
label[data-testid="stWidgetLabel"] {
    font-family:'DM Sans',sans-serif !important;
    font-size:.86rem !important; color:#527060 !important;
    font-weight:500 !important; letter-spacing:.03em !important;
}
div[data-testid="stAlert"] { border-radius:11px !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# VARIABLE TYPE DEMONSTRATION  (same as original)
# ─────────────────────────────────────────────────────────────────────────────
_SUPPORTED_FORMATS: frozenset = frozenset({"txt", "csv", "json"})  # frozenset
_VALID_MENU_OPTIONS: set      = {"1", "2", "3"}                    # set
_MAX_SCORE_PER_Q: float       = 4.0                                # float
_PROGRAM_VERSION: str         = "1.0"                              # str
_SCORE_LEVELS: range          = range(0, 61, 12)                   # range

# ─────────────────────────────────────────────────────────────────────────────
# QUESTIONS  (identical to original Flask app)
# ─────────────────────────────────────────────────────────────────────────────
QUESTIONS: list = [
    {
        "text": "How often do you take a moment to think about things you are thankful for?",
        "options": [
            ("Every day", 0),
            ("Several times a week", 1),
            ("Once a week", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "Does expressing gratitude improve your mood during difficult days?",
        "options": [
            ("Strongly improves", 0),
            ("Somewhat improves", 1),
            ("Neutral", 2),
            ("Rarely helps", 3),
            ("No effect at all", 4),
        ],
    },
    {
        "text": "How often do you acknowledge small everyday pleasures (a warm drink, sunshine, a kind word)?",
        "options": [
            ("Very often", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "Do you keep a gratitude journal or write down things you appreciate?",
        "options": [
            ("Daily", 0),
            ("Several times a week", 1),
            ("Occasionally", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "How often do you sincerely thank other people for their help or kindness?",
        "options": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Almost never", 4),
        ],
    },
    {
        "text": "When you wake up in the morning, how often do you feel thankful for the new day?",
        "options": [
            ("Almost every morning", 0),
            ("Most mornings", 1),
            ("Some mornings", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "When something goes right for you, how often do you pause to feel grateful for it?",
        "options": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "How often do you feel a genuine sense of appreciation for the people in your life?",
        "options": [
            ("Very often", 0),
            ("Often", 1),
            ("Occasionally", 2),
            ("Rarely", 3),
            ("Almost never", 4),
        ],
    },
    {
        "text": "When facing a setback, how quickly can you find something to still be grateful for?",
        "options": [
            ("Very quickly", 0),
            ("Fairly quickly", 1),
            ("With some effort", 2),
            ("With a lot of effort", 3),
            ("I cannot find anything", 4),
        ],
    },
    {
        "text": "How often do you reflect on your personal growth and feel grateful for your progress?",
        "options": [
            ("Daily", 0),
            ("Weekly", 1),
            ("Monthly", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "Do you believe that regularly practising gratitude has a positive effect on your mood?",
        "options": [
            ("Strongly agree", 0),
            ("Agree", 1),
            ("Neutral", 2),
            ("Disagree", 3),
            ("Strongly disagree", 4),
        ],
    },
    {
        "text": "How often do you share something positive or uplifting with the people close to you?",
        "options": [
            ("Very often", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "How often do you remind yourself of things that went well when you are feeling low?",
        "options": [
            ("Always", 0),
            ("Often", 1),
            ("Sometimes", 2),
            ("Rarely", 3),
            ("Never", 4),
        ],
    },
    {
        "text": "How often do you feel a sense of abundance (having enough) rather than lack in your life?",
        "options": [
            ("Very often", 0),
            ("Often", 1),
            ("Occasionally", 2),
            ("Rarely", 3),
            ("Almost never", 4),
        ],
    },
    {
        "text": "How optimistic do you generally feel about what tomorrow will bring?",
        "options": [
            ("Very optimistic", 0),
            ("Optimistic", 1),
            ("Neutral", 2),
            ("Pessimistic", 3),
            ("Very pessimistic", 4),
        ],
    },
]

# ─────────────────────────────────────────────────────────────────────────────
# SCORING TABLE  (identical to original)
# ─────────────────────────────────────────────────────────────────────────────
SCORE_TABLE: list = [
    (0,  11, "Very High Gratitude Level",
     "You have an outstanding gratitude practice. Your positive daily outlook strongly supports your overall well-being. Keep it up!",
     "#2ecc71"),
    (12, 23, "High Gratitude Level — Good Practice",
     "You maintain a strong and consistent gratitude habit. Continue these daily practices and you will keep reaping the benefits.",
     "#27ae60"),
    (24, 35, "Moderate Gratitude — Add Short Reflections",
     "You show a moderate level of gratitude. Adding a short daily reflection (e.g. three things you are thankful for each evening) could boost your well-being.",
     "#f39c12"),
    (36, 47, "Low Gratitude — Introduce Simple Daily Exercises",
     "Your gratitude practice is limited. Try a gratitude journal, or pause each morning to name one thing you appreciate. Small steps matter.",
     "#e67e22"),
    (48, 60, "Very Low Gratitude — Consider Structured Support",
     "You currently experience very little sense of gratitude in daily life. A structured positive-psychology programme or professional support may help you rebuild a more appreciative outlook.",
     "#e74c3c"),
]

# Emoji map per band
BAND_EMOJI: tuple = ("🌸", "🌿", "🍃", "🌱", "🌑")

TOTAL_Q: int = len(QUESTIONS)    # int
MAX_SCORE: int = TOTAL_Q * 4    # int  (15 * 4 = 60)

# ─────────────────────────────────────────────────────────────────────────────
# VALIDATION  (identical logic to original)
# ─────────────────────────────────────────────────────────────────────────────

def validate_name(name: str) -> bool:
    """Letters, hyphens, apostrophes, spaces only. Returns bool."""
    pattern: str = r"^[a-zA-Z][a-zA-Z\-' ]*$"
    return bool(re.match(pattern, name.strip()))


def validate_date_of_birth(dob: str) -> bool:
    """DD/MM/YYYY, must be real past date. Returns bool."""
    try:
        parsed: datetime = datetime.strptime(dob.strip(), "%d/%m/%Y")
        return parsed < datetime.now()
    except ValueError:
        return False


def validate_student_id(sid: str) -> bool:
    """Digits only, min 5 digits. Returns bool."""
    clean: str = sid.strip()
    return clean.isdigit() and len(clean) >= 5


def validate_all_fields(surname: str, given_name: str,
                        dob: str, student_id: str) -> dict:
    """
    Run all field validations.
    Uses a for loop over field specs and a while loop for DOB retry.
    Returns dict of {field: error_message}. Empty dict = all valid.
    """
    errors: dict = {}

    # ── for loop: validate name fields ──────────────────────────────────────
    fields_to_check: list = [
        ("surname",    surname,    validate_name,
         "Surname must contain only letters, hyphens, apostrophes, or spaces."),
        ("given_name", given_name, validate_name,
         "Given name must contain only letters, hyphens, apostrophes, or spaces."),
        ("student_id", student_id, validate_student_id,
         "Student ID must be digits only, minimum 5 digits."),
    ]
    for field, value, validator, message in fields_to_check:
        if not value.strip():
            errors[field] = "This field is required."
        elif not validator(value):
            errors[field] = message

    # ── while loop: validate DOB with retry counter ──────────────────────────
    dob_valid: bool = False
    dob_attempts: int = 0
    while dob_attempts < 3 and not dob_valid:
        if dob.strip():
            dob_valid = validate_date_of_birth(dob)
        dob_attempts += 1

    if not dob.strip():
        errors["dob"] = "This field is required."
    elif not dob_valid:
        errors["dob"] = "Please enter a valid past date in DD/MM/YYYY format."

    return errors


# ─────────────────────────────────────────────────────────────────────────────
# SCORING
# ─────────────────────────────────────────────────────────────────────────────

def get_psychological_state(score: int) -> tuple:
    """Return (name, description, colour, emoji, band_index). Uses if/elif/else."""
    if score < 0:
        return ("Invalid", "Score cannot be negative.", "#999", "❓", 0)
    elif score > MAX_SCORE:
        return ("Invalid", "Score exceeds maximum.", "#999", "❓", 0)
    else:
        for i, (low, high, name, desc, colour) in enumerate(SCORE_TABLE):
            if low <= score <= high:
                return (name, desc, colour, BAND_EMOJI[i], i)
    return ("Unknown", "No matching category.", "#999", "❓", 0)


# ─────────────────────────────────────────────────────────────────────────────
# PERSISTENCE  (same logic as original, adapted for in-memory download)
# ─────────────────────────────────────────────────────────────────────────────

def build_result_dict(info: dict, answers: list) -> dict:
    """Build the complete result dict (mirrors original Flask results route)."""
    total_score: int   = 0
    for ans in answers:
        total_score += ans["points"]

    max_score: int     = MAX_SCORE
    percentage: float  = round((total_score / max_score) * 100, 1)
    timestamp: str     = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    state_name: str
    state_desc: str
    state_colour: str
    state_emoji: str
    band_idx: int
    state_name, state_desc, state_colour, state_emoji, band_idx = get_psychological_state(total_score)

    return {
        "surname":     info["surname"],
        "given_name":  info["given_name"],
        "full_name":   f"{info['given_name']} {info['surname']}",
        "dob":         info["dob"],
        "student_id":  info["student_id"],
        "timestamp":   timestamp,
        "total_score": total_score,
        "max_score":   max_score,
        "percentage":  percentage,
        "state":       state_name,
        "description": state_desc,
        "colour":      state_colour,
        "emoji":       state_emoji,
        "band_index":  band_idx,
        "answered":    True,
        "answers":     answers,
    }


def to_json_bytes(result: dict) -> bytes:
    """Serialize result to JSON bytes for download."""
    return json.dumps(result, indent=4, ensure_ascii=False).encode("utf-8")


def to_csv_bytes(result: dict) -> bytes:
    """Serialize result to CSV bytes for download."""
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["Field", "Value"])
    writer.writerow(["Name",          result["full_name"]])
    writer.writerow(["Date of Birth", result["dob"]])
    writer.writerow(["Student ID",    result["student_id"]])
    writer.writerow(["Timestamp",     result["timestamp"]])
    writer.writerow(["Total Score",   result["total_score"]])
    writer.writerow(["Max Score",     result["max_score"]])
    writer.writerow(["Percentage",    result["percentage"]])
    writer.writerow(["Assessment",    result["state"]])
    writer.writerow([])
    writer.writerow(["Q#", "Question", "Answer", "Points"])
    for i, ans in enumerate(result["answers"], 1):
        writer.writerow([i, ans["question"], ans["answer"], ans["points"]])
    return buf.getvalue().encode("utf-8")


def to_txt_bytes(result: dict) -> bytes:
    """Serialize result to plain-text bytes for download."""
    lines: list = [
        "=" * 60,
        "  GRATITUDE PRACTICES ASSESSMENT - RESULTS",
        "=" * 60,
        f"Name         : {result['full_name']}",
        f"Date of Birth: {result['dob']}",
        f"Student ID   : {result['student_id']}",
        f"Completed at : {result['timestamp']}",
        f"Total Score  : {result['total_score']} / {result['max_score']}  ({result['percentage']}%)",
        f"Assessment   : {result['state']}",
        f"Description  : {result['description']}",
        "=" * 60,
        "",
        "ANSWERS:",
        "",
    ]
    for i, ans in enumerate(result["answers"], 1):
        lines.append(f"  Q{i}. {ans['question']}")
        lines.append(f"       Answer : {ans['answer']}  (points: {ans['points']})")
        lines.append("")
    return "\n".join(lines).encode("utf-8")


def parse_json_file(content: str) -> Optional[dict]:
    """Parse an uploaded JSON result file. Returns dict or None."""
    try:
        return json.loads(content)
    except Exception:
        return None


# ─────────────────────────────────────────────────────────────────────────────
# SESSION STATE INIT
# ─────────────────────────────────────────────────────────────────────────────

def init_state() -> None:
    defaults: dict = {
        "step":        "menu",   # menu | info | survey | result | load
        "user_info":   {},
        "answers":     [],       # list of answer dicts (same shape as Flask version)
        "current_q":   0,        # int — mirrors Flask session["current_q"]
        "result":      {},
        "loaded_data": {},
        "info_errors": {},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_state()


def go(step: str) -> None:
    st.session_state.step = step
    st.rerun()


# ─────────────────────────────────────────────────────────────────────────────
# HERO  (always shown)
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <p class="hero-label">Psychological State Survey · 4BUIS008C · WIUT</p>
  <h1 class="hero-title">Gratitude &amp;<br><em>Daily Outlook</em><br>Assessment</h1>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: MENU
# ─────────────────────────────────────────────────────────────────────────────
if st.session_state.step == "menu":
    st.markdown('<span class="slabel">Choose an option to begin</span>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="card">
          <div class="card-title">🌱 New Assessment</div>
          <div class="card-body">Fill in your details and answer 15 questions to receive your personalised gratitude report.</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Start New Assessment", key="btn_new"):
            st.session_state.user_info   = {}
            st.session_state.answers     = []
            st.session_state.current_q   = 0
            st.session_state.result      = {}
            st.session_state.info_errors = {}
            go("info")

    with col2:
        st.markdown("""
        <div class="card">
          <div class="card-title">📂 Load Results</div>
          <div class="card-body">Upload a previously saved JSON result file to view your previous assessment.</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Load Existing Results", key="btn_load"):
            st.session_state.loaded_data = {}
            go("load")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: INFO  (mirrors Flask /  + /start)
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "info":
    st.markdown('<span class="slabel">Step 1 of 3 — Your Details</span>',
                unsafe_allow_html=True)

    errs: dict = st.session_state.info_errors

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.markdown("*All fields are required.*")

    surname = st.text_input(
        "Surname",
        value=st.session_state.user_info.get("surname", ""),
        placeholder="e.g. Smith-Jones",
    )
    if errs.get("surname"):
        st.error(errs["surname"])

    given_name = st.text_input(
        "Given Name",
        value=st.session_state.user_info.get("given_name", ""),
        placeholder="e.g. Mary Ann",
    )
    if errs.get("given_name"):
        st.error(errs["given_name"])

    dob = st.text_input(
        "Date of Birth (DD/MM/YYYY)",
        value=st.session_state.user_info.get("dob", ""),
        placeholder="e.g. 15/03/2001",
    )
    if errs.get("dob"):
        st.error(errs["dob"])

    student_id = st.text_input(
        "Student ID (digits only, min 5)",
        value=st.session_state.user_info.get("student_id", ""),
        placeholder="e.g. 00020882",
    )
    if errs.get("student_id"):
        st.error(errs["student_id"])

    st.markdown("</div>", unsafe_allow_html=True)

    col_back, col_next = st.columns([1, 2])
    with col_back:
        if st.button("← Back", key="info_back"):
            st.session_state.info_errors = {}
            go("menu")
    with col_next:
        if st.button("Continue to Survey →", key="info_next"):
            validation_errors: dict = validate_all_fields(
                surname, given_name, dob, student_id
            )
            st.session_state.info_errors = validation_errors
            if not validation_errors:
                st.session_state.user_info = {
                    "surname":    surname.strip(),
                    "given_name": given_name.strip(),
                    "dob":        dob.strip(),
                    "student_id": student_id.strip(),
                }
                st.session_state.answers   = []
                st.session_state.current_q = 0
                go("survey")
            else:
                st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: SURVEY  (mirrors Flask /question)
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "survey":
    q_index: int = st.session_state.current_q

    # Guard: if somehow already finished, go to results
    if q_index >= TOTAL_Q:
        go("result_calc")

    answered_count: int = q_index
    pct: float = round(answered_count / TOTAL_Q * 100, 1)

    st.markdown('<span class="slabel">Step 2 of 3 — Questionnaire</span>',
                unsafe_allow_html=True)

    # Progress bar
    st.markdown(f"""
    <div>
      <div class="pb-bg">
        <div class="pb-fill" style="width:{pct:.0f}%"></div>
      </div>
      <div class="pb-label">Question {q_index + 1} of {TOTAL_Q}</div>
    </div><br>
    """, unsafe_allow_html=True)

    # Current question
    current_q: dict = QUESTIONS[q_index]
    option_labels: list = [opt[0] for opt in current_q["options"]]

    st.markdown(f"""
    <div class="qcard">
      <div class="qnum">Question {q_index + 1} of {TOTAL_Q}</div>
      <p class="qtext">{current_q['text']}</p>
    </div>""", unsafe_allow_html=True)

    choice_label: str = st.radio(
        label="Select your answer:",
        options=option_labels,
        key=f"q_{q_index}",
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col_back, col_next = st.columns([1, 2])

    with col_back:
        if st.button("← Previous", key="q_back", disabled=(q_index == 0)):
            # Go back one question and remove last answer
            st.session_state.current_q -= 1
            if st.session_state.answers:
                st.session_state.answers.pop()
            st.rerun()

    with col_next:
        btn_label: str = "Next Question →" if q_index < TOTAL_Q - 1 else "Submit Answers →"
        if st.button(btn_label, key="q_next"):
            # Find score for chosen label
            score_map: dict = {opt[0]: opt[1] for opt in current_q["options"]}
            chosen_score: int = score_map[choice_label]

            # Store answer (same structure as Flask version)
            answer_record: dict = {
                "question": current_q["text"],
                "answer":   choice_label,
                "points":   chosen_score,
            }

            answers: list = st.session_state.answers
            # If going forward on a new question, append; if revisiting, replace
            if q_index < len(answers):
                answers[q_index] = answer_record
            else:
                answers.append(answer_record)
            st.session_state.answers   = answers
            st.session_state.current_q = q_index + 1

            if st.session_state.current_q >= TOTAL_Q:
                # Calculate result and move to result page
                result: dict = build_result_dict(
                    st.session_state.user_info,
                    st.session_state.answers,
                )
                st.session_state.result = result
                go("result")
            else:
                st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: RESULT  (mirrors Flask /results)
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "result":
    result: dict = st.session_state.result
    if not result:
        go("menu")

    st.markdown('<span class="slabel">Step 3 of 3 — Your Results</span>',
                unsafe_allow_html=True)

    emoji: str      = result.get("emoji", "🌿")
    state: str      = result.get("state", "")
    score: int      = result.get("total_score", 0)
    max_sc: int     = result.get("max_score", MAX_SCORE)
    pct_val: float  = result.get("percentage", 0.0)
    desc: str       = result.get("description", "")
    colour: str     = result.get("colour", "#789E87")
    band_i: int     = result.get("band_index", 0)

    # Score band bounds for display
    low_b: int  = SCORE_TABLE[band_i][0]
    high_b: int = SCORE_TABLE[band_i][1]

    st.markdown(f"""
    <div class="rcard">
      <div class="r-emoji">{emoji}</div>
      <div class="r-state">{state}</div>
      <div class="r-score">
        Score: {score} / {max_sc} &nbsp;({pct_val}%)&nbsp;·&nbsp;Range: {low_b}–{high_b}
      </div>
      <div class="r-desc">{desc}</div>
    </div>""", unsafe_allow_html=True)

    st.markdown(f"""
    <div class="card">
      <div class="card-title">Assessment Summary</div>
      <div class="card-body">
        <b>Name:</b> {result.get('full_name','')}<br>
        <b>Date of Birth:</b> {result.get('dob','')}<br>
        <b>Student ID:</b> {result.get('student_id','')}<br>
        <b>Completed:</b> {result.get('timestamp','')}
      </div>
    </div>""", unsafe_allow_html=True)

    # All score bands reference
    with st.expander("📊 View All Score Bands"):
        for i, (lo, hi, nm, ds, col) in enumerate(SCORE_TABLE):
            marker: str = "  ← YOU  " if i == band_i else "         "
            st.markdown(
                f"`{marker}` `{lo:2d}–{hi:2d}` {BAND_EMOJI[i]} **{nm}**  \n"
                f"<span style='font-size:.85rem;color:#527060'>{ds}</span>",
                unsafe_allow_html=True,
            )

    # Individual answers
    with st.expander("📋 Review Your Answers"):
        for i, ans in enumerate(result.get("answers", []), 1):
            st.markdown(
                f"**Q{i}.** {ans['question']}\n\n"
                f"*→ {ans['answer']}* &nbsp; (points: {ans['points']})"
            )
            st.divider()

    # Download buttons
    st.markdown(
        '<span class="slabel" style="margin-top:1.4rem;display:block;">Save Your Results</span>',
        unsafe_allow_html=True,
    )
    safe: str     = result.get("full_name", "result").replace(" ", "_")
    sid: str      = result.get("student_id", "")
    fname: str    = f"result_{safe}_{sid}"

    col_j, col_c, col_t = st.columns(3)
    with col_j:
        st.download_button("⬇ JSON", data=to_json_bytes(result),
                           file_name=f"{fname}.json", mime="application/json")
    with col_c:
        st.download_button("⬇ CSV",  data=to_csv_bytes(result),
                           file_name=f"{fname}.csv",  mime="text/csv")
    with col_t:
        st.download_button("⬇ TXT",  data=to_txt_bytes(result),
                           file_name=f"{fname}.txt",  mime="text/plain")

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("↩ Start New Assessment", key="restart"):
        st.session_state.user_info   = {}
        st.session_state.answers     = []
        st.session_state.current_q   = 0
        st.session_state.result      = {}
        st.session_state.info_errors = {}
        go("menu")

# ─────────────────────────────────────────────────────────────────────────────
# PAGE: LOAD  (mirrors Flask /load)
# ─────────────────────────────────────────────────────────────────────────────
elif st.session_state.step == "load":
    st.markdown('<span class="slabel">Load a Previously Saved Result</span>',
                unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Upload your saved JSON result file",
        type=["json"],
        help="Only JSON files saved by this application are supported.",
    )

    if uploaded is not None:
        raw: str = uploaded.read().decode("utf-8", errors="replace")
        parsed: Optional[dict] = parse_json_file(raw)
        if parsed:
            st.session_state.loaded_data = parsed
        else:
            st.error("Could not read the JSON file. Make sure it was saved by this program.")

    loaded: dict = st.session_state.loaded_data
    if loaded:
        emoji_l: str   = loaded.get("emoji", "🌿")
        state_l: str   = loaded.get("state", "—")
        score_l        = loaded.get("total_score", "—")
        max_l          = loaded.get("max_score", MAX_SCORE)
        pct_l          = loaded.get("percentage", "—")
        desc_l: str    = loaded.get("description", "—")
        band_l: int    = loaded.get("band_index", 0)
        low_l: int     = SCORE_TABLE[band_l][0] if band_l < len(SCORE_TABLE) else 0
        high_l: int    = SCORE_TABLE[band_l][1] if band_l < len(SCORE_TABLE) else 0

        st.markdown(f"""
        <div class="rcard">
          <div class="r-emoji">{emoji_l}</div>
          <div class="r-state">{state_l}</div>
          <div class="r-score">Score: {score_l} / {max_l} &nbsp;({pct_l}%)&nbsp;·&nbsp;Range: {low_l}–{high_l}</div>
          <div class="r-desc">{desc_l}</div>
        </div>""", unsafe_allow_html=True)

        st.markdown(f"""
        <div class="card">
          <div class="card-title">Participant Details</div>
          <div class="card-body">
            <b>Name:</b> {loaded.get('full_name','—')}<br>
            <b>Date of Birth:</b> {loaded.get('dob','—')}<br>
            <b>Student ID:</b> {loaded.get('student_id','—')}<br>
            <b>Assessment Date:</b> {loaded.get('timestamp','—')}
          </div>
        </div>""", unsafe_allow_html=True)

        answers_l = loaded.get("answers", [])
        if answers_l:
            with st.expander("📋 View All Answers"):
                for i, ans in enumerate(answers_l, 1):
                    st.markdown(
                        f"**Q{i}.** {ans.get('question','')}\n\n"
                        f"*→ {ans.get('answer','')}* &nbsp; (points: {ans.get('points','')})"
                    )
                    st.divider()

    if st.button("← Back to Menu", key="load_back"):
        st.session_state.loaded_data = {}
        go("menu")

# ─────────────────────────────────────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<hr style="border:none;border-top:1px solid #DDD4BF;margin:3rem 0 1rem;">
<p style="text-align:center;font-size:.75rem;color:#A09078;font-family:'DM Sans',sans-serif;">
  Gratitude Practices &amp; Positive Daily Outlook Assessment · 4BUIS008C<br>
  Fundamentals of Programming · Westminster International University in Tashkent
</p>
""", unsafe_allow_html=True)
