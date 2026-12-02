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
    page_title="DocuShield | AI Document Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #f5f7fb;
    color: #172033;
}

/* Main content spacing */
.block-container {
    padding: 2rem 2.5rem;
    max-width: 1400px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101c35, #172b4d);
}

[data-testid="stSidebar"] * {
    color: #ffffff !important;
}

/* Sidebar radio buttons */
[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 10px;
}

[data-testid="stSidebar"] [role="radio"] {
    background: rgba(255,255,255,0.06);
    padding: 12px;
    border-radius: 10px;
    border: 1px solid transparent;
}

[data-testid="stSidebar"] [role="radio"]:hover {
    background: rgba(255,255,255,0.14);
}

/* Headings */
h1, h2, h3 {
    color: #172b4d !important;
    font-weight: 700 !important;
}

/* Buttons */
.stButton > button {
    background: #2563eb;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 20px;
    font-weight: 600;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
    border: none;
    transform: translateY(-1px);
}

/* Inputs */
.stTextInput input,
.stTextArea textarea,
.stSelectbox div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    font-weight: 600;
}

/* Dividers */
hr {
    border-color: #e2e8f0;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Sidebar captions */
[data-testid="stSidebar"] .stCaption {
    color: #cbd5e1 !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATABASE INITIALIZATION
# --------------------------------------------------

init_db()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# --------------------------------------------------
# LOGIN / SIGNUP PAGE
# --------------------------------------------------

if not st.session_state.user_id:

    st.markdown(
        "<h1 style='text-align:center;'>🛡️ DocuShield</h1>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#64748b;'>"
        "AI-Powered Document Verification Platform"
        "</p>",
        unsafe_allow_html=True
    )

    st.divider()

    left, center, right = st.columns([1, 1.5, 1])

    with center:

        st.markdown("### Welcome Back")
        st.caption(
            "Sign in or create an account to continue."
        )

        login_tab, signup_tab = st.tabs(
            ["🔐 Login", "✨ Create Account"]
        )

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        "<h2 style='color:white;'>🛡️ DocuShield</h2>",
        unsafe_allow_html=True
    )

    st.caption("AI DOCUMENT INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Go to",
        [
            "🏠 Dashboard",
            "📄 Verify Document",
            "🤖 Ask AI",
            "📚 Report History"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### Account")

    st.caption(
        f"👤 {st.session_state.user_email}"
    )

    if st.button(
        "🚪 Log Out",
        use_container_width=True
    ):
        logout()
        st.rerun()


# --------------------------------------------------
# MAIN PAGE ROUTING
# --------------------------------------------------

if page == "🏠 Dashboard":

    show_dashboard()

elif page == "📄 Verify Document":

    show_verification()

elif page == "🤖 Ask AI":

    show_assistant()

elif page == "📚 Report History":

    show_history()

