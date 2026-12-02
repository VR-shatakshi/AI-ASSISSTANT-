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


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="Document AI Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# ==================================================
# SESSION STATE
# ==================================================

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap'
);

/* GLOBAL SETTINGS */

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif !important;
}

.stApp {
    background: #EAF6FF !important;
    color: #FFFFFF !important;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 2.5rem 3rem 2.5rem;
    animation: fadeIn 0.8s ease;
}

/* ANIMATIONS */

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(18px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideIn {
    from {
        opacity: 0;
        transform: translateX(-18px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes float {
    0%, 100% {
        transform: translateY(0);
    }
    50% {
        transform: translateY(-5px);
    }
}

@keyframes glow {
    0%, 100% {
        box-shadow: 0 5px 20px rgba(40, 127, 175, 0.15);
    }
    50% {
        box-shadow: 0 8px 28px rgba(40, 127, 175, 0.32);
    }
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #164B70,
        #0B304D
    ) !important;
    border-right: 2px solid #A8DDF8;
}

section[data-testid="stSidebar"] > div {
    padding: 1.5rem 1rem;
}

/* SIDEBAR TEXT */

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* Make all main text black */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6,
.stMarkdown,
.stMarkdown p,
.stMarkdown span,
[data-testid="stMetricLabel"],
[data-testid="stMetricValue"],
[data-testid="stMetricDelta"] {
    color: #000000 !important;
}

/* Sidebar text */
[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] label {
    color: #000000 !important;
}

/* Input text */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stSelectbox div,
.stMultiSelect div {
    color: #000000 !important;
}

/* Keep button text black */
.stButton button {
    color: #000000 !important;
}
/* BRAND CARD */

.brand-box {
    background: linear-gradient(
        135deg,
        #69C5F0,
        #287FAF
    );
    padding: 25px 12px;
    border-radius: 24px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 8px 22px rgba(0,0,0,0.15);
    animation: slideIn 0.8s ease;
}

.brand-box h2 {
    color: #FFFFFF !important;
    font-size: 21px;
    font-weight: 800;
    margin: 0;
}

.brand-box p {
    color: #FFFFFF !important;
    font-size: 10px;
    margin-top: 8px;
}

/* SIDEBAR NAVIGATION */

section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: rgba(255,255,255,0.10);
    border: 1px solid rgba(255,255,255,0.20);
    border-radius: 30px;
    padding: 12px;
    margin-bottom: 9px;
    transition: all 0.3s ease;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #398FC1;
    transform: translateX(4px);
}

/* GENERAL TEXT */

.stApp p,
.stApp span,
.stApp li,
.stApp label {
    color: #FFFFFF;
}

/* HEADINGS */

h1, h2, h3, h4, h5, h6 {
    color: #FFFFFF !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 700 !important;
}

/* PAGE HEADER */

.page-header {
    background: linear-gradient(
        120deg,
        #164B70,
        #287FAF
    );
    border: 1px solid #75BDE5;
    border-radius: 25px;
    padding: 26px 30px;
    margin-bottom: 28px;
    box-shadow: 0 8px 25px rgba(23,83,125,0.18);
    animation: fadeIn 0.7s ease;
}

.page-header h1 {
    color: #FFFFFF !important;
    font-size: 29px;
    margin: 0;
}

.page-header p {
    color: #FFFFFF !important;
    font-size: 13px;
    margin-top: 8px;
}

/* HERO CARD */

.hero-section {
    background: linear-gradient(
        135deg,
        #164B70,
        #287FAF
    );
    border: 1px solid #75BDE5;
    border-radius: 28px;
    padding: 35px;
    margin-bottom: 25px;
    box-shadow: 0 10px 28px rgba(23,83,125,0.18);
}

.hero-section h1 {
    color: #FFFFFF !important;
    font-size: 32px;
}

.hero-section p {
    color: #FFFFFF !important;
}

/* CENTERED DASHBOARD FRAME */

.st-key-dashboard_frame {
    background: linear-gradient(
        145deg,
        #164B70,
        #287FAF
    );
    border: 2px solid #8BD4F5;
    border-radius: 28px;
    padding: 28px;
    box-shadow: 0 12px 35px rgba(18,77,117,0.22);
    animation: fadeIn 0.9s ease;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: #287FAF;
    border: 1px solid #91D4F5;
    border-radius: 23px;
    padding: 20px;
    min-height: 125px;
    transition: all 0.3s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-5px);
    animation: glow 1.5s infinite;
}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricValue"],
div[data-testid="stMetricDelta"] {
    color: #FFFFFF !important;
}

/* CUSTOM CARDS */

.custom-card {
    background: #287FAF;
    border: 1px solid #91D4F5;
    border-radius: 23px;
    padding: 23px;
    margin-bottom: 18px;
    transition: all 0.3s ease;
    box-shadow: 0 5px 18px rgba(0,0,0,0.08);
}

.custom-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}

