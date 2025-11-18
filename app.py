import streamlit as st
import pandas as pd
import io
import json
from datetime import datetime

st.set_page_config(page_title="Career Awareness Drive", layout="wide")

# -------------------------
# Sample career data
# -------------------------
SAMPLE_CAREERS = [
    {
        "id": 1,
        "title": "Software Developer",
        "sector": "IT & Software",
        "qualification": "B.Tech / BSc / Diploma",
        "description": "Designs and builds software applications. Strong logic and coding skills helpful.",
        "skills": ["Problem solving", "Logic", "Basic programming"],
    },
    {
        "id": 2,
        "title": "Teacher",
        "sector": "Education",
        "qualification": "B.Ed / B.A / B.Sc",
        "description": "Teaches students, prepares lesson plans, and assesses learning.",
        "skills": ["Communication", "Patience", "Subject knowledge"],
    },
    {
        "id": 3,
        "title": "Nurse",
        "sector": "Healthcare",
        "qualification": "GNM / B.Sc (Nursing)",
        "description": "Provides patient care, supports doctors, and helps with recovery.",
        "skills": ["Empathy", "Attention to detail", "Stamina"],
    },
    {
        "id": 4,
        "title": "Electrician",
        "sector": "Skilled Trades",
        "qualification": "ITI / Apprenticeship",
        "description": "Installs and maintains electrical systems — practical and hands-on work.",
        "skills": ["Hands-on", "Safety awareness", "Troubleshooting"],
    },
    {
        "id": 5,
        "title": "Graphic Designer",
        "sector": "Creative",
        "qualification": "Diploma / Degree in Design",
        "description": "Creates visual content using design tools. Creative and detail-oriented.",
        "skills": ["Creativity", "Design tools", "Aesthetic sense"],
    },
    {
        "id": 6,
        "title": "Civil Engineer",
        "sector": "Engineering",
        "qualification": "B.Tech (Civil)",
        "description": "Designs and supervises construction of buildings, roads, and infrastructure.",
        "skills": ["Math", "Planning", "Problem solving"],
    },
    {
        "id": 7,
        "title": "Police Officer",
        "sector": "Government Services",
        "qualification": "10+2 / Degree + Physical tests",
        "description": "Maintains law and order and ensures public safety.",
        "skills": ["Discipline", "Physical fitness", "Observation"],
    },
    {
        "id": 8,
        "title": "Agriculture Officer",
        "sector": "Agriculture",
        "qualification": "B.Sc Agriculture",
        "description": "Guides farmers on crops, fertilizers, and modern farming methods.",
        "skills": ["Field knowledge", "Communication", "Problem solving"],
    },
    {
        "id": 9,
        "title": "Accountant",
        "sector": "Finance",
        "qualification": "B.Com / CA Foundation",
        "description": "Manages financial records, taxes, and accounts.",
        "skills": ["Math", "Accuracy", "Analysis"],
    },
    {
        "id": 10,
        "title": "Photographer",
        "sector": "Creative",
        "qualification": "Certificate / Diploma",
        "description": "Captures photos and edits images for events, media, or advertising.",
        "skills": ["Creativity", "Editing", "Observation"],
    },
    {
        "id": 11,
        "title": "Chef",
        "sector": "Hospitality",
        "qualification": "Diploma in Culinary Arts",
        "description": "Prepares meals, designs menu items, and manages kitchen operations.",
        "skills": ["Creativity", "Time management", "Teamwork"],
    },
    {
        "id": 12,
        "title": "Mechanical Engineer",
        "sector": "Engineering",
        "qualification": "B.Tech (Mechanical)",
        "description": "Designs machines and mechanical systems; works in manufacturing and production.",
        "skills": ["Technical knowledge", "Math", "Problem solving"],
    }
]

# -------------------------
# Utilities and init
# -------------------------

