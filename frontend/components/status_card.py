import streamlit as st


def render_status_card(title: str, status: str, detail: str, healthy: bool) -> None:
    color = "#16a34a" if healthy else "#dc2626"
    st.markdown(
        f"""
        <div style="border:1px solid #e2e8f0;border-radius:12px;padding:16px;
                    background:#ffffff;margin-bottom:12px;">
            <div style="display:flex;justify-content:space-between;align-items:center;">
                <strong style="color:#0f172a;">{title}</strong>
                <span style="color:{color};font-weight:700;">{status}</span>
            </div>
            <p style="color:#64748b;margin:8px 0 0;">{detail}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
