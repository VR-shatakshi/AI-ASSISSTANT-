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
    page_title="DocuShield | Smart Document AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# PREMIUM UI STYLING
# =====================================================

st.markdown("""
<style>

/* GLOBAL */
.stApp {
    background: #F5F7FB;
    color: #1E293B;
}

.block-container {
    max-width: 1450px;
    padding: 2rem 2.5rem;
}

/* TYPOGRAPHY */
h1, h2, h3, h4 {
    color: #14213D !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

p, li, label {
    color: #475569;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: #101D35;
    border-right: 1px solid #263752;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #A9B9D0 !important;
}

/* SIDEBAR RADIO */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 10px;
}

[data-testid="stSidebar"] [role="radio"] {
    background: #1C2D4B;
    border: 1px solid #2A3E60;
    padding: 12px 14px;
    border-radius: 10px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [role="radio"]:hover {
    background: #29446C;
}

/* BUTTONS */
.stButton > button {
    background: #2563EB;
    color: white !important;
    border: 1px solid #2563EB;
    border-radius: 10px;
    min-height: 42px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button p {
    color: white !important;
}

.stButton > button:hover {
    background: #1D4ED8;
    border-color: #1D4ED8;
    transform: translateY(-1px);
}

/* INPUT FIELDS */
.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background: #FFFFFF !important;
    color: #14213D !important;
    border: 1px solid #D5DEEB !important;
    border-radius: 10px !important;
    min-height: 42px;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label {
    color: #24324A !important;
    font-weight: 600 !important;
}

input::placeholder,
textarea::placeholder {
    color: #8794A8 !important;
    opacity: 1 !important;
}

/* SELECT BOX */
.stSelectbox div[data-baseweb="select"] {
    background: white;
    color: #14213D;
}

/* TABS */
.stTabs [data-baseweb="tab"] {
    color: #475569 !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #2563EB !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 22px;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #14213D !important;
}

/* FILE UPLOADER */
[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 1px dashed #9BAFCB;
    border-radius: 14px;
    padding: 18px;
}

/* ALERTS */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* DATAFRAME */
[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    background: white;
}

/* DIVIDERS */
hr {
    border-color: #E2E8F0;
}

/* CHECKBOX */
.stCheckbox label {
    color: #334155 !important;
}

/* RESPONSIVE */
@media (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# DATABASE
# =====================================================

init_db()


# =====================================================
# SESSION STATE
# =====================================================

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# =====================================================
# LOGIN / SIGNUP
# =====================================================

if not st.session_state.user_id:

    st.markdown("""
    <div style="
        text-align:center;
        padding:35px 10px 20px 10px;
    ">
        <div style="font-size:48px;">🛡️</div>

        <h1 style="
            font-size:38px;
            margin:5px 0;
            color:#14213D;
        ">
            DocuShield
        </h1>

        <p style="
            font-size:16px;
            color:#64748B;
        ">
            Intelligent Document Verification Platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("### Welcome")

        st.caption(
            "Access your secure AI document workspace."
        )

        login_tab, signup_tab = st.tabs([
            "🔐 Sign In",
            "✨ Create Account"
        ])

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.markdown("""
    <div style="padding:15px 5px 10px 5px;">
        <div style="font-size:32px;">🛡️</div>

        <h2 style="
            color:#FFFFFF !important;
            margin:0;
            font-size:25px;
        ">
            DocuShield
        </h2>

        <p style="
            color:#A9B9D0;
            font-size:11px;
            letter-spacing:2px;
        ">
            SMART DOCUMENT AI
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### WORKSPACE")

    page = st.radio(
        "Navigation",
        [
            "🏠  Dashboard",
            "📄  Verify Document",
            "🤖  AI Assistant",
            "📚  Report History"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### ACCOUNT")

    st.caption(
        f"Signed in as\n{st.session_state.user_email}"
    )

    if st.button(
        "↪ Log Out",
        use_container_width=True
    ):
        logout()
        st.rerun()


# =====================================================
# PAGE HEADER
# =====================================================

page_headers = {
    "🏠  Dashboard": (
        "Dashboard",
        "Your document verification overview."
    ),
    "📄  Verify Document": (
        "Document Verification",
        "Upload, analyze, and verify your documents."
    ),
    "🤖  AI Assistant": (
        "AI Assistant",
        "Get intelligent answers and document insights."
    ),
    "📚  Report History": (
        "Report History",
        "Access your previous document verification reports."
    )
}

title, subtitle = page_headers[page]

st.markdown(f"""
<div style="
    background:white;
    padding:22px 26px;
    border-radius:15px;
    border:1px solid #E2E8F0;
    margin-bottom:25px;
">
    <h1 style="
        margin:0;
        font-size:29px;
        color:#14213D;
    ">
        {title}
    </h1>

    <p style="
        margin:7px 0 0 0;
        color:#64748B;
        font-size:14px;
    ">
        {subtitle}
    </p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# PAGE ROUTING
# =====================================================

if page == "🏠  Dashboard":

    show_dashboard()

elif page == "📄  Verify Document":

    show_verification()

elif page == "🤖  AI Assistant":

    show_assistant()

elif page == "📚  Report History":

    show_history()

