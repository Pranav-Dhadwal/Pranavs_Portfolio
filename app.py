import streamlit as st
import base64
from pathlib import Path

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Pranav Dhadwal | Data Scientist",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CONSTANTS ----------
NAME = "Pranav Dhadwal"
TAGLINE = "Aspiring Data Scientist | Building Production-Ready ML Systems"
EMAIL = "dhadwal.pranav01@gmail.com"
PHONE = "+91 8091716963"
LINKEDIN = "https://linkedin.com/in/pranav-dhadwal"
GITHUB = "https://github.com/Pranav-Dhadwal"
LOCATION = "Baddi, Himachal Pradesh, India"

# !!! REPLACE THIS with your actual live Render URL !!!
RENDER_LIVE_DEMO = "https://churn-predictor-1-5v7x.onrender.com"
CHURN_REPO = "https://github.com/Pranav-Dhadwal/Customer_churn_app"

RESUME_PATH = Path(__file__).parent / "assets" / "Pranav_Dhadwal_Resume.pdf"

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .main {
        background-color: #0e1117;
    }

    /* Hero section */
    .hero-container {
        padding: 2.5rem 0 1.5rem 0;
        border-bottom: 1px solid rgba(250,250,250,0.1);
        margin-bottom: 2rem;
    }
    .hero-name {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #4F8BF9, #38D9A9);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
        line-height: 1.1;
    }
    .hero-tagline {
        font-size: 1.25rem;
        color: #9CA3AF;
        font-weight: 500;
        margin-bottom: 1rem;
    }
    .hero-location {
        font-size: 0.95rem;
        color: #6B7280;
    }

    /* Section headers */
    .section-header {
        font-size: 1.6rem;
        font-weight: 700;
        color: #FAFAFA;
        margin-top: 1rem;
        margin-bottom: 1rem;
        padding-bottom: 0.4rem;
        border-bottom: 2px solid #4F8BF9;
        display: inline-block;
    }

    /* Cards */
    .card {
        background-color: #1a1d24;
        border: 1px solid rgba(250,250,250,0.08);
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1.2rem;
    }

    /* Skill pill */
    .skill-pill {
        display: inline-block;
        background-color: rgba(79,139,249,0.12);
        color: #4F8BF9;
        border: 1px solid rgba(79,139,249,0.35);
        border-radius: 20px;
        padding: 0.35rem 0.9rem;
        margin: 0.25rem 0.3rem 0.25rem 0;
        font-size: 0.88rem;
        font-weight: 500;
    }

    .metric-box {
        text-align: center;
        background-color: #1a1d24;
        border: 1px solid rgba(250,250,250,0.08);
        border-radius: 12px;
        padding: 1.2rem 0.5rem;
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #38D9A9;
    }
    .metric-label {
        font-size: 0.82rem;
        color: #9CA3AF;
        margin-top: 0.2rem;
    }

    .contact-pill {
        display: inline-block;
        background-color: #1a1d24;
        border: 1px solid rgba(250,250,250,0.1);
        border-radius: 8px;
        padding: 0.6rem 1rem;
        margin: 0.3rem 0.5rem 0.3rem 0;
        font-size: 0.92rem;
        color: #E5E7EB;
        text-decoration: none;
    }

    a { color: #4F8BF9 !important; }
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR NAV ----------
with st.sidebar:
    st.markdown(f"### {NAME}")
    st.caption(TAGLINE)
    st.divider()
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🧠 Skills", "🚀 Projects", "💼 Experience & Education", "📄 Resume", "📬 Contact"],
        label_visibility="collapsed"
    )
    st.divider()
    st.markdown(f"[LinkedIn]({LINKEDIN}) · [GitHub]({GITHUB})")

# ---------- HERO (shown on every page, compact) ----------
st.markdown(f"""
<div class="hero-container">
    <div class="hero-name">{NAME}</div>
    <div class="hero-tagline">{TAGLINE}</div>
    <div class="hero-location">📍 {LOCATION}</div>
</div>
""", unsafe_allow_html=True)

