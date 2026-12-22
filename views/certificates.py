"""Credentials, Academic Degrees & 2027 Security Certification Roadmap."""

import plotly.graph_objects as go
import streamlit as st
from data.profile import CERTIFICATIONS, CERT_COVERAGE, EDUCATION, PERSONAL, STRIVE_PDF_PATH
from views.common import render_footer


def render() -> None:
    st.markdown('<div class="bp-section-kicker">Verified Credentials & Roadmap</div>', unsafe_allow_html=True)
    st.title("Certificates & Education", anchor=False)

    st.subheader("Verified Active Certification", anchor=False)
    with st.container(border=True):
        c1, c2 = st.columns([2.5, 1])
        with c1:
            st.badge("Active Credential", icon=":material/verified:", color="green")
            st.markdown("### Cybersecurity Trainee — Tata Strive | SAP India")
            st.caption("Issued Sep 07, 2024 · Validity: Lifetime")
            st.write(
                "Hands-on cybersecurity program covering defensive monitoring, network scanning, "
                "packet analysis, Linux hardening, and OWASP vulnerability assessment."
            )
        with c2:
            if STRIVE_PDF_PATH.exists():
                st.download_button(
                    "Download Certificate PDF",
                    data=STRIVE_PDF_PATH.read_bytes(),
                    file_name="Tata_Strive_Cybersecurity_Certificate.pdf",
                    mime="application/pdf",
                    icon=":material/download:",
                    width="stretch",
                    type="primary",
                )
            st.link_button(
                "Verify Online Copy",
                PERSONAL["strive_url"],
                icon=":material/open_in_new:",
                width="stretch",
            )

    st.write("")
    st.subheader("Academic Foundation", anchor=False)
    d1, d2 = st.columns(2, gap="medium")
    for col, edu in zip((d1, d2), EDUCATION):
        with col:
            with st.container(border=True):
                st.badge(edu["period"], icon=":material/school:", color="blue")
                st.markdown(f"**{edu['degree']}**")
                st.caption(f"{edu['institution']} · **{edu['score']}**")
                st.write(edu["details"])

    st.divider()
    st.subheader("2027 Certification Roadmap", anchor=False)
    status_filter = st.segmented_control("Filter Status", options=["All", "Active", "Planned (2027)"], default="All")

    left, right = st.columns([1.3, 1], gap="large")
    with left:
        for cert in CERTIFICATIONS:
            if status_filter and status_filter != "All" and cert["status"] != status_filter:
                continue
            with st.container(border=True):
                r_l, r_r = st.columns([3, 1])
                with r_l:
                    st.markdown(f"**{cert['name']}** — *{cert['issuer']}*")
                with r_r:
                    st.badge(cert["status"], color="green" if cert["status"] == "Active" else "gray")
                st.caption(f"Focus: {cert['domain']} · Timeline: {cert['timeline']}")
                st.write(cert["notes"])

    with right:
        with st.container(border=True):
            st.markdown("**Domain Coverage: Current Baseline vs 2027 Target**")
            domains = [d["Domain"] for d in CERT_COVERAGE]
            fig = go.Figure()
            fig.add_trace(
                go.Bar(
                    y=domains,
                    x=[d["Current"] for d in CERT_COVERAGE],
                    name="Current Baseline",
                    orientation="h",
                    marker_color="#10b981",
                )
            )
            fig.add_trace(
                go.Bar(
                    y=domains,
                    x=[d["Target_2027"] for d in CERT_COVERAGE],
                    name="2027 Target",
                    orientation="h",
                    marker_color="#38bdf8",
                )
            )
            fig.update_layout(
                barmode="group",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font=dict(color="#e5e7eb"),
                xaxis=dict(range=[0, 100], gridcolor="#1f2937"),
                yaxis=dict(autorange="reversed"),
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=10, r=10, t=35, b=10),
                height=360,
            )
            st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

    render_footer()


render()
