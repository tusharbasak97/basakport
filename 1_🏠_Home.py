"""BasakPort v1.68 — Multi-page Interactive Portfolio & Security Workbench."""

from pathlib import Path
import streamlit as st
from data.profile import APP_VERSION, LOGO_IMG_PATH, PERSONAL, RESUME_PATH

st.set_page_config(
    page_title=f"{PERSONAL['name']} | Portfolio v{APP_VERSION}",
    page_icon=":material/shield:",
    layout="wide",
    initial_sidebar_state="expanded",
)

CSS_PATH = Path(__file__).resolve().parent / "styles" / "theme.css"
if CSS_PATH.exists():
    st.markdown(f"<style>{CSS_PATH.read_text(encoding='utf-8')}</style>", unsafe_allow_html=True)

if LOGO_IMG_PATH.exists():
    st.logo(str(LOGO_IMG_PATH), size="medium", link=PERSONAL["portfolio"])

pages = {
    "Portfolio": [
        st.Page("views/overview.py", title="Command Center", icon=":material/home:", url_path="overview", default=True),
        st.Page("views/projects.py", title="Projects Matrix", icon=":material/deployed_code:", url_path="projects"),
        st.Page("views/certificates.py", title="Certificates & Degrees", icon=":material/verified:", url_path="certificates"),
    ],
    "Interactive Lab": [
        st.Page("views/security_lab.py", title="Security Workbench", icon=":material/terminal:", url_path="security-lab"),
        st.Page("views/writing.py", title="Engineering Notes", icon=":material/article:", url_path="writing"),
    ],
    "Connect": [
        st.Page("views/contact.py", title="Contact & Exports", icon=":material/mail:", url_path="contact"),
    ],
}

pg = st.navigation(pages, position="sidebar", expanded=True)

with st.sidebar:
    st.divider()
    st.markdown(f"**{PERSONAL['name']}** (`{PERSONAL['handle']}`)")
    st.caption(f"BasakPort v{APP_VERSION} · Streamlit {st.__version__}")
    if RESUME_PATH.exists():
        st.download_button(
            "Download Resume",
            data=RESUME_PATH.read_bytes(),
            file_name="Tushar_Basak_Resume.pdf",
            mime="application/pdf",
            icon=":material/download:",
            width="stretch",
        )
    st.link_button("Production Portfolio", PERSONAL["portfolio"], icon=":material/open_in_new:", width="stretch")
    st.link_button("Link-in-Bio Hub", PERSONAL["bio_hub"], icon=":material/hub:", width="stretch")

pg.run()
