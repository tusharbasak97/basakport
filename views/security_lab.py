"""Interactive Security Lab — Terminal Emulator, CSPRNG Password Auditor & Header Grader."""

import html
import math
import re
import secrets
import string
import streamlit as st
from data.profile import CERTIFICATIONS, EXPERIENCE, HEADER_PRESETS, PERSONAL, PROJECTS, SKILLS
from views.common import render_footer

WORD_BANK = [
    "anchor", "beacon", "cipher", "delta", "ember", "falcon", "granite", "harbor",
    "indigo", "kernel", "lantern", "matrix", "nebula", "obsidian", "packet", "quantum",
    "radar", "sentinel", "terminal", "uplink", "vector", "warden", "xenon", "zenith",
]


def _run_terminal_command(cmd_raw: str) -> str | None:
    cmd = cmd_raw.strip().lower()
    if cmd == "clear":
        return None
    if cmd == "help":
        return "\n".join([
            "Available commands:",
            "  help        - List interactive terminal commands",
            "  whoami      - Display identity and role summary",
            "  neofetch    - System & portfolio runtime specs",
            "  skills      - Print top technical & security capabilities",
            "  experience  - Print verified work & training timeline",
            "  projects    - List flagship repositories under @tusharbasak97",
            "  certs       - Active certificate & 2027 certification targets",
            "  contact     - Direct email, LinkedIn, GitHub & TryHackMe",
            "  clear       - Clear terminal history",
        ])
    if cmd == "whoami":
        return (
            f"Name      : {PERSONAL['name']} ({PERSONAL['handle']})\n"
            f"Alias     : {PERSONAL['alias']}\n"
            f"Role      : {PERSONAL['headline']}\n"
            f"Degree    : {PERSONAL['degree']}\n"
            f"Location  : {PERSONAL['location']}"
        )
    if cmd == "neofetch":
        return "\n".join([
            f"tushar@basakport-v1.68",
            "-------------------------",
            f"Runtime   : Python + Streamlit {st.__version__}",
            f"Portfolio : {PERSONAL['portfolio']}",
            f"Certs     : 1 Active (Tata Strive | SAP India), 5 Planned (2027)",
            f"Repos     : 22 active Git repositories",
        ])
    if cmd == "skills":
        return "\n".join(f"  {s['skill']:34s} [{s['level']}%]" for s in SKILLS)
    if cmd == "experience":
        return "\n".join(f"  {e['period']:14s} | {e['role']} @ {e['org']}" for e in EXPERIENCE)
    if cmd == "projects":
        return "\n".join(f"  [{p['status']:11s}] {p['title']} -> {p['repo_url']}" for p in PROJECTS[:10])
    if cmd == "certs":
        return "\n".join(f"  [{c['status']:14s}] {c['name']} ({c['issuer']} · {c['timeline']})" for c in CERTIFICATIONS)
    if cmd == "contact":
        return (
            f"  Email     : {PERSONAL['email']}\n"
            f"  Portfolio : {PERSONAL['portfolio']}\n"
            f"  GitHub    : {PERSONAL['github']}\n"
            f"  LinkedIn  : {PERSONAL['linkedin']}\n"
            f"  TryHackMe : {PERSONAL['tryhackme']}"
        )
    return f"Command not found: '{cmd_raw.strip()}'. Run 'help' for valid commands."