def init_state():
    if 'students' not in st.session_state:
        st.session_state['students'] = []  # list of dicts
    if 'events' not in st.session_state:
        st.session_state['events'] = []
    if 'careers' not in st.session_state:
        st.session_state['careers'] = SAMPLE_CAREERS.copy()
    if 'assessments' not in st.session_state:
        st.session_state['assessments'] = []


init_state()

# -------------------------
# Simple aptitude quiz and matching logic
# -------------------------
QUIZ_QUESTIONS = [
    ("I enjoy solving puzzles and logical problems.", [1, 12, 6]),
    ("I like explaining ideas and teaching others.", [2]),
    ("I like helping people with their health.", [3]),
    ("I enjoy working with tools and fixing machines.", [4, 12]),
    ("I like making visual designs and layouts.", [5, 10]),
    ("I enjoy learning new software and building small programs.", [1, 5]),
    ("I feel comfortable speaking in front of groups and maintaining order.", [7, 2]),
    ("I enjoy working outdoors and with crops or animals.", [8]),
    ("I like working with numbers, ledgers and accuracy.", [9]),
    ("I enjoy taking photos and capturing moments.", [10, 5]),
    ("I like cooking and experimenting with food.", [11]),
    ("I enjoy planning and overseeing construction or infrastructure.", [6, 12]),
    ("I feel compassionate and patient when helping people.", [3, 2]),
    ("I prefer hands-on practical work more than classroom work.", [4, 11, 10]),
]


def score_quiz(answers):
    """answers: list of booleans length same as QUIZ_QUESTIONS"""
    scores = {c['id']: 0 for c in st.session_state['careers']}
    for i, ans in enumerate(answers):
        if ans:
            _, career_ids = QUIZ_QUESTIONS[i]
            for cid in career_ids:
                if cid in scores:
                    scores[cid] += 1
    # sort careers by score desc
    ranked = sorted(st.session_state['careers'], key=lambda c: scores.get(c['id'], 0), reverse=True)
    return ranked, scores

# -------------------------
# Pages
# -------------------------

def landing_page():
    st.title("Career Awareness Drive — Simple Streamlit App")
    st.markdown(
        "This lightweight app helps teachers and students explore careers, take a short aptitude quiz, and run small events. It's intentionally simple and runs entirely in-browser (session state)."
    )
    st.write("Quick actions:")
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("Add sample students"):
            add_sample_students()
            st.success("Added 3 sample students")
    with col2:
        if st.button("Add sample event"):
            add_sample_event()
            st.success("Added sample event")
    with col3:
        if st.button("Reset data"):
            st.session_state['students'] = []
            st.session_state['events'] = []
            st.session_state['assessments'] = []
            st.success("Cleared students, events and assessments")


# -------------------------
# Career Library
# -------------------------

def career_library():
    st.header("Career Library")
    careers = st.session_state['careers']
    df = pd.DataFrame([{'Title': c['title'], 'Sector': c['sector'], 'Qualification': c['qualification']} for c in careers])
    st.dataframe(df)

    st.markdown("---")
    sel = st.selectbox("Select a career to view details", options=[c['title'] for c in careers])
    career = next(c for c in careers if c['title'] == sel)
    st.subheader(career['title'])
    st.write(f"**Sector:** {career['sector']}")
    st.write(f"**Qualification:** {career['qualification']}")
    st.write(career['description'])
    st.write("**Key skills:** " + ", ".join(career['skills']))

    # Download printable summary (text) as TXT/CSV
    summary = f"Title: {career['title']}\nSector: {career['sector']}\nQualification: {career['qualification']}\n\n{career['description']}\n\nSkills: {', '.join(career['skills'])}"
    st.download_button("Download career summary (TXT)", data=summary, file_name=f"{career['title'].replace(' ','_')}_summary.txt")


# -------------------------
# Students
# -------------------------