# ================= HOME =================
if page == "🏠 Home":
    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown('<div class="section-header">About Me</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="card">
        I'm Pranav — consistently leveling up my knowledge by practically performing the tasks I learn,
        not just studying them in theory. My focus right now is Data Science and Machine Learning, with a
        long-term goal of building systems that push closer to strong, general-purpose AI.
        <br><br>
        I hold an MCA from ICFAI University with a 9.4 CGPA, and I've already taken one idea from raw data
        all the way to a live, deployed product: a customer churn prediction system running on Docker and
        Render. I like understanding <i>why</i> a model or a query works the way it does, not just getting it
        to run — that's the standard I hold myself to as I keep building.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-header">Quick Facts</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="card">
        🎓 <b>MCA</b>, ICFAI University — 9.4 CGPA<br><br>
        💼 6 months Data Science training @ Solitaire Infosys<br><br>
        🚀 Deployed ML app (XGBoost, Flask, Docker)<br><br>
        📈 Currently deepening SQL & GenAI/LLM skills
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">Featured Project Snapshot</div>', unsafe_allow_html=True)
    m1, m2, m3, m4 = st.columns(4)
    for col, (val, label) in zip(
        [m1, m2, m3, m4],
        [("0.857", "ROC-AUC"), ("85%", "Test Recall"), ("91%", "CV Recall"), ("318/374", "Churners Caught")]
    ):
        with col:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{val}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.info("👉 See the **Projects** tab for the full breakdown, or **Resume** to download my CV.")

# ================= SKILLS =================
elif page == "🧠 Skills":
    st.markdown('<div class="section-header">Technical Skills</div>', unsafe_allow_html=True)

    skill_groups = {
        "Languages": ["Python", "SQL"],
        "Data & ML": ["Pandas", "NumPy", "Scikit-learn", "XGBoost", "Matplotlib", "Seaborn", "Hypothesis Testing"],
        "Deployment": ["Flask", "Docker", "Render", "Streamlit"],
        "BI & Tools": ["Power BI (learning)", "Git", "GitHub", "Jupyter Notebook", "VS Code"],
        "ML Concepts": ["Feature Engineering", "Pipeline Design", "Model Evaluation",
                         "Threshold Tuning", "Class Imbalance Handling"],
    }

    for group, skills in skill_groups.items():
        st.markdown(f"**{group}**")
        pills = "".join([f'<span class="skill-pill">{s}</span>' for s in skills])
        st.markdown(f'<div style="margin-bottom:1.3rem;">{pills}</div>', unsafe_allow_html=True)

# ================= PROJECTS =================
elif page == "🚀 Projects":
    st.markdown('<div class="section-header">Customer Churn Prediction</div>', unsafe_allow_html=True)

    st.markdown("""
    <div class="card">
    An end-to-end machine learning system that predicts which customers are likely to churn, built with a
    <b>dynamic model scouting pipeline</b> that automatically selects the best-performing algorithm rather
    than committing to one upfront.
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    for col, (val, label) in zip(
        [c1, c2, c3, c4],
        [("0.857", "ROC-AUC"), ("85%", "Test Recall"), ("91%", "CV Recall"), ("0.626", "Decision Threshold")]
    ):
        with col:
            st.markdown(f"""
            <div class="metric-box">
                <div class="metric-value">{val}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.markdown("**Highlights**")
    st.markdown("""
    - Automated model scouting: XGBoost dynamically elected champion over Random Forest, Logistic Regression,
      and Gradient Boosting via stratified 5-fold cross-validation
    - Handled severe class imbalance using `scale_pos_weight = 5.98`
    - Controlled overfit gap of 4.1% and generalisation gap of 5.9% — confirming real-world robustness
    - Threshold tuned to 0.626 via Precision-Recall curve analysis, targeting a minimum 85% recall
    - Detects 318 churners per inference batch, with only 56 misses
    - Containerised with Docker and deployed on Render; image published as `hiddengen/churn-predictor`
    """)

    st.markdown("**Tech Stack**")
    stack = ["Python", "XGBoost", "Scikit-learn", "Pandas", "NumPy", "Flask", "Docker", "Render"]
    st.markdown("".join([f'<span class="skill-pill">{s}</span>' for s in stack]), unsafe_allow_html=True)

    st.write("")
    b1, b2 = st.columns(2)
    with b1:
        st.link_button("💻 View Code on GitHub", CHURN_REPO, use_container_width=True)
    with b2:
        st.link_button("🌐 Live Demo (Render)", RENDER_LIVE_DEMO, use_container_width=True)

    st.caption("⚠️ Note to Pranav: update `RENDER_LIVE_DEMO` in app.py with your actual Render URL.")

# ================= EXPERIENCE & EDUCATION =================
elif page == "💼 Experience & Education":
    st.markdown('<div class="section-header">Industrial Training</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
    <b>Data Science Trainee</b> — Solitaire Infosys, Mohali, Punjab<br>
    <span style="color:#9CA3AF;">Jan 2026 – Jun 2026 · 6 Months</span>
    <ul>
        <li>Guided through the complete data science workflow — from data ingestion to model building and evaluation</li>
        <li>Performed exploratory data analysis and preprocessing on structured datasets using Pandas and NumPy</li>
        <li>Applied supervised ML models with Scikit-learn; practised feature engineering and model evaluation techniques</li>
        <li>Understood the end-to-end ML lifecycle from raw business data to production-ready outputs, later applied
        independently in a portfolio project</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-header">Education</div>', unsafe_allow_html=True)
    e1, e2 = st.columns(2)
    with e1:
        st.markdown("""
        <div class="card">
        <b>Master of Computer Applications (MCA)</b><br>
        ICFAI University, Baddi, HP<br>
        <span style="color:#9CA3AF;">2024 – Present</span><br>
        CGPA: <b>9.4 / 10</b>
        </div>
        """, unsafe_allow_html=True)
    with e2:
        st.markdown("""
        <div class="card">
        <b>Bachelor of Computer Applications (BCA)</b><br>
        ICFAI University, Baddi, HP<br>
        <span style="color:#9CA3AF;">2021 – 2024</span><br>
        CGPA: <b>9.2 / 10</b>
        </div>
        """, unsafe_allow_html=True)

# ================= RESUME =================
elif page == "📄 Resume":
    st.markdown('<div class="section-header">Resume</div>', unsafe_allow_html=True)

    if RESUME_PATH.exists():
        with open(RESUME_PATH, "rb") as f:
            pdf_bytes = f.read()

        st.download_button(
            label="⬇️ Download Resume (PDF)",
            data=pdf_bytes,
            file_name="Pranav_Dhadwal_Resume.pdf",
            mime="application/pdf",
            use_container_width=False
        )

        st.write("")
        base64_pdf = base64.b64encode(pdf_bytes).decode("utf-8")
        pdf_display = f'<iframe src="data:application/pdf;base64,{base64_pdf}" width="100%" height="800" style="border-radius:12px;border:1px solid rgba(250,250,250,0.1);"></iframe>'
        st.markdown(pdf_display, unsafe_allow_html=True)
    else:
        st.error("Resume file not found. Make sure Pranav_Dhadwal_Resume.pdf is in the assets/ folder.")

# ================= CONTACT =================
elif page == "📬 Contact":
    st.markdown('<div class="section-header">Get In Touch</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="card">
    I'm actively looking for Data Science / Data Analyst opportunities — feel free to reach out.
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <a href="mailto:{EMAIL}" class="contact-pill">📧 EMAIL</a>
    <a href="tel:{PHONE}" class="contact-pill">📱PHONE</a>
    <a href="{LINKEDIN}" class="contact-pill" target="_blank">🔗 LinkedIn</a>
    <a href="{GITHUB}" class="contact-pill" target="_blank">💻 GitHub</a>
    """, unsafe_allow_html=True)

# ---------- FOOTER ----------
st.markdown("<br><br>", unsafe_allow_html=True)
st.divider()
st.caption(f"© 2026 {NAME} · Built with Streamlit")