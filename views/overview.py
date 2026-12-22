"""Overview / Command Center page."""

import plotly.graph_objects as go
import streamlit as st
from data.profile import (
    APP_VERSION,
    EDUCATION,
    EXPERIENCE,
    HERO_IMG_PATH,
    PERSONAL,
    RADAR_METRICS,
    RESUME_PATH,
    SKILLS,
)
from views.common import render_footer


@st.dialog("Recruiter Quick Brief", width="medium")
def show_recruiter_dialog() -> None:
    st.markdown(f"**{PERSONAL['name']}** (`{PERSONAL['handle']}`)")
    st.caption(f"{PERSONAL['headline']} · {PERSONAL['degree']} · {PERSONAL['location']}")
    st.markdown(
        """
- **Target Roles:** Cybersecurity Analyst, SOC Analyst (L1/L2), IT Security / Infrastructure Engineer, Full-Stack Web Developer (Next.js / Python)
- **Verified Experience:** IT Support Engineer (`Oct'24 – Aug'26`) & Technical Consultant (`Jan'23 – May'24`) at *Secure Life HR Service Private Ltd.*
- **Verified Training:** Cybersecurity Trainee — *Tata Strive | SAP India* (`Sep 07, 2024`)
- **Education:** MCA (`8.92 CGPA`, Manipal University Jaipur) · B.Sc (`68.5% Distinction`, SVSU Meerut)
- **2027 Roadmap:** CompTIA Security+, eJPT, GIAC GSEC, CISSP, OSCP
"""
    )
    col_a, col_b = st.columns(2)
    with col_a:
        if RESUME_PATH.exists():
            st.download_button(
                "Download Resume PDF",
                data=RESUME_PATH.read_bytes(),
                file_name="Tushar_Basak_Resume.pdf",
                mime="application/pdf",
                icon=":material/download:",
                width="stretch",
            )
    with col_b:
        st.link_button(
            "Open tusharbasak.vercel.app",
            PERSONAL["portfolio"],
            icon=":material/open_in_new:",
            width="stretch",
        )


