# -*- coding: utf-8 -*-
"""App configuration for the video engine (tools/video/vid.py and friends)."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]

APP_NAME = "חדו\"א 1"
COURSE_CODE = ""
SITE = "https://adirbuskila.github.io/calculus-1-quiz/"
BANK = "questions.json"
SIM_PATHS = ["tools/verify/needhelp"]

# same order, names and icons as course.config.json "needHelp" (the order course-ui.js shows). The guided levels are
# C01.. in every course, so a video id is the course letter + the level number: N03 = integration/C03.
COURSES = [
    ("ana_seq", "מבוא לאנליזה: סדרות וגבולות", "🔢"),
    ("ana_flim", "מבוא לאנליזה: פונקציות וגבולות", "🎯"),
    ("ana_cont", "מבוא לאנליזה: רציפות", "✏️"),
    ("investigation", "חקירת פונקציה", "📈"),
    ("recursive_seq", "סדרות רקורסיביות והתכנסות", "🔁"),
    ("integration", "בחירת שיטת אינטגרציה", "∫"),
    ("mvt_ineq", "אי-שוויונות עם משפט לגרנז׳", "⚖️"),
]
LETTER = {"S": "ana_seq", "L": "ana_flim", "C": "ana_cont", "I": "investigation", "R": "recursive_seq", "N": "integration", "M": "mvt_ineq"}

BONUS_GOAL = {}

SRC = ROOT / "courses"
REF = re.compile(r'"?bankId"?:\s*"([^"]+)"')   # the boss levels write it as a JSON key: "bankId": "24B-A-Q1"


def level_file(video_id):
    return SRC / LETTER[video_id[0]] / f"C{video_id[1:3]}.js"


def quiz_ids():
    """bank ids used by any guided-course quiz (level quizzes and the boss levels): never solved in a video"""
    return {m.group(1) for f in SRC.glob("*/*.js") for m in REF.finditer(f.read_text(encoding="utf-8"))}


def boss_ids():
    return quiz_ids()


def is_boss(video_id):
    f = level_file(video_id)
    return f.exists() and re.search(r"boss:\s*true", f.read_text(encoding="utf-8")) is not None


def level_goal(course, level_id):
    """level_id is the video id (I03) or the level id (C03)"""
    f = SRC / course / f"C{level_id[1:3]}.js"
    m = re.search(r'goal:\s*("(?:[^"\\]|\\.)*")', f.read_text(encoding="utf-8")) if f.exists() else None
    return json.loads(m.group(1)) if m else ""      # a JSON string: "\\tan" in the file is \tan
