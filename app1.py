"""
Use This
Commend to run this application 

pip install streamlit pandas
streamlit run app.py
"""

import json
from abc import ABC, abstractmethod
from pathlib import Path

import pandas as pd
import streamlit as st


# ----------------------------------------------------------------------------
# Data layer (same school_db.json format as the original script)
# ----------------------------------------------------------------------------
DB_FILE = Path("school_db.json")


def load_data() -> dict:
    data = {"student": [], "teacher": []}
    if DB_FILE.exists():
        try:
            content = DB_FILE.read_text()
            if content.strip():
                data = json.loads(content)
        except json.JSONDecodeError:
            pass
    data.setdefault("student", [])
    data.setdefault("teacher", [])
    return data


def save(data: dict) -> None:
    DB_FILE.write_text(json.dumps(data, indent=4))


# ----------------------------------------------------------------------------
# Domain layer (OOP structure kept, input() replaced by method arguments)
# ----------------------------------------------------------------------------
class Person(ABC):
    def __init__(self, data: dict):
        self.data = data

    @abstractmethod
    def register(self, **kwargs) -> tuple[bool, str]:
        pass

    @abstractmethod
    def get_all(self) -> list:
        pass

    @abstractmethod
    def get_role(self) -> str:
        pass

    @staticmethod
    def verify_email(email: str) -> bool:
        return "@" in email and "." in email


class Student(Person):
    def get_role(self) -> str:
        return "student"

    def get_all(self) -> list:
        return self.data["student"]

    def find(self, role_no: int):
        return next((s for s in self.data["student"] if s["role_no"] == role_no), None)

    def register(self, name, age, email, role_no) -> tuple[bool, str]:
        if not name.strip():
            return False, "Enter the student's name."
        if not self.verify_email(email):
            return False, "That email doesn't look right. Check the @ and the domain."
        if self.find(role_no):
            return False, f"Roll number {role_no} is already taken."
        self.data["student"].append(
            {
                "name": name.strip(),
                "age": age,
                "email": email.strip(),
                "role_no": role_no,
                "greades": [],  # key name kept so your old JSON still works
            }
        )
        save(self.data)
        return True, f"{name.strip()} is registered."

    def add_grade(self, role_no, subject, marks) -> tuple[bool, str]:
        student = self.find(role_no)
        if not student:
            return False, "Student not found."
        if not subject.strip():
            return False, "Enter a subject."
        student["greades"].append({"sub": subject.strip(), "makes": float(marks)})
        save(self.data)
        return True, f"Saved {subject.strip()}: {marks:g}"

    def delete(self, role_no) -> None:
        self.data["student"] = [s for s in self.data["student"] if s["role_no"] != role_no]
        save(self.data)

    @staticmethod
    def average(student: dict):
        marks = [g["makes"] for g in student.get("greades", [])]
        return sum(marks) / len(marks) if marks else None


class Teacher(Person):
    def get_role(self) -> str:
        return "teacher"

    def get_all(self) -> list:
        return self.data["teacher"]

    def find(self, teacher_id: int):
        return next((t for t in self.data["teacher"] if t["id"] == teacher_id), None)

    def register(self, name, age, email, sub, teacher_id) -> tuple[bool, str]:
        if not name.strip():
            return False, "Enter the teacher's name."
        if not self.verify_email(email):
            return False, "That email doesn't look right. Check the @ and the domain."
        if self.find(teacher_id):
            return False, f"Teacher ID {teacher_id} is already taken."
        self.data["teacher"].append(
            {
                "name": name.strip(),
                "age": age,
                "email": email.strip(),
                "id": teacher_id,
                "sub": sub.strip(),
            }
        )
        save(self.data)
        return True, f"{name.strip()} is registered."

    def delete(self, teacher_id) -> None:
        self.data["teacher"] = [t for t in self.data["teacher"] if t["id"] != teacher_id]
        save(self.data)


