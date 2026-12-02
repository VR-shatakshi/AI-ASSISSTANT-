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
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="DocuShield | AI Document Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==================================================
# 2. CUSTOM DESIGN AND CSS
# ==================================================

st.markdown("""
<style>

/* ---------- GLOBAL THEME ---------- */

.stApp {
    background-color: #F4F7FC;
    color: #1E293B;
    font-family: Arial, sans-serif;
}

.block-container {
    padding: 2rem 2.5rem;
    max-width: 1400px;
}

/* ---------- HEADINGS ---------- */

h1, h2, h3, h4, h5, h6 {
    color: #172554 !important;
    font-weight: 700 !important;
}

.stMarkdown p {
    color: #475569;
    line-height: 1.6;
}

/* ---------- SIDEBAR ---------- */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #172554 0%,
        #1E3A5F 100%
    );
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #CBD5E1 !important;
}

/* ---------- SIDEBAR NAVIGATION ---------- */

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] [role="radio"] {
    background-color: rgba(255,255,255,0.08);
    border-radius: 9px;
    padding: 11px;
    border: 1px solid transparent;
}

[data-testid="stSidebar"] [role="radio"]:hover {
    background-color: rgba(255,255,255,0.17);
}

/* ---------- BUTTONS ---------- */

.stButton > button {
    background-color: #2563EB;
    color: #FFFFFF !important;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button p {
    color: #FFFFFF !important;
}

.stButton > button:hover {
    background-color: #1D4ED8;
    color: #FFFFFF !important;
    border: none;
}

/* ---------- INPUT FIELDS ---------- */

.stTextInput input,
.stTextArea textarea,
.stNumberInput input {
    background-color: #FFFFFF !important;
    color: #172033 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stFileUploader label,
.stNumberInput label {
    color: #1E293B !important;
    font-weight: 600 !important;
}

input::placeholder,
textarea::placeholder {
    color: #64748B !important;
    opacity: 1 !important;
}

/* ---------- SELECT BOX ---------- */

.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF;
    color: #172033;
}

/* ---------- TABS ---------- */

.stTabs [data-baseweb="tab"] {
    color: #334155 !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #2563EB !important;
}

/* ---------- METRIC CARDS ---------- */

[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 2px 8px rgba(15,23,42,0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #172554 !important;
}

/* ---------- FILE UPLOADER ---------- */

[data-testid="stFileUploader"] {
    background-color: #FFFFFF;
    border: 1px dashed #94A3B8;
    border-radius: 12px;
    padding: 15px;
}

/* ---------- ALERTS ---------- */

[data-testid="stAlert"] {
    border-radius: 10px;
}

/* ---------- TABLES ---------- */

[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border-radius: 10px;
}

/* ---------- DIVIDERS ---------- */

hr {
    border-color: #E2E8F0;
}

/* ---------- CHECKBOX ---------- */

.stCheckbox label {
    color: #334155 !important;
}

/* ---------- FOOTER ---------- */

footer {
    visibility: hidden;
}

/* ---------- RESPONSIVE LAYOUT ---------- */

@media screen and (max-width: 768px) {
    .block-container {
        padding: 1rem;
    }
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. DATABASE INITIALIZATION
# ==================================================

init_db()


# ==================================================
# 4. SESSION STATE INITIALIZATION
# ==================================================

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# ==================================================
# 5. LOGIN AND SIGNUP PAGE
# ==================================================

if not st.session_state.user_id:

    st.markdown(
        """
        <div style="text-align:center; padding:20px 0;">
            <h1 style="color:#172554; font-size:36px;">
                🛡️ DocuShield
            </h1>
            <p style="color:#64748B; font-size:16px;">
                AI-Powered Document Verification Platform
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    left_space, center, right_space = st.columns(
        [1, 1.5, 1]
    )

    with center:

        st.markdown("### Welcome to DocuShield")

        st.caption(
            "Securely verify documents and get intelligent insights."
        )

        login_tab, signup_tab = st.tabs(
            ["🔐 Login", "✨ Create Account"]
        )

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# ==================================================
# 6. SIDEBAR
# ==================================================

with st.sidebar:

    st.markdown(
        """
        <div style="padding:10px 0;">
            <h2 style="color:white; margin-bottom:0;">
                🛡️ DocuShield
            </h2>
            <p style="color:#CBD5E1; font-size:12px;">
                AI DOCUMENT INTELLIGENCE
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### Navigation")

    page = st.radio(
        "Select Page",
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


# ==================================================
# 7. MAIN PAGE ROUTING
# ==================================================

if page == "🏠 Dashboard":

    show_dashboard()

elif page == "📄 Verify Document":

    show_verification()

elif page == "🤖 Ask AI":

    show_assistant()

elif page == "📚 Report History":

    show_history()


# ==================================================
# END OF APPLICATION
# ==================================================

