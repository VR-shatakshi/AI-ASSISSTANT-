# import streamlit as st
# from auth import login_form, signup_form, logout
# from database import init_db, get_user_reports
# from pages.dashboard import show_dashboard
# from pages.verify import show_verification
# from pages.assistant import show_assistant
# from pages.history import show_history

# st.set_page_config(page_title="AI Document Assistant", page_icon="🛡️", layout="wide")
# init_db()

# if "user_id" not in st.session_state:
#     st.session_state.user_id = None
# if "user_email" not in st.session_state:
#     st.session_state.user_email = None

# if not st.session_state.user_id:
#     st.title("🛡️ AI Document Verification Assistant")
#     st.caption("Analyze documents, identify inconsistencies, and get clear next steps.")
#     login_tab, signup_tab = st.tabs(["Login", "Create account"])
#     with login_tab:
#         login_form()
#     with signup_tab:
#         signup_form()
#     st.stop()

# with st.sidebar:
#     st.title("🛡️ Document AI")
#     st.caption(f"Signed in as {st.session_state.user_email}")
#     page = st.radio("Navigation", ["Dashboard", "Verify document", "Ask AI", "Report history"])
#     st.divider()
#     if st.button("Log out", use_container_width=True):
#         logout()
#         st.rerun()

# if page == "Dashboard":
#     show_dashboard()
# elif page == "Verify document":
#     show_verification()
# elif page == "Ask AI":
#     show_assistant()
# elif page == "Report history":
#     show_history()


import streamlit as st

from auth import login_form, signup_form, logout
from database import init_db
from pages.dashboard import show_dashboard
from pages.verify import show_verification
from pages.assistant import show_assistant
from pages.history import show_history


# PAGE CONFIGURATION