# ----------------------------------------------------------------------------
# Look and feel
# ----------------------------------------------------------------------------
st.set_page_config(page_title="Schoolhouse", page_icon="🍎", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&family=DM+Sans:wght@400;500;700&display=swap');

:root {
  --ink: #0F1A17;
  --board: #16231F;
  --board-2: #1F332D;
  --line: #2C453D;
  --chalk: #F2F0E6;
  --chalk-dim: #A9B8B0;
  --gold: #F2B632;
  --mint: #7FD1AE;
  --red: #E4572E;
}

html, body, [class*="css"], .stApp {
  font-family: 'DM Sans', sans-serif;
  color: var(--chalk);
}
.stApp { background: var(--ink); }
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 2rem; max-width: 1150px; }

h1, h2, h3 { font-family: 'DM Sans', sans-serif; letter-spacing: -0.01em; color: var(--chalk); }
label, .stMarkdown p, .stCaption { color: var(--chalk); }

/* Sidebar */
section[data-testid="stSidebar"] { background: var(--board); border-right: 1px solid var(--line); }
section[data-testid="stSidebar"] * { color: var(--chalk); }
.brand { font-family: 'Caveat', cursive; font-size: 2.3rem; font-weight: 700; color: var(--gold); line-height: 1; }
.brand-sub { color: var(--chalk-dim); font-size: 0.85rem; margin-bottom: 1.2rem; }

