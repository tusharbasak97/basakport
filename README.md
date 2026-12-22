<!-- Epic Header -->
<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&height=180&color=gradient&customColorList=12&text=BasakPort%20v1.68&fontColor=fff&fontSize=35&animation=fadeIn&fontAlignY=35&desc=Streamlit%20Interactive%20Portfolio%20%26%20Security%20Workbench%20%7C%20Tushar%20Basak&descAlignY=55&descSize=15" alt="Header"/>
</div>

# BasakPort v1.68 — Interactive Python Portfolio & Security Workbench

Upgraded multi-page **Streamlit >= 1.68** portfolio built for **Tushar Basak (`@tusharbasak97`)** featuring unified `st.navigation`, Plotly analytics, interactive AppSec utilities, verified credentials, and canonical cross-repo linkage.

## What's New in v1.68

- **Unified `st.navigation` Architecture (`views/`):** Clean multi-page routing (`Command Center`, `Projects Matrix`, `Certificates & Degrees`, `Security Workbench`, `Engineering Notes`, `Contact & Exports`) with native Material icons and persistent sidebar dock.
- **Native Streamlit 1.68+ Components:** Sparkline `st.metric(..., chart_data=...)` KPIs, `st.segmented_control`, `st.pills`, `st.badge`, `@st.dialog` architecture/recruiter modals, `@st.fragment` non-blocking interactive tabs, `st.dataframe` (`LinkColumn` + `ListColumn`), `st.feedback`, and `st.logo`.
- **Interactive Security Workbench (`views/security_lab.py`):**
  - Stateful **Portfolio Terminal** (`help`, `whoami`, `neofetch`, `skills`, `experience`, `projects`, `certs`, `contact`, `clear`)
  - Python `secrets` **CSPRNG Generator & Entropy Auditor** (Password, Passphrase, Hex Token + weakness heuristics & `.txt` export)
  - **HTTP Security Header Grader** evaluating CSP, HSTS, X-Frame-Options, `nosniff`, Referrer-Policy, and Permissions-Policy
- **Canonical Data & Exports:** Synchronized strictly with `tusharbasak.vercel.app` (`Strive.pdf`, `resume.pdf`, 19 repositories, `.vcf` vCard export, JSON export).

## Setup & Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run 1_🏠_Home.py
```

## Links

- 🌐 **Production Portfolio:** [tusharbasak.vercel.app](https://tusharbasak.vercel.app/) ([bit.ly/tusharwebsite](https://bit.ly/tusharwebsite))
- 🔗 **Link in Bio:** [tusharbasak97.github.io/link-in-bio-website-dark](https://tusharbasak97.github.io/link-in-bio-website-dark/)
- 💼 **LinkedIn:** [linkedin.com/in/tusharbasak97](https://www.linkedin.com/in/tusharbasak97/)
- 🐙 **GitHub:** [github.com/tusharbasak97/basakport](https://github.com/tusharbasak97/basakport)

<!-- Epic Footer -->
<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12&height=100&section=footer&animation=twinkling" alt="Footer"/>
</div>
