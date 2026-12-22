"""Helper UI footer and formatting utilities."""

import streamlit as st
from data.profile import APP_VERSION, PERSONAL


def render_footer() -> None:
    st.markdown(
        f"""
        <div class="bp-footer">
          <span><strong>BasakPort v{APP_VERSION}</strong> · Built with Streamlit {st.__version__} · Tushar Basak ({PERSONAL['handle']})</span>
          <span>
            <a href="{PERSONAL['portfolio']}" target="_blank" rel="noopener noreferrer">Portfolio</a> ·
            <a href="{PERSONAL['bio_hub']}" target="_blank" rel="noopener noreferrer">Link-in-Bio</a> ·
            <a href="{PERSONAL['github']}" target="_blank" rel="noopener noreferrer">GitHub</a> ·
            <a href="{PERSONAL['linkedin']}" target="_blank" rel="noopener noreferrer">LinkedIn</a>
          </span>
        </div>
        """,
        unsafe_allow_html=True,
    )