def students_page():
    st.header("Students & Assessments")
    st.markdown("Add a student (teacher-assisted)")
    with st.form("add_student_form", clear_on_submit=True):
        name = st.text_input("Student name")
        grade = st.selectbox("Grade", options=["8","9","10","11","12"]) 
        interests = st.text_input("Interests (comma separated)")
        submitted = st.form_submit_button("Add student")
        if submitted:
            sid = len(st.session_state['students']) + 1
            st.session_state['students'].append({
                'id': sid,
                'name': name,
                'grade': grade,
                'interests': [i.strip() for i in interests.split(',') if i.strip()],
                'created_at': datetime.now().isoformat()
            })
            st.success(f"Added {name}")

    st.markdown("**Or bulk upload students (CSV with columns: name,grade,interests)**")
    uploaded = st.file_uploader("Upload CSV", type=['csv'])
    if uploaded is not None:
        df = pd.read_csv(uploaded)
        count = 0
        for _, row in df.iterrows():
            sid = len(st.session_state['students']) + 1
            st.session_state['students'].append({
                'id': sid,
                'name': row.get('name','').strip(),
                'grade': str(row.get('grade','')).strip(),
                'interests': [i.strip() for i in str(row.get('interests','')).split(',') if i.strip()],
                'created_at': datetime.now().isoformat()
            })
            count += 1
        st.success(f"Added {count} students from CSV")

    st.markdown("---")
    st.subheader("Current students")
    if st.session_state['students']:
        df = pd.DataFrame(st.session_state['students'])
        st.dataframe(df)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button("Download students CSV", csv, "students.csv")
    else:
        st.info("No students yet — add some using the form or upload a CSV.")

    st.markdown("---")
    st.subheader("Give an aptitude quiz to a student")
    if not st.session_state['students']:
        st.info("Add students first to give the quiz")
        return
    student_options = {s['name']: s for s in st.session_state['students']}
    selected_name = st.selectbox("Select student", options=list(student_options.keys()))
    chosen_student = student_options[selected_name]

    # Quiz
    with st.form("quiz_form"):
        st.write("Answer the following statements with Yes/No")
        answers = []
        cols = st.columns(2)
        for i, (q, _) in enumerate(QUIZ_QUESTIONS):
            ans = cols[i % 2].radio(q, options=["No","Yes"], key=f"q{i}")
            answers.append(ans == "Yes")
        submit_quiz = st.form_submit_button("Submit quiz")
        if submit_quiz:
            ranked, scores = score_quiz(answers)
            # store assessment
            aid = len(st.session_state['assessments']) + 1
            st.session_state['assessments'].append({
                'id': aid,
                'student_id': chosen_student['id'],
                'answers': answers,
                'scores': scores,
                'timestamp': datetime.now().isoformat()
            })
            st.success("Assessment saved")
            st.write("Top suggested careers:")
            for c in ranked[:3]:
                st.write(f"- {c['title']} ({scores.get(c['id'],0)} matches)")


# -------------------------
# Events & attendance
# -------------------------

def events_page():
    st.header("Events & Attendance")
    st.subheader("Create event")
    with st.form("create_event"):
        title = st.text_input("Event title", value="Career Talk")
        date = st.date_input("Date")
        host = st.text_input("Host (name)")
        code = st.text_input("Attendance code (simple numeric)", value=str(1000 + len(st.session_state['events']) + 1))
        submitted = st.form_submit_button("Create event")
        if submitted:
            eid = len(st.session_state['events']) + 1
            st.session_state['events'].append({
                'id': eid,
                'title': title,
                'date': date.isoformat(),
                'host': host,
                'code': code,
                'attendees': []
            })
            st.success(f"Event '{title}' created with code {code}")

    st.markdown("---")
    st.subheader("Current events")
    if st.session_state['events']:
        for ev in st.session_state['events']:
            with st.expander(f"{ev['title']} — {ev['date']} (code: {ev['code']})"):
                st.write(f"Host: {ev['host']}")
                st.write(f"Attendees: {len(ev['attendees'])}")
                st.write(ev['attendees'])
                # Mark attendance
                st.write("Mark attendance (student name and event code)")
                col1, col2 = st.columns(2)
                student_name = col1.selectbox("Student", options=[s['name'] for s in st.session_state['students']], key=f"att_{ev['id']}") if st.session_state['students'] else None
                entered_code = col2.text_input("Enter event code", key=f"code_{ev['id']}")
                if st.button("Mark present", key=f"mark_{ev['id']}"):
                    if entered_code == ev['code']:
                        stud = next((s for s in st.session_state['students'] if s['name'] == student_name), None)
                        if stud and stud['id'] not in ev['attendees']:
                            ev['attendees'].append(stud['id'])
                            st.success(f"Marked {student_name} as present")
                        else:
                            st.info("Student already marked or not found")
                    else:
                        st.error("Incorrect code")
    else:
        st.info("No events yet — create one above.")

    # Export attendance
    if st.session_state['events']:
        if st.button("Export attendance report (CSV)"):
            rows = []
            for ev in st.session_state['events']:
                for sid in ev['attendees']:
                    stud = next((s for s in st.session_state['students'] if s['id']==sid), {})
                    rows.append({'event': ev['title'], 'date': ev['date'], 'student': stud.get('name',''), 'grade': stud.get('grade','')})
            df = pd.DataFrame(rows)
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("Download attendance CSV", csv, "attendance_report.csv")