def render() -> None:
    hero_left, hero_right = st.columns([2.2, 1], gap="large")

    with hero_left:
        st.markdown(
            f'<div class="bp-section-kicker">BasakPort v{APP_VERSION} · Security & Engineering Command Center</div>',
            unsafe_allow_html=True,
        )
        st.markdown(f'<h1 class="bp-hero-title">{PERSONAL["name"]}</h1>', unsafe_allow_html=True)
        st.markdown(f"**{PERSONAL['headline']}**")
        st.markdown(f'<p class="bp-hero-sub">{PERSONAL["summary"]}</p>', unsafe_allow_html=True)

        b1, b2, b3, b4 = st.columns([1.2, 1.1, 1.3, 1.4])
        with b1:
            st.badge("Tata Strive Certified", icon=":material/verified:", color="green")
        with b2:
            st.badge("MCA 8.92 CGPA", icon=":material/school:", color="blue")
        with b3:
            st.badge("22 Open-Source Repos", icon=":material/code:", color="gray")
        with b4:
            st.badge("Open to Roles · India", icon=":material/location_on:", color="primary")

        st.write("")
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            if RESUME_PATH.exists():
                st.download_button(
                    "Resume PDF",
                    data=RESUME_PATH.read_bytes(),
                    file_name="Tushar_Basak_Resume.pdf",
                    mime="application/pdf",
                    icon=":material/download:",
                    width="stretch",
                    type="primary",
                )
        with c2:
            st.link_button(
                "Main Portfolio",
                PERSONAL["portfolio"],
                icon=":material/public:",
                width="stretch",
            )
        with c3:
            st.link_button(
                "GitHub",
                PERSONAL["github"],
                icon=":material/terminal:",
                width="stretch",
            )
        with c4:
            if st.button("Recruiter Brief", icon=":material/badge:", width="stretch"):
                show_recruiter_dialog()

    with hero_right:
        with st.container(border=True):
            if HERO_IMG_PATH.exists():
                st.image(
                    str(HERO_IMG_PATH),
                    caption=f"{PERSONAL['name']} ({PERSONAL['handle']})",
                    alt=f"Portrait of {PERSONAL['name']}",
                    width="stretch",
                )
            st.markdown(f"**Direct:** `{PERSONAL['email']}`")
            st.link_button("LinkedIn", PERSONAL["linkedin"], icon=":material/person:", width="stretch")

    st.divider()

    # KPI Row with Streamlit 1.68+ native sparkline metrics
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(
            label="IT & Security Experience",
            value="3+ yrs",
            delta="Jan '23 – Aug '26",
            border=True,
            chart_data=[12, 16, 20, 24, 28, 32, 36, 40],
            chart_type="area",
        )
    with m2:
        st.metric(
            label="Academic Distinction",
            value="8.92 CGPA",
            delta="MCA · Zero Backlogs",
            border=True,
            chart_data=[6.85, 8.2, 8.5, 8.75, 8.92],
            chart_type="line",
        )
    with m3:
        st.metric(
            label="GitHub Portfolio Ecosystem",
            value="22 Repos",
            delta="9 Flagship Deployed",
            border=True,
            chart_data=[3, 5, 8, 12, 16, 19, 22],
            chart_type="bar",
        )
    with m4:
        st.metric(
            label="Verified Certification",
            value="Tata Strive",
            delta="Sep 07, 2024 · +5 Planned 2027",
            border=True,
        )

    st.write("")

    # Interactive Capability Lens + Radar Visualization
    st.subheader("Technical Capabilities & Focus Lens", anchor=False)
    lens = st.segmented_control(
        "Filter capability focus",
        options=["All", "Cybersecurity", "IT Infrastructure", "Full-Stack Web"],
        default="All",
        label_visibility="collapsed",
    )

    chart_col, bars_col = st.columns([1.05, 1.25], gap="large")
    with chart_col:
        with st.container(border=True):
            fig = go.Figure()
            fig.add_trace(
                go.Scatterpolar(
                    r=RADAR_METRICS["Scores"] + [RADAR_METRICS["Scores"][0]],
                    theta=RADAR_METRICS["Dimensions"] + [RADAR_METRICS["Dimensions"][0]],
                    fill="toself",
                    fillcolor="rgba(16, 185, 129, 0.18)",
                    line=dict(color="#10b981", width=2),
                    name="Capability Index",
                )
            )
            fig.update_layout(
                polar=dict(
                    bgcolor="rgba(0,0,0,0)",
                    radialaxis=dict(visible=True, range=[0, 100], gridcolor="#1f2937", tickfont=dict(color="#94a3b8", size=10)),
                    angularaxis=dict(gridcolor="#1f2937", tickfont=dict(color="#e5e7eb", size=11)),
                ),
                showlegend=False,
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                margin=dict(l=45, r=45, t=30, b=30),
                height=340,
            )
            st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})

    with bars_col:
        filtered_skills = [
            s for s in SKILLS
            if lens in (None, "All") or s["category"] == lens or s["focus"] == lens
        ]
        with st.container(border=True):
            st.markdown(f"**Filtered Stack ({len(filtered_skills)} competencies)**")
            for item in filtered_skills:
                st.progress(item["level"] / 100, text=f"{item['skill']} — {item['level']}%")

    st.write("")

    # Interactive Experience & Education Explorer
    st.subheader("Experience & Academic Track", anchor=False)
    tab_exp, tab_edu = st.tabs(["Work & Training History", "Education"])
    with tab_exp:
        for job in EXPERIENCE:
            with st.container(border=True):
                top_l, top_r = st.columns([3, 1])
                with top_l:
                    st.markdown(f"**{job['role']}** — *{job['org']}*")
                with top_r:
                    st.badge(job["period"], color="primary")
                for bullet in job["highlights"]:
                    st.markdown(f"- {bullet}")
    with tab_edu:
        e1, e2 = st.columns(2)
        for col, edu in zip((e1, e2), EDUCATION):
            with col:
                with st.container(border=True):
                    st.badge(edu["period"], color="blue")
                    st.markdown(f"**{edu['degree']}**")
                    st.caption(f"{edu['institution']} · {edu['score']}")
                    st.write(edu["details"])

    render_footer()


render()
