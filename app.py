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


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Document AI | Verification System",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# --------------------------------------------------
# PROFESSIONAL WHITE AND RED THEME
# --------------------------------------------------

st.markdown("""
<style>

/* IMPORT FONT */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* GLOBAL */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F7F8FA;
    color: #202124;
}

/* REMOVE STREAMLIT HEADER */
header[data-testid="stHeader"] {
    background: transparent;
}

/* MAIN CONTENT */
.block-container {
    padding: 2rem 3rem 3rem 3rem;
    max-width: 1450px;
    animation: fadeIn 0.7s ease;
}

/* ANIMATIONS */
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(12px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-15px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes pulse {
    0% { box-shadow: 0 0 0 0 rgba(198,40,40,0.2); }
    70% { box-shadow: 0 0 0 9px rgba(198,40,40,0); }
    100% { box-shadow: 0 0 0 0 rgba(198,40,40,0); }
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E8E8E8;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

/* SIDEBAR TEXT */
section[data-testid="stSidebar"] * {
    color: #292929;
}

/* SIDEBAR BRAND */
.brand-box {
    background: linear-gradient(135deg, #B71C1C, #E53935);
    padding: 22px 15px;
    border-radius: 15px;
    text-align: center;
    color: white !important;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(198,40,40,0.20);
    animation: slideIn 0.7s ease;
}

.brand-box h2 {
    color: white !important;
    font-size: 21px;
    margin: 0;
    font-weight: 800;
}

.brand-box p {
    color: #FFECEC !important;
    font-size: 11px;
    margin-top: 7px;
}

/* HEADINGS */
h1, h2, h3 {
    color: #202124 !important;
    font-weight: 750 !important;
}

h1 {
    letter-spacing: -1px;
}

p {
    color: #555B66;
}

/* HERO SECTION */
.hero-section {
    background: linear-gradient(120deg, #FFFFFF, #FFF3F3);
    border: 1px solid #F0DADA;
    border-left: 5px solid #C62828;
    padding: 28px;
    border-radius: 17px;
    margin-bottom: 28px;
    animation: fadeIn 0.8s ease;
}

.hero-section h1 {
    color: #B71C1C !important;
    font-size: 30px;
    margin-bottom: 8px;
}

.hero-section p {
    color: #626262;
    font-size: 14px;
}

/* PAGE HEADER */
.page-header {
    border-bottom: 2px solid #EDEDED;
    padding-bottom: 15px;
    margin-bottom: 25px;
}

.page-header h1 {
    font-size: 30px;
    color: #B71C1C !important;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(0,0,0,0.035);
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    border-color: #E57373;
    box-shadow: 0 8px 20px rgba(198,40,40,0.09);
}

div[data-testid="stMetricLabel"] {
    color: #777777;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #B71C1C;
    font-weight: 800;
}

/* CUSTOM CARDS */
.custom-card {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 15px;
    padding: 23px;
    margin-bottom: 18px;
    box-shadow: 0 4px 14px rgba(0,0,0,0.035);
    transition: all 0.3s ease;
}

.custom-card:hover {
    transform: translateY(-4px);
    border-color: #E57373;
    box-shadow: 0 8px 22px rgba(198,40,40,0.08);
}

/* BUTTONS */
.stButton > button {
    background: linear-gradient(135deg, #B71C1C, #E53935);
    color: #FFFFFF !important;
    border: none;
    border-radius: 9px;
    padding: 10px 22px;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #8E0000, #C62828);
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(198,40,40,0.2);
}

/* INPUT FIELDS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF !important;
    color: #202124 !important;
    border: 1px solid #DADADA !important;
    border-radius: 9px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #C62828 !important;
    box-shadow: 0 0 0 2px rgba(198,40,40,0.1) !important;
}

/* SELECT BOX */
div[data-baseweb="select"] > div {
    background: #FFFFFF;
    border-color: #DADADA;
    border-radius: 9px;
}

/* FILE UPLOADER */
div[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 2px dashed #E57373;
    border-radius: 14px;
    padding: 18px;
}

/* TABS */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #EAEAEA;
}

.stTabs [data-baseweb="tab"] {
    color: #666666;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #C62828 !important;
    border-bottom-color: #C62828 !important;
}

/* DATAFRAMES */
div[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 12px;
    overflow: hidden;
}

/* CHARTS */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 14px;
    padding: 12px;
}

/* EXPANDERS */
.streamlit-expanderHeader {
    background: #FFFFFF;
    border-radius: 9px;
    color: #333333;
    font-weight: 600;
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 11px;
}

/* CHAT */
div[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 13px;
    padding: 12px;
    margin-bottom: 10px;
}

/* PROGRESS */
.stProgress > div > div > div {
    background: #C62828;
}

/* DIVIDER */
hr {
    border-color: #EAEAEA;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #999999;
    font-size: 12px;
    padding: 25px 0 10px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# LOGIN / SIGNUP
# --------------------------------------------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero-section">
        <h1>Document AI Verification System</h1>
        <p>Smart document verification, intelligent analysis and secure document management.</p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, signup_tab = st.tabs(["Login", "Create Account"])

    with login_tab:
        login_form()

    with signup_tab:
        signup_form()

    st.stop()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div class="brand-box">
        <h2>🛡️ DOCUMENT AI</h2>
        <p>INTELLIGENT VERIFICATION SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Navigation")

    pages = {
        "Dashboard": "📊",
        "Verify Document": "📄",
        "Ask AI": "🤖",
        "Report History": "📁"
    }

    selected_page = st.radio(
        "Go to",
        list(pages.keys()),
        index=list(pages.keys()).index(st.session_state.page),
        format_func=lambda page: f"{pages[page]}  {page}",
        label_visibility="collapsed"
    )

    st.session_state.page = selected_page

    st.divider()

    st.markdown("### Account")

    st.markdown(
        f"""
        <div class="custom-card">
            <p style="font-size:12px;color:#888;margin-bottom:5px;">
                LOGGED IN AS
            </p>
            <p style="font-size:14px;font-weight:700;color:#B71C1C;">
                {st.session_state.user_email}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🚪 Logout", use_container_width=True):
        logout()
        st.rerun()

    st.markdown("""
    <div class="footer">
        Document AI v1.0<br>
        Secure • Smart • Reliable
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

page_descriptions = {
    "Dashboard": "Monitor document verification activity and system performance.",
    "Verify Document": "Upload and analyze documents with intelligent verification.",
    "Ask AI": "Interact with your AI assistant for document-related queries.",
    "Report History": "Access your previous document verification reports."
}

page_icons = {
    "Dashboard": "📊",
    "Verify Document": "📄",
    "Ask AI": "🤖",
    "Report History": "📁"
}

st.markdown(
    f"""
    <div class="page-header">
        <h1>{page_icons[st.session_state.page]} {st.session_state.page}</h1>
        <p>{page_descriptions[st.session_state.page]}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# PAGE ROUTING
# --------------------------------------------------

if st.session_state.page == "Dashboard":
    show_dashboard()

elif st.session_state.page == "Verify Document":
    show_verification()

elif st.session_state.page == "Ask AI":
    show_assistant()

elif st.session_state.page == "Report History":
    show_history()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    © 2026 Document AI Verification System
    | Powered by Artificial Intelligence
</div>
""", unsafe_allow_html=True)


