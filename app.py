import streamlit as st
from auth import login_form, signup_form, logout
from database import init_db, get_user_reports
from pages.dashboard import show_dashboard
from pages.verify import show_verification
from pages.assistant import show_assistant
from pages.history import show_history

st.set_page_config(page_title="AI Document Assistant", page_icon="🛡️", layout="wide")
init_db()

if "user_id" not in st.session_state:
    st.session_state.user_id = None
if "user_email" not in st.session_state:
    st.session_state.user_email = None

if not st.session_state.user_id:
    st.title("🛡️ AI Document Verification Assistant")
    st.caption("Analyze documents, identify inconsistencies, and get clear next steps.")
    login_tab, signup_tab = st.tabs(["Login", "Create account"])
    with login_tab:
        login_form()
    with signup_tab:
        signup_form()
    st.stop()

with st.sidebar:
    st.title("🛡️ Document AI")
    st.caption(f"Signed in as {st.session_state.user_email}")
    page = st.radio("Navigation", ["Dashboard", "Verify document", "Ask AI", "Report history"])
    st.divider()
    if st.button("Log out", use_container_width=True):
        logout()
        st.rerun()

if page == "Dashboard":
    show_dashboard()
elif page == "Verify document":
    show_verification()
elif page == "Ask AI":
    show_assistant()
elif page == "Report history":
    show_history()
