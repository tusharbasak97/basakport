"""Contact, Validated Inquiry Builder & Recruiter Exports."""

import json
import re
import urllib.parse
import streamlit as st
from data.profile import PERSONAL, RESUME_PATH
from views.common import render_footer


def _build_vcard() -> str:
    return "\n".join([
        "BEGIN:VCARD",
        "VERSION:3.0",
        f"N:Basak;Tushar;;;",
        f"FN:{PERSONAL['name']}",
        f"TITLE:{PERSONAL['headline']}",
        f"EMAIL;TYPE=INTERNET:{PERSONAL['email']}",
        f"URL:{PERSONAL['portfolio']}",
        f"X-SOCIALPROFILE;type=linkedin:{PERSONAL['linkedin']}",
        f"X-SOCIALPROFILE;type=github:{PERSONAL['github']}",
        "END:VCARD",
        "",
    ])


def render() -> None:
    st.markdown('<div class="bp-section-kicker">Direct Channels & Exports</div>', unsafe_allow_html=True)
    st.title("Connect with Tushar Basak", anchor=False)
    st.caption("Reach out directly via email, LinkedIn, WhatsApp, or export my vCard & Resume.")

    c_left, c_right = st.columns([1.45, 1], gap="large")

    with c_left:
        with st.container(border=True):
            st.markdown("### Send a Structured Inquiry")
            with st.form("basakport_contact_form", clear_on_submit=False):
                name = st.text_input("Your Name", placeholder="Jane Doe")
                email = st.text_input("Your Email", placeholder="you@company.com")
                topic = st.selectbox(
                    "Inquiry Focus",
                    options=[
                        "Cybersecurity / SOC Role",
                        "IT Support / Infrastructure Role",
                        "Full-Stack Web Engineering",
                        "Project Collaboration / Consulting",
                    ],
                )
                message = st.text_area("Message", placeholder="Role details, project scope, or question...", height=130)
                submitted = st.form_submit_button("Prepare Message", icon=":material/send:", type="primary", width="stretch")

            if submitted:
                errors = []
                if not name.strip():
                    errors.append("Please enter your name.")
                if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email.strip()):
                    errors.append("Please enter a valid email address.")
                if len(message.strip()) < 10:
                    errors.append("Please write a short message (at least 10 characters).")

                if errors:
                    for err in errors:
                        st.error(err, icon=":material/error:")
                else:
                    subject = urllib.parse.quote(f"[{topic}] Message from {name.strip()}")
                    body = urllib.parse.quote(f"From: {name.strip()} <{email.strip()}>\n\n{message.strip()}")
                    mailto_url = f"mailto:{PERSONAL['email']}?subject={subject}&body={body}"
                    st.success("Inquiry validated and formatted! Send via your email client or WhatsApp below.", icon=":material/check_circle:")
                    b1, b2 = st.columns(2)
                    with b1:
                        st.link_button("Open in Email Client", mailto_url, icon=":material/mail:", width="stretch", type="primary")
                    with b2:
                        st.link_button("Message on WhatsApp", PERSONAL["whatsapp"], icon=":material/chat:", width="stretch")

    with c_right:
        with st.container(border=True):
            st.markdown("### Direct Profiles")
            st.markdown(f"- **Email:** `{PERSONAL['email']}`")
            st.markdown(f"- **Location:** `{PERSONAL['location']}`")
            st.markdown(f"- **Degree:** `{PERSONAL['degree']}`")
            st.write("")
            st.link_button("Production Portfolio (Vercel)", PERSONAL["portfolio"], icon=":material/public:", width="stretch")
            st.link_button("Link-in-Bio Hub", PERSONAL["bio_hub"], icon=":material/hub:", width="stretch")
            st.link_button("LinkedIn (/in/tusharbasak97)", PERSONAL["linkedin"], icon=":material/person:", width="stretch")
            st.link_button("GitHub (@tusharbasak97)", PERSONAL["github"], icon=":material/code:", width="stretch")
            st.link_button("TryHackMe (/p/tusharbasak97)", PERSONAL["tryhackme"], icon=":material/shield:", width="stretch")

        with st.container(border=True):
            st.markdown("### Portable Exports")
            if RESUME_PATH.exists():
                st.download_button(
                    "Download Resume PDF",
                    data=RESUME_PATH.read_bytes(),
                    file_name="Tushar_Basak_Resume.pdf",
                    mime="application/pdf",
                    icon=":material/description:",
                    width="stretch",
                )
            st.download_button(
                "Download Contact vCard (.vcf)",
                data=_build_vcard(),
                file_name="Tushar_Basak.vcf",
                mime="text/vcard",
                icon=":material/contact_page:",
                width="stretch",
            )
            st.download_button(
                "Export Profile JSON",
                data=json.dumps(PERSONAL, indent=2),
                file_name="tushar_basak_profile.json",
                mime="application/json",
                icon=":material/data_object:",
                width="stretch",
            )

    render_footer()


render()