@st.fragment
def render_terminal_tab() -> None:
    if "bp_term_history" not in st.session_state:
        st.session_state.bp_term_history = [
            ("whoami", _run_terminal_command("whoami") or ""),
        ]

    st.caption("Click a quick command or enter one below (`help`, `neofetch`, `certs`, `projects`, `skills`, `clear`).")
    preset = st.pills(
        "Quick commands",
        options=["help", "whoami", "neofetch", "skills", "experience", "projects", "certs", "contact", "clear"],
        selection_mode="single",
        label_visibility="collapsed",
        key="term_preset_pill",
    )

    with st.form("term_input_form", clear_on_submit=True):
        in_col, btn_col = st.columns([4, 1])
        with in_col:
            typed_cmd = st.text_input("Terminal prompt", placeholder="tushar@cybersec:~$ help", label_visibility="collapsed")
        with btn_col:
            run_clicked = st.form_submit_button("Execute", icon=":material/play_arrow:", width="stretch")

    active_cmd = None
    if run_clicked and typed_cmd.strip():
        active_cmd = typed_cmd.strip()
    elif preset and preset != st.session_state.get("term_last_pill"):
        st.session_state.term_last_pill = preset
        active_cmd = preset

    if active_cmd:
        res = _run_terminal_command(active_cmd)
        if res is None:
            st.session_state.bp_term_history = []
        else:
            st.session_state.bp_term_history.append((active_cmd, res))
            st.session_state.bp_term_history = st.session_state.bp_term_history[-8:]

    rendered_lines = []
    for cmd, out in st.session_state.bp_term_history:
        rendered_lines.append(f"$ {cmd}\n{out}")
    terminal_text = "\n\n".join(rendered_lines) if rendered_lines else "$ # Terminal cleared — run 'help' to begin."
    st.markdown(f'<div class="bp-terminal-box">{html.escape(terminal_text)}</div>', unsafe_allow_html=True)


def _audit_password(pwd: str) -> tuple[float, str, list[str]]:
    if not pwd:
        return 0.0, "Empty", ["Enter a password to audit."]
    pool = 0
    if any(c.islower() for c in pwd):
        pool += 26
    if any(c.isupper() for c in pwd):
        pool += 26
    if any(c.isdigit() for c in pwd):
        pool += 10
    if any(c in string.punctuation for c in pwd):
        pool += 32
    if any(ord(c) > 127 for c in pwd):
        pool += 64
    pool = max(pool, 1)
    bits = len(pwd) * math.log2(pool)

    warnings = []
    if len(pwd) < 12:
        warnings.append("Short length (< 12 chars); prefer >= 14 characters or 4+ random words.")
    if re.search(r"(.)\1\1", pwd):
        warnings.append("Repeated identical characters reduce effective entropy.")
    if any(seq in pwd.lower() for seq in ("1234", "qwerty", "password", "admin", "letmein")):
        warnings.append("Matches common dictionary/keyboard walk substring.")
    if re.search(r"(19\d\d|20[0-2]\d)", pwd):
        warnings.append("Contains a predictable calendar year pattern.")
    if len(warnings) == 0:
        warnings.append("No common sequence, repetition, or year pattern heuristics triggered.")

    if bits >= 80 and len(warnings) == 1 and "No common" in warnings[0]:
        tier = "Strong"
    elif bits >= 56:
        tier = "Moderate"
    else:
        tier = "Weak"
    return bits, tier, warnings


@st.fragment
def render_crypto_tab() -> None:
    st.caption("Local Python `secrets` CSPRNG generator & offline heuristic entropy auditor (inspired by PassG v2.0.0).")
    g_col, a_col = st.columns(2, gap="large")

    with g_col:
        with st.container(border=True):
            st.markdown("**Generate Credential (`secrets` CSPRNG)**")
            mode = st.segmented_control("Credential Type", options=["Password", "Passphrase", "Hex Token"], default="Password")
            if mode == "Password":
                length = st.slider("Length", min_value=10, max_value=32, value=16)
                use_sym = st.toggle("Include symbols", value=True)
                avoid_ambiguous = st.toggle("Exclude lookalikes (0/O, 1/l/I)", value=True)
                alphabet = string.ascii_letters + string.digits + ("!@#$%^&*-_=+" if use_sym else "")
                if avoid_ambiguous:
                    alphabet = "".join(ch for ch in alphabet if ch not in "0O1lI|")
                if st.button("Generate Password", icon=":material/key:", width="stretch", type="primary") or "gen_secret" not in st.session_state:
                    st.session_state.gen_secret = "".join(secrets.choice(alphabet) for _ in range(length))
            elif mode == "Passphrase":
                words = st.slider("Word count", min_value=4, max_value=8, value=5)
                if st.button("Generate Passphrase", icon=":material/key:", width="stretch", type="primary") or "gen_secret" not in st.session_state:
                    chosen = [secrets.choice(WORD_BANK).title() for _ in range(words)]
                    st.session_state.gen_secret = "-".join(chosen) + str(secrets.randbelow(90) + 10)
            else:
                nbytes = st.slider("Entropy bytes", min_value=16, max_value=64, value=32)
                if st.button("Generate Hex Token", icon=":material/key:", width="stretch", type="primary") or "gen_secret" not in st.session_state:
                    st.session_state.gen_secret = secrets.token_hex(nbytes)

            val = st.session_state.get("gen_secret", "")
            st.code(val, language="text")
            st.download_button(
                "Export Credential (.txt)",
                data=f"Generated via BasakPort CSPRNG:\n{val}\n",
                file_name="credential.txt",
                mime="text/plain",
                icon=":material/download:",
                width="stretch",
            )

    with a_col:
        with st.container(border=True):
            st.markdown("**Offline Password & Secret Auditor**")
            sample = st.text_input("Paste a sample password to evaluate", type="password", placeholder="Type or paste a test string...")
            if not sample:
                sample = st.session_state.get("gen_secret", "Tushar#Sec2026!")
                st.caption("Auditing generated preview above (type any sample to test).")
            bits, tier, notes = _audit_password(sample)
            c1, c2 = st.columns(2)
            with c1:
                st.metric("Estimated Entropy", f"{bits:.1f} bits", border=True)
            with c2:
                st.metric("Strength Rating", tier, border=True)
            for note in notes:
                st.markdown(f"- {note}")