st.set_page_config(
    page_title="Document AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# BLACK AND BLUE PROFESSIONAL THEME

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --background: #05080F;
    --sidebar: #080D18;
    --card: #0D1626;
    --blue: #1677FF;
    --light-blue: #55A5FF;
    --border: #1B3558;
    --text: #FFFFFF;
    --muted: #91A5C2;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

/* PAGE ANIMATION */

@keyframes pageEnter {
    0% {
        opacity: 0;
        transform: translateY(20px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes glow {
    0%, 100% {
        box-shadow: 0 0 8px #1677FF22;
    }
    50% {
        box-shadow: 0 0 25px #1677FF66;
    }
}

@keyframes floating {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-6px);
    }
}

@keyframes gradientMove {
    0% {
        background-position: 0% 50%;
    }
    50% {
        background-position: 100% 50%;
    }
    100% {
        background-position: 0% 50%;
    }
}

.block-container {
    padding-top: 2rem;
    animation: pageEnter 0.7s ease;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #080D18, #0B1930);
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 10px;
    padding: 7px;
    transition: 0.25s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1677FF33;
}

/* HEADINGS */

h1, h2, h3 {
    color: white !important;
    font-weight: 800 !important;
}

p {
    color: var(--muted);
}

/* HERO SECTION */

.hero {
    position: relative;
    overflow: hidden;
    padding: 42px;
    border-radius: 20px;
    background: linear-gradient(
        120deg,
        #080F1F,
        #102D55,
        #07162B
    );
    background-size: 200% 200%;
    animation: gradientMove 8s ease infinite, pageEnter 0.8s ease;
    border: 1px solid #2366B8;
    box-shadow: 0 0 35px #1677FF22;
    margin-bottom: 28px;
}

.hero h1 {
    font-size: 36px !important;
    margin-bottom: 10px;
    color: white !important;
}

.hero p {
    font-size: 15px;
    color: #B7D4FA;
}

.hero-icon {
    font-size: 48px;
    animation: floating 3s ease-in-out infinite;
    display: inline-block;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg, #101D32, #0A1220);
    border: 1px solid #1B3558;
    border-radius: 16px;
    padding: 23px;
    min-height: 145px;
    transition: all 0.35s ease;
    animation: pageEnter 0.7s ease;
    position: relative;
    overflow: hidden;
}

.metric-card:before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    height: 3px;
    width: 100%;
    background: linear-gradient(90deg, #1677FF, #55A5FF);
}

.metric-card:hover {
    transform: translateY(-8px);
    border-color: #55A5FF;
    box-shadow: 0 0 25px #1677FF44;
}

.metric-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.metric-label {
    font-size: 13px;
    color: #91A5C2;
}

.metric-value {
    font-size: 32px;
    color: white;
    font-weight: 800;
    margin-top: 7px;
}

/* CONTENT CARDS */

.panel {
    background: #0D1626;
    border: 1px solid #1B3558;
    border-radius: 16px;
    padding: 23px;
    transition: 0.3s ease;
}

.panel:hover {
    border-color: #287DE0;
    box-shadow: 0 0 20px #1677FF22;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(110deg, #1265D8, #278AFF);
    background-size: 200% 200%;
    color: white !important;
    border: 1px solid #55A5FF;
    border-radius: 10px;
    padding: 10px 18px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 20px #1677FF77;
    background-position: right center;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea {
    background: #0D1626 !important;
    color: white !important;
    border: 1px solid #1B3558 !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #55A5FF !important;
    box-shadow: 0 0 12px #1677FF55 !important;
}

/* FILE UPLOADER */

[data-testid="stFileUploader"] {
    background: #0D1626;
    border: 1px dashed #287DE0;
    border-radius: 14px;
    padding: 15px;
    transition: 0.3s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: #55A5FF;
    box-shadow: 0 0 20px #1677FF33;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    background: #0D1626;
    border-radius: 10px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #91A5C2;
}

.stTabs [aria-selected="true"] {
    color: #55A5FF !important;
}

/* DIVIDERS */

hr {
    border-color: #1B3558;
}

/* PROGRESS */

.stProgress > div > div > div {
    background: linear-gradient(90deg, #1265D8, #55A5FF);
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: #0D1626;
    border: 1px solid #1B3558;
    border-radius: 14px;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid #1B3558;
    border-radius: 12px;
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# SESSION STATE

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# LOGIN SCREEN

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <div class="hero-icon">🛡️</div>
        <h1>DOCUMENT AI</h1>
        <p>
            Intelligent Document Verification Platform
            <br>
            Secure. Smart. Reliable.
        </p>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("## Welcome Back")
        st.caption("Access your secure document workspace.")

        login_tab, signup_tab = st.tabs(
            ["LOGIN", "CREATE ACCOUNT"]
        )

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# SIDEBAR

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:20px 5px;">
        <div class="hero-icon">🛡️</div>
        <h2 style="font-size:22px;">DOCUMENT AI</h2>
        <p style="font-size:11px;">
            INTELLIGENT VERIFICATION
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("NAVIGATION")

    page = st.radio(
        "Menu",
        [
            "Dashboard",
            "Verify Document",
            "Ask AI",
            "Report History"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("ACCOUNT")
    st.write(st.session_state.user_email)

    if st.button("LOG OUT", use_container_width=True):
        logout()
        st.rerun()


# PAGE TITLES

page_details = {
    "Dashboard": (
        "Dashboard Overview",
        "Monitor your document verification performance."
    ),
    "Verify Document": (
        "Document Verification",
        "Upload and analyze your documents."
    ),
    "Ask AI": (
        "AI Assistant",
        "Get intelligent assistance with your documents."
    ),
    "Report History": (
        "Report History",
        "Access your previous verification reports."
    )
}

title, subtitle = page_details[page]

st.markdown(
    f"""
    <div style="margin-bottom:28px;">
        <h1 style="font-size:32px;">{title}</h1>
        <p style="font-size:14px;">{subtitle}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# PAGE ROUTING

if page == "Dashboard":
    show_dashboard()

elif page == "Verify Document":
    show_verification()

elif page == "Ask AI":
    show_assistant()

elif page == "Report History":
    show_history()

