"""Engineering Notes & Technical Writing."""

import streamlit as st
from data.profile import PERSONAL, WRITING
from views.common import render_footer


def render() -> None:
    st.markdown('<div class="bp-section-kicker">Technical Writing & Field Notes</div>', unsafe_allow_html=True)
    st.title("Engineering Notes & Blogs", anchor=False)
    st.caption("Concise architecture & AppSec writeups distilled from production builds.")

    topics = ["All"] + sorted({w["topic"] for w in WRITING})
    f_col, s_col = st.columns([2, 1.5])
    with f_col:
        chosen_topic = st.pills("Topic", options=topics, default="All")
    with s_col:
        search = st.text_input("Search notes", placeholder="e.g., HIBP, CSP, sanitizeHtml")

    for idx, article in enumerate(WRITING):
        if chosen_topic and chosen_topic != "All" and article["topic"] != chosen_topic:
            continue
        if search.strip() and search.strip().lower() not in f"{article['title']} {article['summary']}".lower():
            continue

        with st.container(border=True):
            top_l, top_r = st.columns([3.5, 1])
            with top_l:
                st.markdown(f"### {article['title']}")
            with top_r:
                st.badge(f"{article['topic']} · {article['read_time']}", color="blue")
            st.write(article["summary"])

            with st.expander("Key Implementation Takeaways & Snippet"):
                for bullet in article["takeaways"]:
                    st.markdown(f"- {bullet}")
                st.code(article["snippet"], language="typescript")

            b_l, b_r = st.columns([2.5, 1.5])
            with b_l:
                st.link_button("Read Articles on Medium", article["url"], icon=":material/open_in_new:")
            with b_r:
                rating = st.feedback("stars", key=f"note_rating_{idx}")
                if rating is not None:
                    st.toast(f"Rated {rating + 1}/5 stars — thank you!", icon=":material/star:")

    st.divider()
    st.link_button(
        "Follow @tusharbasak97 on Medium",
        PERSONAL["medium"],
        icon=":material/rss_feed:",
        type="primary",
    )

    render_footer()


render()
