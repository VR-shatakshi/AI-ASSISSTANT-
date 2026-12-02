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


# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

init_db()


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f4f7fc;
}

/* Main content animation */

.block-container {
    padding-top: 2rem;
    animation: fadeIn 0.7s ease-in-out;
}

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(15px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101d3a, #172d55);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

[data-testid="stSidebar"] button {
    border-radius: 10px;
}

/* Headings */

h1, h2, h3 {
    color: #172b4d;
    font-weight: 800;
}

/* Buttons */

.stButton > button {
    background: linear-gradient(90deg, #2563eb, #4f8cff);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.65rem 1.2rem;
    font-weight: 600;
    transition: all 0.25s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 7px 18px rgba(37, 99, 235, 0.25);
}

/* Inputs */

.stTextInput input,
.stTextArea textarea {
    border-radius: 10px;
}

/* Hero section */

.hero {
    background: linear-gradient(120deg, #142b55, #2563eb);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 8px 25px rgba(20, 43, 85, 0.15);
    animation: fadeIn 0.8s ease;
}

.hero h1 {
    color: white;
    font-size: 30px;
    margin-bottom: 8px;
}

.hero p {
    color: #e2eaff;
    font-size: 15px;
}

/* Section cards */

.info-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e7edf7;
    box-shadow: 0 4px 15px rgba(30, 50, 90, 0.05);
    transition: transform 0.25s ease, box-shadow 0.25s ease;
    margin-bottom: 15px;
}

.info-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(30, 50, 90, 0.10);
}

.info-card h3 {
    font-size: 17px;
    margin-bottom: 8px;
}

.info-card p {
    color: #64748b;
    font-size: 14px;
}

/* Hide Streamlit footer */

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "user_id" not in st.session_state:
    st.session_state.user_id = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None


# ---------------- LOGIN PAGE ----------------

if not st.session_state.user_id:

    st.markdown("""
    <div class="hero">
        <h1>🛡️ AI Document Verification Assistant</h1>
        <p>Verify documents, detect inconsistencies and get intelligent assistance.</p>
    </div>
    """, unsafe_allow_html=True)

    left, center, right = st.columns([1, 1.5, 1])

    with center:
        st.subheader("Welcome!")
        st.write("Sign in to access your document workspace.")

        login_tab, signup_tab = st.tabs(
            ["🔐 Login", "✨ Create Account"]
        )

        with login_tab:
            login_form()

        with signup_tab:
            signup_form()

    st.stop()


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px 5px;">
        <div style="font-size:42px;">🛡️</div>
        <h2 style="color:white; margin-bottom:0;">Document AI</h2>
        <p style="color:#cbd5e1; font-size:12px;">
            Intelligent Verification Platform
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "🏠 Dashboard",
            "📄 Verify Document",
            "🤖 Ask AI",
            "📊 Report History"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        f"""
        <div style="padding:10px; background:#ffffff15; border-radius:10px;">
            <p style="font-size:12px; color:#cbd5e1; margin:0;">
                SIGNED IN AS
            </p>
            <p style="font-size:14px; font-weight:600; margin:5px 0 0 0;">
                {st.session_state.user_email}
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")

    if st.button("🚪 Log Out", use_container_width=True):
        logout()
        st.rerun()


# ---------------- PAGE HEADER ----------------

page_titles = {
    "🏠 Dashboard": (
        "Welcome to Your Dashboard",
        "Monitor your document verification workspace."
    ),
    "📄 Verify Document": (
        "Document Verification",
        "Upload and analyze your documents with AI."
    ),
    "🤖 Ask AI": (
        "AI Assistant",
        "Ask questions and get intelligent document assistance."
    ),
    "📊 Report History": (
        "Verification History",
        "Review your previous document verification reports."
    )
}

title, subtitle = page_titles[page]

st.markdown(
    f"""
    <div style="margin-bottom:25px;">
        <h1 style="font-size:29px; margin-bottom:5px;">
            {title}
        </h1>
        <p style="color:#64748b; font-size:15px;">
            {subtitle}
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ---------------- PAGE ROUTING ----------------

if page == "🏠 Dashboard":
    show_dashboard()

elif page == "📄 Verify Document":
    show_verification()

elif page == "🤖 Ask AI":
    show_assistant()

elif page == "📊 Report History":
    show_history()