/* CIRCULAR INDICATORS */

.circle-card {
    width: 145px;
    height: 145px;
    border: 9px solid #A8DDF8;
    border-top-color: #FFFFFF;
    border-right-color: #FFFFFF;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin: 12px auto;
    background: #287FAF;
    animation: float 3s ease-in-out infinite;
}

.circle-card h2 {
    color: #FFFFFF !important;
    font-size: 27px;
    margin: 0;
}

.circle-card p {
    color: #FFFFFF !important;
    font-size: 11px;
    font-weight: 600;
    margin: 0;
}

/* BUTTONS */

.stButton > button {
    background: #FFFFFF !important;
    color: #164B70 !important;
    border: 2px solid #FFFFFF !important;
    border-radius: 30px !important;
    padding: 11px 22px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 700 !important;
    transition: all 0.3s ease !important;
}

.stButton > button:hover {
    background: #5AB8E8 !important;
    color: #FFFFFF !important;
    border-color: #FFFFFF !important;
    transform: translateY(-3px);
    box-shadow: 0 7px 20px rgba(0,0,0,0.15);
}

/* INPUT FIELDS */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input {
    background: #FFFFFF !important;
    color: #164B70 !important;
    border: 2px solid #A8D7F0 !important;
    border-radius: 13px !important;
    font-family: 'Poppins', sans-serif !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #66869B !important;
}

/* SELECT BOX */

div[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    border-radius: 13px !important;
}

/* FILE UPLOADER */

div[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.12);
    border: 2px dashed #A5DDF8;
    border-radius: 20px;
    padding: 20px;
}

/* TABS */

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    background: #287FAF;
    border-radius: 20px;
    color: #FFFFFF !important;
}

.stTabs [aria-selected="true"] {
    background: #164B70 !important;
    color: #FFFFFF !important;
}

/* CHARTS */

div[data-testid="stPlotlyChart"] {
    background: #FFFFFF;
    border: 1px solid #A8D7F0;
    border-radius: 20px;
    padding: 12px;
}

/* DATA TABLE */

div[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border-radius: 17px;
    overflow: hidden;
}

/* CHAT */

div[data-testid="stChatMessage"] {
    background: #287FAF;
    border: 1px solid #91D4F5;
    border-radius: 20px;
    padding: 15px;
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 15px;
}

/* EXPANDERS */

.streamlit-expanderHeader {
    background: #287FAF;
    border-radius: 15px;
    color: #FFFFFF !important;
}

/* DIVIDER */

hr {
    border-color: #A8D7F0;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #164B70 !important;
    font-size: 12px;
    padding: 25px 0;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# LOGIN AND SIGNUP
# ==================================================

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero-section">
        <h1>🛡️ DOCUMENT AI</h1>
        <p>
            Intelligent Document Verification
            and Analysis Platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    login_tab, signup_tab = st.tabs(
        ["Login", "Create Account"]
    )

    with login_tab:
        login_form()

    with signup_tab:
        signup_form()

    st.stop()


# ==================================================
# SIDEBAR
# ==================================================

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
        index=list(pages.keys()).index(
            st.session_state.page
        ),
        format_func=lambda page: (
            f"{pages[page]}  {page}"
        ),
        label_visibility="collapsed"
    )

    st.session_state.page = selected_page

    st.divider()

    st.markdown("### Account")

    st.markdown(
        f"""
        <div class="custom-card">
            <p style="font-size:11px;">
                LOGGED IN AS
            </p>
            <p style="font-weight:700;">
                {st.session_state.user_email}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("🚪 Logout", use_container_width=True):
        logout()
        st.rerun()


# ==================================================
# PAGE INFORMATION
# ==================================================

page_info = {
    "Dashboard": (
        "📊 Dashboard",
        "Your document verification overview and performance."
    ),
    "Verify Document": (
        "📄 Document Verification",
        "Upload and analyze your documents securely."
    ),
    "Ask AI": (
        "🤖 AI Assistant",
        "Get intelligent answers to your document questions."
    ),
    "Report History": (
        "📁 Report History",
        "View and manage your previous verification reports."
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


# ==================================================
# PAGE ROUTING
# ==================================================

if st.session_state.page == "Dashboard":

    left_space, center_area, right_space = st.columns(
        [0.6, 8, 0.6]
    )

    with center_area:

        with st.container(
            border=True,
            key="dashboard_frame"
        ):
            show_dashboard()


elif st.session_state.page == "Verify Document":

    show_verification()


elif st.session_state.page == "Ask AI":

    show_assistant()


elif st.session_state.page == "Report History":

    show_history()


# ==================================================
# FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    © 2026 Document AI Assistant
    <br>
    Smart • Secure • Intelligent
</div>
""", unsafe_allow_html=True)

