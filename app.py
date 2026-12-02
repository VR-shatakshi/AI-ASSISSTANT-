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
import base64
from pathlib import Path

from auth import login_form, signup_form, logout
from database import init_db
from pages.dashboard import show_dashboard
from pages.verify import show_verification
from pages.assistant import show_assistant
from pages.history import show_history


# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Document AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# ==========================================
# LOAD BACKGROUND IMAGE
# ==========================================
BASE_DIR = Path(__file__).parent
BACKGROUND_PATH = BASE_DIR / "assets" / "background.png"

background_style = "background-color: #D9F3FF;"

if BACKGROUND_PATH.exists():
    with open(BACKGROUND_PATH, "rb") as image_file:
        encoded_image = base64.b64encode(
            image_file.read()
        ).decode("utf-8")

    background_style = f"""
        background-color: #D9F3FF;
        background-image:
            linear-gradient(
                rgba(217, 243, 255, 0.12),
                rgba(217, 243, 255, 0.12)
            ),
            url("data:image/png;base64,{encoded_image}");

        background-size: contain;
        background-position: center center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    """
else:
    st.warning(
        "Background image not found. "
        "Please place background.png inside the assets folder."
    )


# ==========================================
# SESSION STATE
# ==========================================
if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ==========================================
# CUSTOM CSS
# ==========================================
st.markdown(f"""
<style>

@import url(
'https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap'
);

/* GLOBAL */
html, body, [class*="css"] {{
    font-family: 'Poppins', sans-serif !important;
}}

.stApp {{
    {background_style}
    color: #000000 !important;
}}

/* MAIN CONTAINER */
.block-container {{
    padding: 2rem 3rem;
    max-width: 1500px;
    animation: appear 0.7s ease;
}}

/* ANIMATIONS */
@keyframes appear {{
    from {{
        opacity: 0;
        transform: translateY(15px);
    }}
    to {{
        opacity: 1;
        transform: translateY(0);
    }}
}}

@keyframes floatCard {{
    0% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-4px); }}
    100% {{ transform: translateY(0); }}
}}

/* GENERAL TEXT */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5,
.stApp h6 {{
    color: #000000;
}}

.stMarkdown strong {{
    color: #000000 !important;
}}

/* SIDEBAR */
section[data-testid="stSidebar"] {{
    background: rgba(225, 245, 254, 0.97);
    border-right: 2px solid #81D4FA;
}}

section[data-testid="stSidebar"] > div {{
    padding: 1.5rem 1rem;
}}

/* BRAND BOX */
.brand-box {{
    background: linear-gradient(135deg, #81D4FA, #29B6F6);
    border: 1px solid #0288D1;
    border-radius: 25px;
    padding: 25px 15px;
    text-align: center;
    margin-bottom: 25px;
    box-shadow: 0 8px 20px rgba(0,0,0,0.12);
}}

.brand-box h2 {{
    color: #000000 !important;
    font-size: 22px;
    margin: 0;
}}

.brand-box p {{
    color: #000000 !important;
    font-size: 11px;
    margin-top: 8px;
}}

/* SIDEBAR NAVIGATION */
section[data-testid="stSidebar"]
[data-testid="stRadio"] label {{
    background: #FFFFFF;
    border: 1px solid #B3E5FC;
    padding: 12px 14px;
    border-radius: 30px;
    margin-bottom: 8px;
    transition: all 0.3s ease;
}}

section[data-testid="stSidebar"]
[data-testid="stRadio"] label:hover {{
    border-color: #0288D1;
    background: #B3E5FC;
}}

/* PAGE HEADER */
.page-header {{
    background: rgba(255, 255, 255, 0.96);
    border: 1px solid #B3E5FC;
    border-left: 6px solid #0288D1;
    border-radius: 20px;
    padding: 25px 30px;
    margin-bottom: 28px;
    box-shadow: 0 5px 20px rgba(0,0,0,0.08);
    animation: appear 0.7s ease;
}}

.page-header h1 {{
    color: #000000 !important;
    font-size: 30px;
    margin: 0;
}}

.page-header p {{
    color: #000000 !important;
    margin-top: 8px;
}}

/* HERO SECTION */
.hero-section {{
    background: rgba(129, 212, 250, 0.96);
    border: 1px solid #29B6F6;
    border-radius: 28px;
    padding: 32px;
    margin-bottom: 25px;
    box-shadow: 0 10px 25px rgba(0,0,0,0.10);
    animation: appear 0.8s ease;
}}

.hero-section h1,
.hero-section p {{
    color: #000000 !important;
}}

/* METRIC CARDS */
div[data-testid="stMetric"] {{
    background: rgba(255,255,255,0.97);
    border: 1px solid #B3E5FC;
    border-radius: 25px;
    padding: 23px;
    min-height: 130px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.06);
    transition: all 0.3s ease;
}}

div[data-testid="stMetric"]:hover {{
    transform: translateY(-6px);
    border-color: #0288D1;
    box-shadow: 0 12px 25px rgba(2,136,209,0.15);
}}

div[data-testid="stMetricLabel"],
div[data-testid="stMetricValue"],
div[data-testid="stMetricDelta"] {{
    color: #000000 !important;
    font-weight: 700;
}}

div[data-testid="stMetricValue"] {{
    font-size: 30px;
    font-weight: 800;
}}

/* CUSTOM CARDS */
.custom-card {{
    background: rgba(255,255,255,0.97);
    border: 1px solid #B3E5FC;
    border-radius: 25px;
    padding: 25px;
    margin-bottom: 20px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.05);
    transition: all 0.3s ease;
}}

.custom-card:hover {{
    transform: translateY(-5px);
    border-color: #0288D1;
    box-shadow: 0 12px 25px rgba(2,136,209,0.12);
}}

/* CIRCULAR DASHBOARD ELEMENT */
.circle-card {{
    width: 145px;
    height: 145px;
    border: 9px solid #B3E5FC;
    border-top-color: #0288D1;
    border-right-color: #0288D1;
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    margin: 10px auto;
    background: #FFFFFF;
    box-shadow: 0 5px 20px rgba(2,136,209,0.10);
    animation: floatCard 3s ease-in-out infinite;
}}

.circle-card h2,
.circle-card p {{
    color: #000000 !important;
}}

/* BUTTONS */
.stButton > button {{
    background: #FFFFFF;
    color: #000000 !important;
    border: 2px solid #0288D1;
    border-radius: 30px;
    padding: 11px 22px;
    font-weight: 700;
    transition: all 0.3s ease;
}}

.stButton > button:hover {{
    background: #0288D1;
    color: #FFFFFF !important;
    border-color: #0288D1;
    transform: translateY(-3px);
    box-shadow: 0 6px 18px rgba(2,136,209,0.20);
}}

/* INPUT FIELDS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input,
.stDateInput input {{
    background: #FFFFFF !important;
    color: #000000 !important;
    border: 1px solid #81D4FA !important;
    border-radius: 15px !important;
}}

.stTextInput input:focus,
.stTextArea textarea:focus {{
    border-color: #0288D1 !important;
    box-shadow: 0 0 0 2px rgba(2,136,209,0.15) !important;
}}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {{
    background: #FFFFFF !important;
    color: #000000 !important;
}}

/* FILE UPLOADER */
div[data-testid="stFileUploader"] {{
    background: rgba(255,255,255,0.97);
    border: 2px dashed #0288D1;
    border-radius: 22px;
    padding: 20px;
}}

/* TABS */
.stTabs [data-baseweb="tab-list"] {{
    gap: 12px;
}}

.stTabs [data-baseweb="tab"] {{
    border-radius: 25px;
    color: #000000 !important;
    font-weight: 700;
}}

.stTabs [aria-selected="true"] {{
    color: #000000 !important;
    border-bottom-color: #0288D1 !important;
}}

/* TABLE */
div[data-testid="stDataFrame"] {{
    background: #FFFFFF;
    border-radius: 18px;
    border: 1px solid #B3E5FC;
}}

/* CHART */
div[data-testid="stPlotlyChart"] {{
    background: rgba(255,255,255,0.97);
    border: 1px solid #B3E5FC;
    border-radius: 22px;
    padding: 12px;
}}

/* CHAT */
div[data-testid="stChatMessage"] {{
    background: rgba(255,255,255,0.97);
    border: 1px solid #B3E5FC;
    border-radius: 20px;
    padding: 15px;
}}

/* EXPANDERS */
.streamlit-expanderHeader {{
    border-radius: 15px;
    background: #FFFFFF;
    color: #000000 !important;
    font-weight: 700;
}}

/* FOOTER */
.footer {{
    text-align: center;
    color: #000000 !important;
    padding: 25px 0;
    font-size: 12px;
}}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOGIN AND SIGNUP
# ==========================================
if not st.session_state.user_id:

    st.markdown("""
    <div class="hero-section">
        <h1>🛡️ Document AI</h1>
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


# ==========================================
# SIDEBAR
# ==========================================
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
        format_func=lambda page: f"{pages[page]}  {page}",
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
            <p style="font-weight:800;">
                {st.session_state.user_email}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button("Logout", use_container_width=True):
        logout()
        st.rerun()


# ==========================================
# PAGE INFORMATION
# ==========================================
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


# ==========================================
# PAGE ROUTING
# ==========================================
if st.session_state.page == "Dashboard":
    show_dashboard()

elif st.session_state.page == "Verify Document":
    show_verification()

elif st.session_state.page == "Ask AI":
    show_assistant()

elif st.session_state.page == "Report History":
    show_history()


# ==========================================
# FOOTER
# ==========================================
st.markdown("""
<div class="footer">
    © 2026 Document AI | Intelligent Verification Platform
</div>
""", unsafe_allow_html=True)



