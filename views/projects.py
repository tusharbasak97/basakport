"""Interactive Project Explorer & Architecture Matrix."""

import streamlit as st
from data.profile import PROJECTS
from views.common import render_footer


@st.dialog("Project Architecture Inspector", width="medium")
def open_project_dialog(proj: dict) -> None:
    st.markdown(f"### {proj['title']}")
    st.badge(f"{proj['category']} · {proj['status']}", color="green" if proj["status"] == "Production" else "blue")
    st.write(proj["summary"])
    st.markdown("**Security & Engineering Controls**")
    st.info(proj["security"], icon=":material/security:")
    st.markdown("**Stack**")
    st.pills("Tech stack", options=proj["stack"], default=proj["stack"], selection_mode="multi", disabled=True, label_visibility="collapsed")
    links = st.columns(2)
    with links[0]:
        if proj["live_url"]:
            st.link_button("Open Live App", proj["live_url"], icon=":material/open_in_new:", width="stretch", type="primary")
    with links[1]:
        st.link_button("View GitHub Repo", proj["repo_url"], icon=":material/code:", width="stretch")


def render() -> None:
    st.markdown('<div class="bp-section-kicker">Ecosystem Explorer · 19 Showcased Builds</div>', unsafe_allow_html=True)
    st.title("Projects & Engineering Matrix", anchor=False)
    st.caption("Filter across live production Vercel/GitHub Pages apps, full-stack systems, and security tools.")

    categories = ["All"] + sorted({p["category"] for p in PROJECTS})
    f1, f2, f3 = st.columns([1.8, 1.4, 0.8])
    with f1:
        query = st.text_input("Search project, stack, or security feature", placeholder="e.g., PassG, Next.js, Prisma, CSP...")
    with f2:
        view_mode = st.segmented_control("View Mode", options=["Cards", "Matrix Table"], default="Cards")
    with f3:
        st.write("")
        live_only = st.toggle("Live URLs only", value=False)

    selected_cat = st.pills("Category", options=categories, default="All")

    q = query.strip().lower()
    filtered = []
    for p in PROJECTS:
        if selected_cat and selected_cat != "All" and p["category"] != selected_cat:
            continue
        if live_only and not p["live_url"]:
            continue
        if q:
            haystack = f"{p['title']} {p['category']} {' '.join(p['stack'])} {p['summary']} {p['security']}".lower()
            if q not in haystack:
                continue
        filtered.append(p)

    st.caption(f"Showing **{len(filtered)}** of {len(PROJECTS)} projects")

    if not filtered:
        st.warning("No matching projects found for that filter. Clear the search or choose 'All' categories.")
    elif view_mode == "Matrix Table":
        rows = [
            {
                "Project": p["title"],
                "Category": p["category"],
                "Status": p["status"],
                "Stack": p["stack"],
                "Live Demo": p["live_url"],
                "Source Repo": p["repo_url"],
            }
            for p in filtered
        ]
        st.dataframe(
            rows,
            width="stretch",
            hide_index=True,
            column_config={
                "Project": st.column_config.TextColumn("Project", width="medium"),
                "Category": st.column_config.TextColumn("Category"),
                "Status": st.column_config.TextColumn("Status"),
                "Stack": st.column_config.ListColumn("Tech Stack", width="medium"),
                "Live Demo": st.column_config.LinkColumn("Live Demo", display_text="Open Live"),
                "Source Repo": st.column_config.LinkColumn("GitHub", display_text="View Repo"),
            },
        )
    else:
        for idx in range(0, len(filtered), 2):
            cols = st.columns(2, gap="medium")
            for col, proj in zip(cols, filtered[idx : idx + 2]):
                with col:
                    with st.container(border=True):
                        h_l, h_r = st.columns([3, 1.3])
                        with h_l:
                            st.markdown(f"**{proj['title']}**")
                        with h_r:
                            color = "green" if proj["status"] == "Production" else "blue"
                            st.badge(proj["status"], color=color)

                        st.caption(f"{proj['category']} · {' · '.join(proj['stack'][:4])}")
                        st.write(proj["summary"])

                        b_cols = st.columns(3)
                        with b_cols[0]:
                            if st.button("Inspect", key=f"inspect_{proj['title']}", icon=":material/search:", width="stretch"):
                                open_project_dialog(proj)
                        with b_cols[1]:
                            if proj["live_url"]:
                                st.link_button("Live", proj["live_url"], icon=":material/open_in_new:", width="stretch")
                        with b_cols[2]:
                            st.link_button("Repo", proj["repo_url"], icon=":material/code:", width="stretch")

    render_footer()


render()