# -------------------------
# Reports
# -------------------------

def reports_page():
    st.header("Reports & Analytics (simple)")
    total_students = len(st.session_state['students'])
    total_events = len(st.session_state['events'])
    total_assessments = len(st.session_state['assessments'])
    col1, col2, col3 = st.columns(3)
    col1.metric("Students", total_students)
    col2.metric("Events", total_events)
    col3.metric("Assessments", total_assessments)

    st.markdown("---")
    st.subheader("Assessment summary (top career counts)")
    if st.session_state['assessments']:
        career_count = {c['title']: 0 for c in st.session_state['careers']}
        for a in st.session_state['assessments']:
            # find top career for this assessment
            scores = a['scores']
            if scores:
                top_id = max(scores, key=lambda k: scores[k])
                ctitle = next((c['title'] for c in st.session_state['careers'] if c['id']==top_id), None)
                if ctitle:
                    career_count[ctitle] += 1
        df = pd.DataFrame([{'Career': k, 'Count': v} for k,v in career_count.items()])
        st.dataframe(df.sort_values('Count', ascending=False))
    else:
        st.info("No assessments yet")


# -------------------------
# Helpers
# -------------------------

def add_sample_students():
    samples = [
        {'id': len(st.session_state['students'])+1, 'name': 'Anita', 'grade': '10', 'interests': ['drawing'], 'created_at': datetime.now().isoformat()},
        {'id': len(st.session_state['students'])+2, 'name': 'Rahul', 'grade': '11', 'interests': ['coding','games'], 'created_at': datetime.now().isoformat()},
        {'id': len(st.session_state['students'])+3, 'name': 'Sunita', 'grade': '9', 'interests': ['helping others'], 'created_at': datetime.now().isoformat()},
    ]
    st.session_state['students'].extend(samples)


def add_sample_event():
    ev = {'id': len(st.session_state['events'])+1, 'title': 'Career Guidance Session', 'date': datetime.now().date().isoformat(), 'host': 'District Counsellor', 'code': str(2000 + len(st.session_state['events']) +1), 'attendees': []}
    st.session_state['events'].append(ev)


# -------------------------
# Router / Navigation
# -------------------------

PAGES = {
    "Home": landing_page,
    "Careers": career_library,
    "Students": students_page,
    "Events": events_page,
    "Reports": reports_page,
}

st.sidebar.title("Navigation")
page = st.sidebar.selectbox("Go to", options=list(PAGES.keys()))

st.sidebar.markdown("---")
if st.sidebar.button("Show raw session data"):
    st.sidebar.write(st.session_state)

# Run page
PAGES[page]()


# Footer
st.markdown("---")
st.caption("Built for a CSP project — simple Streamlit demo. Data lives in session state and will reset when the app reloads.")
