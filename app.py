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


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Document AI | Smart Verification",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# =====================================================
# BLACK AND BLUE PROFESSIONAL DESIGN
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #050810;
    --sidebar: #080F1D;
    --card: #0D1728;
    --card2: #111F35;
    --blue: #1677FF;
    --blue2: #3B91FF;
    --cyan: #62B6FF;
    --border: #1C3556;
    --white: #FFFFFF;
    --muted: #9BB0CC;
}

/* GLOBAL */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--bg);
    color: var(--white);
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
    animation: pageIn 0.65s ease;
}

p, label, li {
    color: var(--muted);
}

/* ANIMATIONS */

@keyframes pageIn {
    from {
        opacity: 0;
        transform: translateY(16px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes float {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-7px);
    }
}

@keyframes blueGlow {
    0%, 100% {
        box-shadow: 0 0 8px #1677FF22;
    }
    50% {
        box-shadow: 0 0 25px #1677FF66;
    }
}

@keyframes gradientFlow {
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

@keyframes pulse {
    0%, 100% {
        opacity: 1;
    }
    50% {
        opacity: 0.55;
    }
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #080F1D,
        #0B1930,
        #080F1D
    );
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] * {
    color: var(--white) !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 10px;
    transition: 0.25s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #1677FF30;
    transform: translateX(3px);
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: var(--white) !important;
    font-weight: 800 !important;
    letter-spacing: -0.5px;
}

h1 {
    font-size: 32px !important;
}

h2 {
    font-size: 24px !important;
}

h3 {
    font-size: 19px !important;
}

/* HERO */

.hero {
    background: linear-gradient(
        120deg,
        #081225,
        #123765,
        #081225
    );
    background-size: 200% 200%;
    border: 1px solid #2368B4;
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 25px;
    animation: gradientFlow 8s ease infinite, pageIn 0.8s ease;
    box-shadow: 0 0 30px #1677FF20;
}

.hero h1 {
    font-size: 36px !important;
    margin-bottom: 8px;
}

.hero p {
    color: #C1D8F6;
    font-size: 15px;
}

.hero-icon {
    font-size: 43px;
    display: inline-block;
    animation: float 3s ease-in-out infinite;
}

/* PAGE HEADER */

.page-header {
    padding: 8px 0 22px 0;
    border-bottom: 1px solid var(--border);
    margin-bottom: 25px;
    animation: pageIn 0.6s ease;
}

.page-header p {
    color: var(--muted);
    font-size: 14px;
    margin-top: 5px;
}

/* METRIC CARDS */

.metric-card {
    background: linear-gradient(145deg, #11213A, #0A1424);
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 23px;
    min-height: 145px;
    position: relative;
    overflow: hidden;
    transition: all 0.3s ease;
    animation: pageIn 0.7s ease;
}

.metric-card::before {
    content: "";
    position: absolute;
    left: 0;
    top: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(90deg, #1677FF, #62B6FF);
}

.metric-card:hover {
    transform: translateY(-7px);
    border-color: var(--cyan);
    box-shadow: 0 8px 28px #1677FF35;
}

.metric-icon {
    font-size: 26px;
    margin-bottom: 12px;
}

.metric-label {
    color: var(--muted);
    font-size: 13px;
}

.metric-value {
    color: white;
    font-size: 31px;
    font-weight: 800;
    margin-top: 8px;
}

/* PANELS */

.panel {
    background: var(--card);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 18px;
    transition: all 0.3s ease;
}

.panel:hover {
    border-color: #287DE0;
    box-shadow: 0 0 20px #1677FF20;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(110deg, #1265D8, #278AFF);
    color: white !important;
    border: 1px solid #55A5FF;
    border-radius: 10px;
    font-weight: 700;
    padding: 10px 18px;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 20px #1677FF70;
}

/* INPUTS */

.stTextInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    background: #0D1728 !important;
    color: white !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 12px #1677FF44 !important;
}

/* SELECTBOX AND DROPDOWN */

[data-baseweb="popover"],
[data-baseweb="menu"] {
    background: #111F35 !important;
}

[data-baseweb="menu"] * {
    color: white !important;
}

/* UPLOADER */

[data-testid="stFileUploader"] {
    background: #0D1728;
    border: 1px dashed #3489F5;
    border-radius: 15px;
    padding: 15px;
    transition: all 0.3s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: var(--cyan);
    box-shadow: 0 0 20px #1677FF35;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    background: #0D1728;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 5px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: var(--muted);
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    color: var(--cyan) !important;
    background: #1677FF22 !important;
}

/* CHAT */

[data-testid="stChatMessage"] {
    background: #0D1728;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
    animation: pageIn 0.4s ease;
}

[data-testid="stChatInput"] {
    border: 1px solid #287DE0;
    border-radius: 12px;
}

/* CHARTS */

[data-testid="stPlotlyChart"] {
    background: #0D1728;
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 10px;
    transition: 0.3s ease;
}

[data-testid="stPlotlyChart"]:hover {
    border-color: #3489F5;
    box-shadow: 0 0 20px #1677FF25;
}

/* TABLES */

[data-testid="stDataFrame"] {
    border: 1px solid var(--border);
    border-radius: 12px;
    overflow: hidden;
}

/* PROGRESS */

.stProgress > div > div > div {
    background: linear-gradient(90deg, #1265D8, #62B6FF);
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #0D1728;
    border: 1px solid var(--border);
    border-radius: 12px;
}

/* ALERTS */

[data-testid="stAlert"] {
    border-radius: 12px;
    border: 1px solid var(--border);
}

/* DIVIDERS */

hr {
    border-color: var(--border);
}

/* CAPTIONS */

.stCaption {
    color: var(--muted) !important;
}

/* FOOTER */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# =====================================================
# LOGIN AND SIGNUP PAGE
# =====================================================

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
            ["🔐 LOGIN", "✨ CREATE ACCOUNT"]
        )

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:20px 5px;">
        <div class="hero-icon">🛡️</div>
        <h2 style="font-size:23px;">DOCUMENT AI</h2>
        <p style="font-size:11px;">
            INTELLIGENT VERIFICATION PLATFORM
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Verify Document",
            "Ask AI",
            "Report History"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("ACCOUNT DETAILS")

    st.markdown(
        f"""
        <div class="panel">
            <p style="font-size:11px;">SIGNED IN AS</p>
            <strong>{st.session_state.user_email}</strong>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🚪 LOG OUT", use_container_width=True):
        logout()
        st.rerun()


# =====================================================
# PAGE HEADERS
# =====================================================

page_details = {
    "Dashboard": (
        "Dashboard Overview",
        "Monitor your document verification performance.",
        "📊"
    ),
    "Verify Document": (
        "Document Verification",
        "Upload, analyze and verify your documents.",
        "📄"
    ),
    "Ask AI": (
        "AI Assistant",
        "Get intelligent assistance with your documents.",
        "🤖"
    ),
    "Report History": (
        "Verification History",
        "Explore your previous document verification reports.",
        "📁"
    )
}

title, subtitle, page_icon = page_details[page]

st.markdown(
    f"""
    <div class="page-header">
        <h1>{page_icon} {title}</h1>
        <p>{subtitle}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# PAGE CONTENT
# =====================================================

if page == "Dashboard":

    show_dashboard()

elif page == "Verify Document":

    show_verification()

elif page == "Ask AI":

    show_assistant()

elif page == "Report History":

    show_history()


# =====================================================
# BOTTOM FOOTER
# =====================================================

st.markdown("""
<div style="
    text-align:center;
    padding:25px 5px 5px 5px;
    margin-top:35px;
    border-top:1px solid #1C3556;
">
    <p style="font-size:12px; color:#7189A8;">
        🛡️ DOCUMENT AI · INTELLIGENT DOCUMENT VERIFICATION
    </p>
</div>
""", unsafe_allow_html=True)

