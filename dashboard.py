import streamlit as st
from database import get_user_reports

def show_dashboard():
    st.title("Dashboard")
    st.write("Welcome to your AI-powered document review workspace.")
    reports = get_user_reports(st.session_state.user_id)
    a, b = st.columns(2)
    a.metric("Reports created", len(reports))
    b.metric("Latest review", reports[0].created_at.strftime("%d %b %Y") if reports else "—")
    st.subheader("Get started")
    st.markdown("- Open **Verify document** to upload a PDF, DOCX, or TXT file.\n- Review the AI findings and save a report.\n- Open **Ask AI** to ask questions about the currently loaded document.\n- Use **Report history** to revisit earlier reviews.")
    st.info("AI findings are decision-support only. Confirm important details with the issuing organization.")
