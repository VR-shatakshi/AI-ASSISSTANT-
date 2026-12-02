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
# BLACK YELLOW WHITE RED THEME
# =====================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #080808;
    --sidebar: #101010;
    --card: #191919;
    --card2: #222222;
    --yellow: #FFD600;
    --yellow2: #FFEA70;
    --red: #FF4141;
    --white: #FFFFFF;
    --muted: #B8B8B8;
    --border: #393939;
}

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
    animation: pageIn 0.7s ease;
}

/* =====================================================
   ANIMATIONS
===================================================== */

@keyframes pageIn {
    from {
        opacity: 0;
        transform: translateY(18px);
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

@keyframes yellowGlow {
    0%, 100% {
        box-shadow: 0 0 8px #FFD60022;
    }
    50% {
        box-shadow: 0 0 25px #FFD60066;
    }
}

@keyframes redGlow {
    0%, 100% {
        box-shadow: 0 0 5px #FF414122;
    }
    50% {
        box-shadow: 0 0 20px #FF414166;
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

/* =====================================================
   SIDEBAR
===================================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #101010,
        #171717,
        #0B0B0B
    );
    border-right: 1px solid #393939;
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 10px;
    transition: all 0.25s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #FFD60022;
    transform: translateX(4px);
}

/* =====================================================
   HEADINGS
===================================================== */

h1, h2, h3, h4 {
    color: white !important;
    font-weight: 800 !important;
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

p, label {
    color: var(--muted);
}

/* =====================================================
   HERO SECTION
===================================================== */

.hero {
    background: linear-gradient(
        120deg,
        #111111,
        #29230A,
        #111111
    );
    background-size: 200% 200%;
    border: 1px solid #FFD600;
    border-radius: 20px;
    padding: 38px;
    margin-bottom: 28px;
    animation: gradientFlow 8s ease infinite, pageIn 0.8s ease;
    box-shadow: 0 0 28px #FFD60020;
}

.hero h1 {
    font-size: 37px !important;
    color: white !important;
    margin-bottom: 8px;
}

.hero p {
    color: #E5DCA8;
    font-size: 15px;
}

.hero-icon {
    font-size: 46px;
    display: inline-block;
    animation: float 3s ease-in-out infinite;
}

/* =====================================================
   PAGE HEADER
===================================================== */

.page-header {
    padding: 8px 0 22px 0;
    border-bottom: 1px solid #393939;
    margin-bottom: 25px;
    animation: pageIn 0.6s ease;
}

.page-header h1 {
    color: white !important;
}

.page-header p {
    color: #B8B8B8;
    font-size: 14px;
}

/* =====================================================
   METRIC CARDS
===================================================== */

.metric-card {
    background: linear-gradient(145deg, #202020, #121212);
    border: 1px solid #414141;
    border-radius: 16px;
    padding: 23px;
    min-height: 145px;
    position: relative;
    overflow: hidden;
    transition: all 0.35s ease;
    animation: pageIn 0.7s ease;
}

.metric-card::before {
    content: "";
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 3px;
    background: linear-gradient(
        90deg,
        #FFD600,
        #FFFFFF
    );
}

.metric-card:hover {
    transform: translateY(-7px);
    border-color: #FFD600;
    box-shadow: 0 8px 25px #FFD60030;
}

.metric-icon {
    font-size: 27px;
    margin-bottom: 12px;
}

.metric-label {
    color: #B8B8B8;
    font-size: 13px;
}

.metric-value {
    color: #FFD600;
    font-size: 31px;
    font-weight: 800;
    margin-top: 8px;
}

/* =====================================================
   PANELS AND CARDS
===================================================== */

.panel {
    background: #191919;
    border: 1px solid #393939;
    border-radius: 15px;
    padding: 22px;
    margin-bottom: 18px;
    transition: all 0.3s ease;
}

.panel:hover {
    border-color: #FFD600;
    box-shadow: 0 0 20px #FFD60018;
}

/* =====================================================
   BUTTONS
===================================================== */

.stButton > button {
    background: linear-gradient(
        110deg,
        #FFD600,
        #FFEA70
    );
    color: #080808 !important;
    border: 1px solid #FFE45C;
    border-radius: 10px;
    font-weight: 800;
    padding: 10px 18px;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 0 20px #FFD60077;
    background: #FFEA70;
}

/* =====================================================
   INPUTS
===================================================== */

.stTextInput input,
.stTextArea textarea,
[data-baseweb="select"] > div {
    background: #191919 !important;
    color: white !important;
    border: 1px solid #454545 !important;
    border-radius: 10px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #FFD600 !important;
    box-shadow: 0 0 12px #FFD60044 !important;
}

/* =====================================================
   FILE UPLOADER
===================================================== */

[data-testid="stFileUploader"] {
    background: #191919;
    border: 1px dashed #FFD600;
    border-radius: 15px;
    padding: 15px;
    transition: all 0.3s ease;
}

[data-testid="stFileUploader"]:hover {
    border-color: #FFEA70;
    box-shadow: 0 0 20px #FFD60030;
}

/* =====================================================
   TABS
===================================================== */

.stTabs [data-baseweb="tab-list"] {
    background: #191919;
    border: 1px solid #393939;
    border-radius: 10px;
    padding: 5px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    color: #B8B8B8;
    border-radius: 8px;
}

.stTabs [aria-selected="true"] {
    color: #FFD600 !important;
    background: #FFD60018 !important;
}

/* =====================================================
   CHAT
===================================================== */

[data-testid="stChatMessage"] {
    background: #191919;
    border: 1px solid #393939;
    border-radius: 14px;
    padding: 12px;
    margin-bottom: 12px;
    animation: pageIn 0.4s ease;
}

[data-testid="stChatInput"] {
    border: 1px solid #FFD600;
    border-radius: 12px;
}

/* =====================================================
   GRAPHS
===================================================== */

[data-testid="stPlotlyChart"] {
    background: #191919;
    border: 1px solid #393939;
    border-radius: 15px;
    padding: 10px;
    transition: 0.3s ease;
}

[data-testid="stPlotlyChart"]:hover {
    border-color: #FFD600;
    box-shadow: 0 0 20px #FFD60020;
}

/* =====================================================
   TABLES
===================================================== */

[data-testid="stDataFrame"] {
    border: 1px solid #393939;
    border-radius: 12px;
}

/* =====================================================
   PROGRESS
===================================================== */

.stProgress > div > div > div {
    background: linear-gradient(
        90deg,
        #FFD600,
        #FFFFFF
    );
}

/* =====================================================
   EXPANDERS
===================================================== */

[data-testid="stExpander"] {
    background: #191919;
    border: 1px solid #393939;
    border-radius: 12px;
}

/* =====================================================
   ALERTS
===================================================== */

[data-testid="stAlert"] {
    border-radius: 12px;
}

/* =====================================================
   DIVIDERS
===================================================== */

hr {
    border-color: #393939;
}

/* =====================================================
   FOOTER
===================================================== */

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
# LOGIN PAGE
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
            INTELLIGENT VERIFICATION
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

    st.write(st.session_state.user_email)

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
# PAGE ROUTING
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
# FOOTER
# =====================================================

st.markdown("""
<div style="
    text-align:center;
    padding:25px 5px 5px 5px;
    margin-top:35px;
    border-top:1px solid #393939;
">
    <p style="font-size:12px; color:#A0A0A0;">
        🛡️ DOCUMENT AI · INTELLIGENT DOCUMENT VERIFICATION
    </p>
</div>
""", unsafe_allow_html=True)