/* The chalkboard hero: the one memorable thing */
.board {
  background:
    radial-gradient(1200px 300px at 20% -20%, rgba(255,255,255,0.06), transparent 60%),
    var(--board);
  border: 10px solid #5A3E26;
  border-radius: 10px;
  box-shadow: inset 0 0 40px rgba(0,0,0,0.45), 0 10px 30px rgba(0,0,0,0.35);
  padding: 2rem 2.4rem 1.6rem;
  margin-bottom: 1.6rem;
  position: relative;
}
.board .chalk-title { font-family: 'Caveat', cursive; font-size: 3.6rem; font-weight: 700; line-height: 1; color: var(--chalk); }
.board .chalk-sub { font-family: 'Caveat', cursive; font-size: 1.6rem; color: var(--gold); margin-top: 0.3rem; }
.board .tray { position:absolute; right: 2rem; bottom: -18px; width: 140px; height: 10px; background:#7a5636; border-radius: 4px; }
.board .chalk-piece { position:absolute; right: 2.4rem; bottom: -8px; width: 38px; height: 9px; background: var(--chalk); border-radius: 3px; transform: rotate(-4deg); }

/* Stat cards */
.stat { background: var(--board); border: 1px solid var(--line); border-radius: 12px; padding: 1.1rem 1.3rem; }
.stat .n { font-size: 2.4rem; font-weight: 700; line-height: 1.1; }
.stat .l { color: var(--chalk-dim); font-size: 0.95rem; }
.stat.gold .n { color: var(--gold); }
.stat.mint .n { color: var(--mint); }
.stat.chalk .n { color: var(--chalk); }

/* Person card */
.person { background: var(--board); border: 1px solid var(--line); border-radius: 12px; padding: 1.2rem 1.4rem; }
.person .nm { font-size: 1.4rem; font-weight: 700; }
.person .meta { color: var(--chalk-dim); margin-top: 0.2rem; }
.avatar { width: 52px; height: 52px; border-radius: 50%; display:flex; align-items:center; justify-content:center;
          background: var(--gold); color: var(--ink); font-weight: 700; font-size: 1.3rem; margin-bottom: 0.7rem; }

/* Grade rows */
.grade { display:flex; justify-content: space-between; align-items:center; margin-top: 0.9rem; }
.grade .sub { font-weight: 500; }
.grade .score { color: var(--chalk-dim); }
.badge { display:inline-block; min-width: 2.2rem; text-align:center; padding: 0.1rem 0.55rem; border-radius: 999px; font-weight: 700; font-size: 0.85rem; margin-left: 0.6rem; }
.badge.hi { background: rgba(127,209,174,0.18); color: var(--mint); }
.badge.mid { background: rgba(242,182,50,0.18); color: var(--gold); }
.badge.lo { background: rgba(228,87,46,0.18); color: var(--red); }

/* Rank list */
.rank { display:flex; justify-content:space-between; padding: 0.7rem 0; border-bottom: 1px dashed var(--line); }
.rank:last-child { border-bottom: none; }

/* Widgets */
.stTabs [data-baseweb="tab-list"] { gap: 0.4rem; border-bottom: 1px solid var(--line); }
.stTabs [data-baseweb="tab"] { color: var(--chalk-dim); padding: 0.6rem 1rem; }
.stTabs [aria-selected="true"] { color: var(--gold) !important; }
.stTabs [data-baseweb="tab-highlight"] { background-color: var(--gold); }

.stTextInput input, .stNumberInput input, .stSelectbox div[data-baseweb="select"] > div {
  background: var(--board-2) !important; color: var(--chalk) !important; border: 1px solid var(--line) !important; border-radius: 8px !important;
}
div[data-testid="stForm"] { background: var(--board); border: 1px solid var(--line); border-radius: 12px; padding: 1.2rem; }

.stButton > button, .stFormSubmitButton > button {
  background: var(--gold); color: var(--ink); border: none; border-radius: 8px; font-weight: 700; padding: 0.55rem 1.3rem;
}
.stButton > button:hover, .stFormSubmitButton > button:hover { background: #ffc94d; color: var(--ink); }
.stButton > button:focus-visible, .stFormSubmitButton > button:focus-visible { outline: 2px solid var(--chalk); outline-offset: 2px; }

.stProgress > div > div > div > div { background-color: var(--gold); }
.stProgress > div > div > div { background-color: var(--board-2); }

div[data-testid="stDataFrame"] { border: 1px solid var(--line); border-radius: 12px; overflow: hidden; }
details { background: var(--board); border: 1px solid var(--line) !important; border-radius: 10px; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------
def letter(avg: float) -> tuple[str, str]:
    if avg >= 90:
        return "A+", "hi"
    if avg >= 80:
        return "A", "hi"
    if avg >= 70:
        return "B", "mid"
    if avg >= 60:
        return "C", "mid"
    if avg >= 50:
        return "D", "lo"
    return "F", "lo"


def initials(name: str) -> str:
    parts = name.split()
    return "".join(p[0] for p in parts[:2]).upper() or "?"


def hero(title: str, subtitle: str) -> None:
    st.markdown(
        f"""
        <div class="board">
          <div class="chalk-title">{title}</div>
          <div class="chalk-sub">{subtitle}</div>
          <div class="tray"></div><div class="chalk-piece"></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def stat(col, number, label, tone="chalk") -> None:
    col.markdown(
        f'<div class="stat {tone}"><div class="n">{number}</div><div class="l">{label}</div></div>',
        unsafe_allow_html=True,
    )


def student_label(s: dict) -> str:
    return f"{s['name']} (Roll {s['role_no']})"


# ----------------------------------------------------------------------------
# Pages
# ----------------------------------------------------------------------------
def page_dashboard(students: Student, teachers: Teacher) -> None:
    hero("Schoolhouse", "Students, teachers and grades in one place.")

    all_students = students.get_all()
    averages = [a for a in (Student.average(s) for s in all_students) if a is not None]
    class_avg = f"{sum(averages) / len(averages):.1f}" if averages else "–"

    c1, c2, c3 = st.columns(3)
    stat(c1, len(all_students), "Students enrolled", "gold")
    stat(c2, len(teachers.get_all()), "Teachers on staff", "mint")
    stat(c3, class_avg, "School average", "chalk")

    st.write("")
    left, right = st.columns([3, 2], gap="large")

    with left:
        st.subheader("Average marks by subject")
        by_subject: dict[str, list] = {}
        for s in all_students:
            for g in s["greades"]:
                by_subject.setdefault(g["sub"], []).append(g["makes"])
        if by_subject:
            df = pd.DataFrame(
                {"Subject": list(by_subject), "Average": [sum(v) / len(v) for v in by_subject.values()]}
            ).set_index("Subject")
            st.bar_chart(df, color="#F2B632")
        else:
            st.info("No grades yet. Open Gradebook and add the first marks.")

    with right:
        st.subheader("Top students")
        ranked = sorted(
            [(s, Student.average(s)) for s in all_students if Student.average(s) is not None],
            key=lambda x: x[1],
            reverse=True,
        )[:5]
        if ranked:
            rows = ""
            for s, avg in ranked:
                l, tone = letter(avg)
                rows += (
                    f'<div class="rank"><span>{s["name"]}</span>'
                    f'<span>{avg:.1f}<span class="badge {tone}">{l}</span></span></div>'
                )
            st.markdown(f'<div class="person">{rows}</div>', unsafe_allow_html=True)
        else:
            st.info("Rankings appear once students have grades.")


def page_students(students: Student) -> None:
    hero("Students", "Register, look up and manage your class.")
    tab_reg, tab_dir, tab_find = st.tabs(["Register", "Directory", "Find by roll no"])

    with tab_reg:
        with st.form("student_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            name = c1.text_input("Full name")
            email = c2.text_input("Email")
            age = c1.number_input("Age", min_value=3, max_value=100, value=14)
            role_no = c2.number_input("Roll number", min_value=1, step=1, value=1)
            submitted = st.form_submit_button("Register student")
        if submitted:
            ok, msg = students.register(name, int(age), email, int(role_no))
            (st.success if ok else st.error)(msg)

    with tab_dir:
        rows = students.get_all()
        if rows:
            df = pd.DataFrame(
                [
                    {
                        "Roll no": s["role_no"],
                        "Name": s["name"],
                        "Age": s["age"],
                        "Email": s["email"],
                        "Subjects": len(s["greades"]),
                        "Average": round(Student.average(s), 1) if Student.average(s) is not None else None,
                    }
                    for s in rows
                ]
            )
            st.dataframe(df, hide_index=True)
            with st.expander("Remove a student"):
                pick = st.selectbox("Student", rows, format_func=student_label, key="del_student")
                if st.button("Remove student"):
                    students.delete(pick["role_no"])
                    st.rerun()
        else:
            st.info("No students yet. Use the Register tab to add the first one.")

    with tab_find:
        roll = st.number_input("Roll number", min_value=1, step=1, key="find_roll")
        if st.button("Find student"):
            s = students.find(int(roll))
            if not s:
                st.error(f"No student with roll number {int(roll)}.")
            else:
                avg = Student.average(s)
                badge = ""
                if avg is not None:
                    l, tone = letter(avg)
                    badge = f'<span class="badge {tone}">{avg:.1f} · {l}</span>'
                st.markdown(
                    f"""
                    <div class="person">
                      <div class="avatar">{initials(s['name'])}</div>
                      <div class="nm">{s['name']} {badge}</div>
                      <div class="meta">Roll {s['role_no']} · Age {s['age']} · {s['email']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def page_teachers(teachers: Teacher) -> None:
    hero("Teachers", "Everyone who keeps the school running.")
    tab_reg, tab_dir, tab_find = st.tabs(["Register", "Directory", "Find by ID"])

    with tab_reg:
        with st.form("teacher_form", clear_on_submit=True):
            c1, c2 = st.columns(2)
            name = c1.text_input("Full name")
            email = c2.text_input("Email")
            subject = c1.text_input("Subject")
            teacher_id = c2.number_input("Teacher ID", min_value=1, step=1, value=1)
            age = c1.number_input("Age", min_value=18, max_value=100, value=30)
            submitted = st.form_submit_button("Register teacher")
        if submitted:
            ok, msg = teachers.register(name, int(age), email, subject, int(teacher_id))
            (st.success if ok else st.error)(msg)

    with tab_dir:
        rows = teachers.get_all()
        if rows:
            df = pd.DataFrame(
                [
                    {"ID": t["id"], "Name": t["name"], "Subject": t["sub"], "Age": t["age"], "Email": t["email"]}
                    for t in rows
                ]
            )
            st.dataframe(df, hide_index=True)
            with st.expander("Remove a teacher"):
                pick = st.selectbox(
                    "Teacher", rows, format_func=lambda t: f"{t['name']} (ID {t['id']})", key="del_teacher"
                )
                if st.button("Remove teacher"):
                    teachers.delete(pick["id"])
                    st.rerun()
        else:
            st.info("No teachers yet. Use the Register tab to add the first one.")

    with tab_find:
        tid = st.number_input("Teacher ID", min_value=1, step=1, key="find_tid")
        if st.button("Find teacher"):
            t = teachers.find(int(tid))
            if not t:
                st.error(f"No teacher with ID {int(tid)}.")
            else:
                st.markdown(
                    f"""
                    <div class="person">
                      <div class="avatar">{initials(t['name'])}</div>
                      <div class="nm">{t['name']}</div>
                      <div class="meta">{t['sub']} · ID {t['id']} · Age {t['age']} · {t['email']}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def page_gradebook(students: Student) -> None:
    hero("Gradebook", "Add marks and see how each student is doing.")
    rows = students.get_all()
    if not rows:
        st.info("Register a student first, then come back to add grades.")
        return

    chosen = st.selectbox("Student", rows, format_func=student_label)
    left, right = st.columns([2, 3], gap="large")

    with left:
        with st.form("grade_form", clear_on_submit=True):
            subject = st.text_input("Subject")
            marks = st.number_input("Marks (out of 100)", min_value=0.0, max_value=100.0, value=75.0, step=0.5)
            submitted = st.form_submit_button("Save grade")
        if submitted:
            ok, msg = students.add_grade(chosen["role_no"], subject, marks)
            if ok:
                st.toast(msg, icon="✅")
                st.rerun()
            else:
                st.error(msg)

    with right:
        student = students.find(chosen["role_no"])
        avg = Student.average(student)
        if avg is None:
            st.info(f"{student['name']} has no grades yet.")
        else:
            l, tone = letter(avg)
            st.markdown(
                f"""
                <div class="person">
                  <div class="nm">{student['name']}
                    <span class="badge {tone}">{avg:.1f} · {l}</span></div>
                  <div class="meta">{len(student['greades'])} subjects</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            for g in student["greades"]:
                gl, gt = letter(g["makes"])
                st.markdown(
                    f'<div class="grade"><span class="sub">{g["sub"]}</span>'
                    f'<span class="score">{g["makes"]:g}/100<span class="badge {gt}">{gl}</span></span></div>',
                    unsafe_allow_html=True,
                )
                st.progress(min(max(g["makes"] / 100, 0.0), 1.0))


# ----------------------------------------------------------------------------
# App shell
# ----------------------------------------------------------------------------
def main() -> None:
    data = load_data()
    students, teachers = Student(data), Teacher(data)

    with st.sidebar:
        st.markdown('<div class="brand">Schoolhouse</div><div class="brand-sub">School records</div>', unsafe_allow_html=True)
        page = st.radio("Go to", ["Dashboard", "Students", "Teachers", "Gradebook"], label_visibility="collapsed")

    if page == "Dashboard":
        page_dashboard(students, teachers)
    elif page == "Students":
        page_students(students)
    elif page == "Teachers":
        page_teachers(teachers)
    else:
        page_gradebook(students)


main()
