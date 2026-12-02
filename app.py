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
    page_title="Document AI Assisstant ",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# SESSION STATE
if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# PROFESSIONAL RED AND BLACK DESIGN
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* GLOBAL */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
}

.stApp {
    background: #ADD8E6 ! important ;
    color: #ADD8E6 !important;
}

.block-container {
    padding: 2rem 3rem;
    max-width: 1500px;
    animation: appear 0.7s ease;
}

@keyframes appear {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes floatCard {
    0% { transform: translateY(0); }
    50% { transform: translateY(-4px); }
    100% { transform: translateY(0); }
}

/* ALL TEXT */
.stApp p,
.stApp span,
.stApp label,
.stApp li {
    color: #242424;
}

h1, h2, h3, h4, h5, h6 {
    color: #B71C1C !important;
    font-weight: 800 !important;
}

.stMarkdown strong {
    color: #171717;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: #FAFAFA;
    border-right: 1px solid #EEEEEE;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

/* SIDEBAR BRAND */
.brand-box {
    background: #171717;
    border-radius: 25px;
    padding: 25px 15px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
}

.brand-box h2 {
    color: #FFFFFF !important;
    font-size: 22px;
    margin: 0;
}

.brand-box p {
    color: #FF7777 !important;
    font-size: 11px;
    margin-top: 8px;
}

/* SIDEBAR RADIO */
section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    padding: 12px 14px;
    border-radius: 30px;
    margin-bottom: 8px;
    transition: all 0.3s ease;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    border-color: #C62828;
    background: #FFF4F4;
}

/* PAGE TITLE */
.page-header {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-left: 6px solid #C62828;
    border-radius: 20px;
    padding: 25px 30px;
    margin-bottom: 28px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.035);
}

.page-header h1 {
    color: #B71C1C !important;
    font-size: 30px;
    margin: 0;
}

.page-header p {
    color: #333333 !important;
    margin-top: 8px;
}

/* HERO */
.hero-section {
    background: linear-gradient(135deg, #171717, #343434);
    border-radius: 28px;
    padding: 32px;
    margin-bottom: 25px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.10);
}

.hero-section h1 {
    color: #FFFFFF !important;
    font-size: 32px;
}

.hero-section p {
    color: #F0F0F0 !important;
}

/* ROUNDED METRIC CARDS */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 25px;
    padding: 23px;
    min-height: 130px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.045);
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
    border-color: #D32F2F;
    box-shadow: 0 12px 25px rgba(183,28,28,0.10);
}

div[data-testid="stMetricLabel"] {
    color: #333333 !important;
    font-weight: 700;
}

div[data-testid="stMetricValue"] {
    color: #B71C1C !important;
    font-size: 30px;
    font-weight: 800;
}

/* CUSTOM DASHBOARD CARDS */
.custom-card {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 25px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.04);
    transition: all 0.3s ease;
}

.custom-card:hover {
    transform: translateY(-5px);
    border-color: #D32F2F;
    box-shadow: 0 12px 25px rgba(183,28,28,0.09);
}

/* CIRCULAR DASHBOARD ELEMENT */
.circle-card {
    width: 145px;
    height: 145px;
    border: 9px solid #F4DADA;
    border-top-color: #C62828;
    border-right-color: #C62828;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin: 10px auto;
    background: #FFFFFF;
    box-shadow: 0 5px 20px rgba(183,28,28,0.08);
}

.circle-card h2 {
    color: #B71C1C !important;
    font-size: 27px;
    margin: 0;
}

.circle-card p {
    color: #222222 !important;
    font-size: 11px;
    font-weight: 700;
    margin: 0;
}

/* BUTTONS */
.stButton > button {
    background: #B71C1C;
    color: #FFFFFF !important;
    border: none;
    border-radius: 30px;
    padding: 11px 22px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: #171717;
    color: #FFFFFF !important;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(183,28,28,0.2);
}

/* INPUTS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF !important;
    color: #171717 !important;
    border: 1px solid #DDDDDD !important;
    border-radius: 15px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #C62828 !important;
    box-shadow: 0 0 0 2px rgba(198,40,40,0.10) !important;
}

/* FILE UPLOAD */
div[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 2px dashed #D32F2F;
    border-radius: 22px;
    padding: 20px;
}

/* TABS */
.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 25px;
    color: #222222 !important;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    color: #B71C1C !important;
    border-bottom-color: #B71C1C !important;
}

/* TABLE */
div[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border-radius: 18px;
    border: 1px solid #EEEEEE;
}

/* CHART */
div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 22px;
    padding: 12px;
}

/* CHAT */
div[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #EEEEEE;
    border-radius: 20px;
    padding: 15px;
}

/* ALERTS */
div[data-testid="stAlert"] {
    border-radius: 15px;
}

/* EXPANDERS */
.streamlit-expanderHeader {
    border-radius: 15px;
    background: #FAFAFA;
    font-weight: 700;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #777777 !important;
    padding: 25px 0;
    font-size: 12px;
}

</style>
""", unsafe_allow_html=True)


# LOGIN AND SIGNUP
if not st.session_state.user_id:

    st.markdown("""
    <div class="hero-section">
        <h1>🛡️ Document AI</h1>
        <p>Intelligent Document Verification and Analysis Platform</p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, signup_tab = st.tabs(["Login", "Create Account"])

    with login_tab:
        login_form()

    with signup_tab:
        signup_form()

    st.stop()


# SIDEBAR
with st.sidebar:

    st.markdown("""
    <div class="brand-box">
        <h2>🛡️ DOCUMENT AI</h2>
        <p>SMART DOCUMENT VERIFICATION</p>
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
        "Navigation",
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
            <p style="color:#777777;font-size:11px;">LOGGED IN AS</p>
            <p style="color:#B71C1C;font-weight:800;">
                {st.session_state.user_email}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Logout", use_container_width=True):
        logout()
        st.rerun()


# PAGE INFORMATION
page_info = {
    "Dashboard": (
        "📊 Dashboard",
        "Your document verification overview and performance."
    ),
    "Verify Document": (
        "📄 Document Verification",
        "Upload and verify your documents securely."
    ),
    "Ask AI": (
        "🤖 AI Assistant",
        "Ask questions and get intelligent document insights."
    ),
    "Report History": (
        "📁 Report History",
        "Manage and review your previous verification reports."
    )
}

title, description = page_info[st.session_state.page]

st.markdown(
    f"""
    <div class="page-header">
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """,
    unsafe_allow_html=True
)


# PAGE ROUTING
if st.session_state.page == "Dashboard":
    show_dashboard()

elif st.session_state.page == "Verify Document":
    show_verification()

elif st.session_state.page == "Ask AI":
    show_assistant()

elif st.session_state.page == "Report History":
    show_history()


# FOOTER
st.markdown("""
<div class="footer">
    © 2026 Document AI | Intelligent Verification Platform
</div>
""", unsafe_allow_html=True)