@st.fragment
def render_header_grader_tab() -> None:
    st.caption("Evaluate HTTP security response headers against defensive OWASP baselines.")
    preset_name = st.selectbox("Load sample header profile", options=list(HEADER_PRESETS.keys()))
    raw_headers = st.text_area("Response headers (`Header-Name: value`)", value=HEADER_PRESETS[preset_name], height=160)

    checks = [
        ("content-security-policy", "Content-Security-Policy (CSP)", 25, "Restricts script/frame origins against XSS & clickjacking."),
        ("strict-transport-security", "Strict-Transport-Security (HSTS)", 20, "Enforces HTTPS upgrades and prevents SSL stripping."),
        ("x-frame-options", "X-Frame-Options", 15, "Prevents iframe embedding / clickjacking."),
        ("x-content-type-options", "X-Content-Type-Options: nosniff", 15, "Blocks MIME-type sniffing attacks."),
        ("referrer-policy", "Referrer-Policy", 15, "Prevents sensitive URL leakage on outbound requests."),
        ("permissions-policy", "Permissions-Policy", 10, "Locks down unused camera/mic/geolocation APIs."),
    ]

    parsed = {}
    for line in raw_headers.splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            parsed[k.strip().lower()] = v.strip()

    score = 0
    rows = []
    for key, label, weight, purpose in checks:
        present = key in parsed and bool(parsed[key])
        if key == "x-content-type-options" and present:
            present = "nosniff" in parsed[key].lower()
        if present:
            score += weight
        rows.append({
            "Header": label,
            "Status": "Present" if present else "Missing",
            "Weight": f"{weight} pts",
            "Security Role": purpose,
        })

    grade = "A+" if score >= 95 else "A" if score >= 85 else "B" if score >= 65 else "C" if score >= 45 else "F"
    g1, g2 = st.columns(2)
    with g1:
        st.metric("Header Hardening Score", f"{score} / 100", border=True)
    with g2:
        st.metric("Posture Grade", grade, border=True)

    st.dataframe(rows, width="stretch", hide_index=True)


def render() -> None:
    st.markdown('<div class="bp-section-kicker">Interactive Cybersecurity Workbench</div>', unsafe_allow_html=True)
    st.title("Security Lab & Live Utilities", anchor=False)
    st.caption("Hands-on terminal emulation, Python CSPRNG cryptographic auditing, and OWASP HTTP header grading.")

    t_term, t_crypto, t_headers = st.tabs([
        ":material/terminal: Interactive Terminal",
        ":material/password: Crypto & Entropy Studio",
        ":material/verified_user: Security Header Grader",
    ])
    with t_term:
        render_terminal_tab()
    with t_crypto:
        render_crypto_tab()
    with t_headers:
        render_header_grader_tab()

    render_footer()


render()
