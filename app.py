import httpx
import streamlit as st

import config
from frontend.components.status_card import render_status_card


st.set_page_config(
    page_title="ResumeScore.AI",
    page_icon="R",
    layout="wide",
    initial_sidebar_state="expanded",
)


def check_backend_status() -> tuple[bool, str]:
    try:
        response = httpx.get(
            f"{config.BACKEND_API_URL}/health",
            timeout=config.API_TIMEOUT_SECONDS,
        )
        response.raise_for_status()
        data = response.json()
        return True, data.get("status", "connected")
    except httpx.TimeoutException:
        return False, "Backend request timed out"
    except (httpx.RequestError, httpx.HTTPStatusError, ValueError):
        return False, "Backend unavailable"


def main() -> None:
    st.markdown(
        """
        <style>
        .main { background-color: #f8fafc; }
        .block-container { padding-top: 2rem; }
        h1, h2, h3 { color: #0f172a; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    with st.sidebar:
        st.title("ResumeScore.AI")
        st.caption("AI-powered resume intelligence")
        page = st.radio(
            "Navigation",
            ["Home", "Resume Analysis", "Job Matching", "Dashboard"],
            label_visibility="collapsed",
        )
        st.divider()
        backend_online, backend_detail = check_backend_status()
        render_status_card(
            "Backend",
            "Connected" if backend_online else "Offline",
            backend_detail,
            backend_online,
        )

    if page == "Home":
        st.title("Build a stronger application")
        st.write(
            "ResumeScore.AI will help candidates understand how a resume aligns "
            "with a role and identify improvement opportunities."
        )

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Resume Analysis", "Coming soon")
        with col2:
            st.metric("Job Matching", "Coming soon")
        with col3:
            st.metric("ATS Insights", "Coming soon")

        st.subheader("Resume and job description")
        left, right = st.columns(2)
        with left:
            st.file_uploader(
                "Upload resume",
                type=["pdf", "doc", "docx"],
                disabled=True,
                help="Resume processing is planned for Phase 2.",
            )
        with right:
            st.text_area(
                "Job description",
                placeholder="Job description input will be available in a future phase.",
                disabled=True,
                height=180,
            )

        st.info("Phase 1 foundation only. Resume parsing and AI analysis are not implemented.")

    elif page == "Resume Analysis":
        st.title("Resume Analysis")
        st.warning("Resume analysis is coming soon in a future phase.")
    elif page == "Job Matching":
        st.title("Job Matching")
        st.warning("Job matching is coming soon in a future phase.")
    else:
        st.title("Analysis Dashboard")
        st.info("The dashboard will become available after resume analysis is implemented.")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Resume Score", "--")
        with col2:
            st.metric("Job Match", "--")


if __name__ == "__main__":
    main()
