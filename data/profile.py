"""Canonical portfolio data for BasakPort v1.68 — sourced from verified workspace facts."""

from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
RESUME_PATH = ASSETS_DIR / "resume.pdf"
STRIVE_PDF_PATH = ASSETS_DIR / "Strive.pdf"
HERO_IMG_PATH = ASSETS_DIR / "hero.webp"
LOGO_IMG_PATH = ASSETS_DIR / "logo.png"

APP_VERSION = "1.68"

PERSONAL = {
    "name": "Tushar Basak",
    "handle": "@tusharbasak97",
    "alias": "CyberBasak",
    "headline": "Cybersecurity Analyst · IT Support Engineer · Full-Stack Builder",
    "degree": "MCA [PG] · 8.92 CGPA",
    "location": "India",
    "birthday": "02 Oct 1997",
    "email": "tusharbasak97@gmail.com",
    "whatsapp": "https://wa.link/pwvy3u",
    "portfolio": "https://tusharbasak.vercel.app/",
    "portfolio_short": "https://bit.ly/tusharwebsite",
    "bio_hub": "https://tusharbasak97.github.io/link-in-bio-website-dark/",
    "resume_url": "https://tusharbasak.vercel.app/assets/resume.pdf",
    "strive_url": "https://tusharbasak.vercel.app/assets/Strive.pdf",
    "github": "https://github.com/tusharbasak97",
    "linkedin": "https://www.linkedin.com/in/tusharbasak97/",
    "tryhackme": "https://tryhackme.com/p/tusharbasak97",
    "medium": "https://medium.com/@tusharbasak97/",
    "leetcode": "https://www.leetcode.com/tusharbasak97",
    "summary": (
        "Technology professional bridging defensive infrastructure operations and full-stack "
        "web engineering. Combines 3+ years of IT consulting and endpoint support at Secure Life HR "
        "Service Private Ltd. with certified Tata Strive | SAP India cybersecurity training and "
        "22 open-source web, security, and Python builds."
    ),
}

SKILLS = [
    {"skill": "Python & Automation", "category": "Full-Stack Web", "level": 96, "focus": "Cybersecurity"},
    {"skill": "Bash & Linux CLI", "category": "IT Infrastructure", "level": 90, "focus": "Cybersecurity"},
    {"skill": "Network Troubleshooting (VLAN/VPN)", "category": "IT Infrastructure", "level": 88, "focus": "IT Infrastructure"},
    {"skill": "Web Crypto & AppSec Controls", "category": "Cybersecurity", "level": 90, "focus": "Cybersecurity"},
    {"skill": "Next.js / React / TypeScript", "category": "Full-Stack Web", "level": 90, "focus": "Full-Stack Web"},
    {"skill": "Wireshark / Nmap / Burp Suite", "category": "Cybersecurity", "level": 86, "focus": "Cybersecurity"},
    {"skill": "SQL / Prisma / PostgreSQL", "category": "Full-Stack Web", "level": 84, "focus": "Full-Stack Web"},
    {"skill": "Endpoint Hardening & SOPs", "category": "IT Infrastructure", "level": 89, "focus": "IT Infrastructure"},
]

RADAR_METRICS = {
    "Dimensions": [
        "Network & Endpoint Hardening",
        "AppSec & Sanitization",
        "Python & Automation",
        "Full-Stack (Next.js / React)",
        "Troubleshooting & Ops",
        "Linux & Shell Workflows",
    ],
    "Scores": [88, 90, 96, 90, 91, 90],
}

EXPERIENCE = [
    {
        "period": "Oct'24 – Aug'26",
        "role": "IT Support Engineer (Project-Based, Off-Role)",
        "org": "Secure Life HR Service Private Ltd.",
        "domain": "IT Infrastructure & Security",
        "highlights": [
            "Managed LAN/WAN troubleshooting, VLAN segmentation, VPN access, and firewall configuration.",
            "Hardened Windows 10/11 endpoints, enforced least-privilege access controls, and standardized security SOPs.",
            "Delivered Tier-1/Tier-2 desk support across client locations while maintaining IT asset inventory.",
        ],
    },
    {
        "period": "Sep 07, 2024",
        "role": "Cybersecurity Trainee (Certified)",
        "org": "Tata Strive | SAP India",
        "domain": "Defensive Security Training",
        "highlights": [
            "Completed structured hands-on labs in packet inspection (Wireshark), enumeration (Nmap), and OWASP testing.",
            "Practiced SOC triage concepts, log correlation, and Linux system hardening baselines.",
            "Issued verified completion certificate (Strive.pdf).",
        ],
    },
    {
        "period": "Jan'23 – May'24",
        "role": "Technical Consultant",
        "org": "Secure Life HR Service Private Ltd.",
        "domain": "Enterprise Operations",
        "highlights": [
            "Supported enterprise workflows with SAP tools, daily data management, and functional troubleshooting.",
            "Partnered with cross-functional teams to streamline desk operations, software rollouts, and onboarding.",
        ],
    },
]

EDUCATION = [
    {
        "period": "2021 – 2023",
        "degree": "Master of Computer Applications (MCA [PG])",
        "institution": "Manipal University Jaipur",
        "score": "8.92 CGPA (Zero Backlogs)",
        "details": "Specialized in Open Source DB Systems, Cloud DB Systems, and In-Memory Data Management.",
    },
    {
        "period": "2016 – 2019",
        "degree": "Bachelor of Science (B.Sc)",
        "institution": "Swami Vivekananda Subharti University, Meerut",
        "score": "68.5% Distinction",
        "details": "Physics, Chemistry, Mathematics, and Environmental Studies with zero backlogs.",
    },
]

CERTIFICATIONS = [
    {
        "name": "Cybersecurity Trainee",
        "issuer": "Tata Strive | SAP India",
        "status": "Active",
        "timeline": "Sep 07, 2024",
        "domain": "Defense & SOC Foundations",
        "verify_url": PERSONAL["strive_url"],
        "notes": "Hands-on cybersecurity defense program covering network reconnaissance, packet capture, and OWASP security.",
    },
    {
        "name": "CompTIA Security+",
        "issuer": "CompTIA",
        "status": "Planned (2027)",
        "timeline": "2027 Target",
        "domain": "Core Security Architecture",
        "verify_url": None,
        "notes": "Baseline threats, cryptography, identity management, and operational security.",
    },
    {
        "name": "eJPT",
        "issuer": "INE Security",
        "status": "Planned (2027)",
        "timeline": "2027 Target",
        "domain": "Offensive Assessment",
        "verify_url": None,
        "notes": "Practical host & network penetration testing and pivoting.",
    },
    {
        "name": "GIAC GSEC",
        "issuer": "SANS / GIAC",
        "status": "Planned (2027)",
        "timeline": "2027 Target",
        "domain": "Defensive Engineering",
        "verify_url": None,
        "notes": "Deep technical security operations across Linux, Windows, and packets.",
    },
    {
        "name": "CISSP",
        "issuer": "(ISC)²",
        "status": "Planned (2027)",
        "timeline": "2027 Target",
        "domain": "Security Governance",
        "verify_url": None,
        "notes": "Enterprise security architecture, risk governance, and IAM.",
    },
    {
        "name": "OSCP",
        "issuer": "OffSec",
        "status": "Planned (2027)",
        "timeline": "2027 Target",
        "domain": "Offensive Exploitation",
        "verify_url": None,
        "notes": "24-hour hands-on exploitation and privilege escalation exam.",
    },
]

CERT_COVERAGE = [
    {"Domain": "Defensive Ops & Hardening", "Current": 85, "Target_2027": 95},
    {"Domain": "Network Analysis", "Current": 82, "Target_2027": 92},
    {"Domain": "Offensive Pentesting", "Current": 68, "Target_2027": 90},
    {"Domain": "AppSec & Crypto", "Current": 88, "Target_2027": 94},
    {"Domain": "Governance & Risk", "Current": 72, "Target_2027": 88},
]

PROJECTS = [
    {
        "title": "Main Portfolio (website)",
        "category": "Portfolio & Hubs",
        "stack": ["Next.js 16", "React 19", "Tailwind v4", "GSAP", "Lenis", "Turnstile"],
        "summary": "Production personal website with self-hosted WOFF2 typography, cyber preloader, OKLCH accent switcher, and Resend contact API.",
        "security": "Strict CSP, HSTS preload, XFO SAMEORIGIN, Turnstile bot protection, RFC 9116 security.txt.",
        "live_url": "https://tusharbasak.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/website",
        "status": "Production",
    },
    {
        "title": "PassG v2.0.0",
        "category": "Security & Privacy",
        "stack": ["TypeScript", "Vite", "OKLCH CSS", "Web Crypto AES-GCM", "Vitest"],
        "summary": "Zero-knowledge credential suite with exact inclusion-exclusion entropy, EFF/BIP-39 passphrases, Developer Secrets, Username Studio, offline auditor + HIBP k-anonymity.",
        "security": "100% air-gapped CSPRNG, PBKDF2-SHA256 310k iterations vault, zero unsafe-inline CSP.",
        "live_url": "https://pass-g-kohl.vercel.app",
        "repo_url": "https://github.com/tusharbasak97/passG",
        "status": "Production",
    },
    {
        "title": "Link-in-Bio Dark Hub",
        "category": "Portfolio & Hubs",
        "stack": ["Next.js 16", "TypeScript", "Three.js", "GSAP", "QR SVG"],
        "summary": "Dark interactive identity hub featuring Three.js threat globe, QR sharing modal, and unified cross-repo backlinks.",
        "security": "Strict security headers, offline/self-contained QR generation, zero external tracker bloat.",
        "live_url": "https://tusharbasak97.github.io/link-in-bio-website-dark/",
        "repo_url": "https://github.com/tusharbasak97/link-in-bio-website-dark",
        "status": "Production",
    },
    {
        "title": "AuraStream",
        "category": "Creative & Tools",
        "stack": ["ES2020+", "AudioWorklet", "IndexedDB", "PWA Service Worker"],
        "summary": "Zero-server audiobook & focus audio challenge player with dual-deck Float64 DSP crossfading, Pomodoro cycles, and Inner Lock mode.",
        "security": "All user audio stays client-side inside persistent IndexedDB storage.",
        "live_url": "https://aurastream-cyan.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/AuraStream",
        "status": "Production",
    },
    {
        "title": "Elyvix // Genesis",
        "category": "Full-Stack & SaaS",
        "stack": ["Next.js 15", "React 19", "Three.js", "Tailwind v4"],
        "summary": "Cyberpunk hardware & engineering showcase powered by WebGL sphere telemetry and dynamic SEO manifests.",
        "security": "Strict TypeScript static typing, validated sitemap routes, security headers.",
        "live_url": "https://elyvix.in",
        "repo_url": "https://github.com/tusharbasak97/elyvix",
        "status": "Production",
    },
    {
        "title": "Aayu Sanjeevni Healthcare",
        "category": "Full-Stack & SaaS",
        "stack": ["Next.js 16", "Prisma", "PostgreSQL", "NextAuth", "Cloudinary", "Resend"],
        "summary": "Full-stack NGO medical portal with RBAC admin dashboard, blog/event workflows, and gallery management.",
        "security": "Server-side sanitizeHtml(), DRAFT blog auth gating, fail-closed prod uploads & mail API.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/aayu-sanjeevni",
        "status": "Ready to Deploy",
    },
    {
        "title": "Vayu / Sodhak Air Purifiers",
        "category": "E-Commerce",
        "stack": ["HTML5", "CSS3", "Vanilla JS", "Express.js", "JSON-LD"],
        "summary": "Multi-page D2C air purification storefront (14 products) with live cart drawer, room AQI sizing calculator, and B2B enterprise intake.",
        "security": "Clean URL routing, JSON-LD schema alignment, validated contact endpoints.",
        "live_url": "https://vayu-azure.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/vayu",
        "status": "Production",
    },
    {
        "title": "BVDB Spiritual Commerce",
        "category": "E-Commerce",
        "stack": ["HTML5", "OKLCH CSS", "Vanilla JS", "GSAP"],
        "summary": "Fast SPA commerce catalog dedicated to authentic Vedic beads with responsive drawer navigation and UPI QR checkout support.",
        "security": "CSP/HSTS/nosniff Vercel headers and immutable cache rules.",
        "live_url": "https://bvdb.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/bvdb",
        "status": "Production",
    },
    {
        "title": "Sapna Trading (st)",
        "category": "E-Commerce",
        "stack": ["HTML5", "OKLCH CSS", "Vanilla ES6", "Vercel cleanUrls"],
        "summary": "Industrial B2B trading platform with validated enquiry form handling and specialized machinery catalogs.",
        "security": "Client-side validation on enquiry submission, canonical SEO sitemap.",
        "live_url": "https://st-plum.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/st",
        "status": "Production",
    },
    {
        "title": "Glory Candles",
        "category": "E-Commerce",
        "stack": ["React", "TypeScript", "Vite", "Express", "Prisma"],
        "summary": "Handcrafted beeswax & soy candle storefront with 30 SKUs, wholesale flow, and 17-module Admin Studio.",
        "security": "Parameterized API URLs, strict CORS allowlists, isolated env configs.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/glory-candles",
        "status": "Ready to Deploy",
    },
    {
        "title": "ZORUNE Fragrances",
        "category": "E-Commerce",
        "stack": ["React", "TypeScript", "Vite", "Express", "Helmet"],
        "summary": "20-SKU Sovereign Terroir luxury perfumery monorepo featuring scent family explorer and GoKwik checkout integration.",
        "security": "Helmet security headers, CORS origin allowlisting, strict SKU price integrity.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/ZORUNE",
        "status": "Ready to Deploy",
    },
    {
        "title": "TodoPomo Focus PWA",
        "category": "Creative & Tools",
        "stack": ["JavaScript ES6", "Service Worker", "CSS3", "GSAP"],
        "summary": "Offline-first neumorphic Pomodoro timer + task manager with notification suppression and focus distraction locks.",
        "security": "Zero telemetry; persistent localStorage state without remote tracking.",
        "live_url": "https://tusharbasak97.github.io/todopomo/",
        "repo_url": "https://github.com/tusharbasak97/todopomo",
        "status": "Production",
    },
    {
        "title": "Tic-Tac-Toe Minimax AI",
        "category": "Creative & Tools",
        "stack": ["HTML5", "CSS3", "Vanilla JS"],
        "summary": "Glassmorphic browser game powered by a pure depth-weighted Minimax AI solver.",
        "security": "Pure static client execution.",
        "live_url": "https://tusharbasak97.github.io/tic-tac-toe/",
        "repo_url": "https://github.com/tusharbasak97/tic-tac-toe",
        "status": "Production",
    },
    {
        "title": "New Year Celebration",
        "category": "Creative & Tools",
        "stack": ["HTML5 Canvas", "Web Crypto", "Web Audio API", "OKLCH CSS"],
        "summary": "Dual-canvas interactive fireworks & evergreen countdown using CSPRNG randomness and procedural audio synthesis.",
        "security": "Zero inline scripts; prefers-reduced-motion compliant animation loop.",
        "live_url": "https://new-year-delta-eight.vercel.app/",
        "repo_url": "https://github.com/tusharbasak97/NewYear",
        "status": "Production",
    },
    {
        "title": "CyberSec Interactive Portfolio",
        "category": "Portfolio & Hubs",
        "stack": ["Next.js 16", "TypeScript", "Tailwind v4", "Turnstile"],
        "summary": "Dark terminal-first security showcase featuring interactive CLI, network visualizations, and verified Tata Strive credentials.",
        "security": "Strict CSP allowing challenges.cloudflare.com Turnstile frames and scripts.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/cybersec-portfolio",
        "status": "Active",
    },
    {
        "title": "BasakPort v1.68 (Streamlit)",
        "category": "Portfolio & Hubs",
        "stack": ["Python 3.13", "Streamlit >=1.68", "Plotly", "secrets CSPRNG"],
        "summary": "Multi-page interactive Python portfolio & AppSec workbench featuring live terminal, password entropy auditor, and header grader.",
        "security": "Local CSPRNG generation via Python secrets with zero network credential submission.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/basakport",
        "status": "Active (Current App)",
    },
    {
        "title": "Bento Dashboard Portfolio",
        "category": "Portfolio & Hubs",
        "stack": ["Next.js 13", "React 18", "Tailwind v3", "Framer Motion"],
        "summary": "Three-column developer Bento blog & profile prototype with dynamic article routing.",
        "security": "Clean single-root layout without nested document roots.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/portfolio",
        "status": "Archive",
    },
    {
        "title": "BloodConnect NGO (Website-1)",
        "category": "Full-Stack & SaaS",
        "stack": ["HTML5", "Bootstrap 4", "jQuery", "WordPress REST"],
        "summary": "Multi-page NGO web platform where Tushar Basak served as Manager Tech Department.",
        "security": "Cleaned broken form links, fixed radio rating handlers, repaired syntax bugs.",
        "live_url": "https://www.bloodconnect.org/",
        "repo_url": "https://github.com/tusharbasak97/Website-1",
        "status": "Contributor",
    },
    {
        "title": "Practice Projects & PyQt5 Todo",
        "category": "Creative & Tools",
        "stack": ["Python", "PyQt5", "SQLite3", "Jupyter"],
        "summary": "Desktop calendar task manager (PyQt5 + rowid-safe SQLite) paired with Python & SQL notebooks.",
        "security": "Parameterized SQLite queries and resolved relative database paths.",
        "live_url": None,
        "repo_url": "https://github.com/tusharbasak97/Projects",
        "status": "Archive",
    },
]

WRITING = [
    {
        "title": "Zero-Knowledge Entropy & HIBP k-Anonymity in PassG",
        "topic": "AppSec",
        "read_time": "6 min read",
        "summary": "Combining client-side CSPRNG sampling, inclusion-exclusion combinatorics, and 5-character SHA-1 prefix queries so plaintexts never leave the browser.",
        "takeaways": [
            "Avoid Math.random() completely; reject modulo bias via 32-bit rejection sampling.",
            "Encode client vaults using PBKDF2-SHA256 (310,000 iterations) + AES-256-GCM.",
            "Submit only the first 5 SHA-1 hex characters to HaveIBeenPwned Range API.",
        ],
        "snippet": "const prefix = sha1Hex.slice(0, 5);\nconst suffix = sha1Hex.slice(5);",
        "url": "https://medium.com/@tusharbasak97/",
    },
    {
        "title": "Hardening Next.js Forms with CSP, Rate Limiting & Fail-Closed Mail",
        "topic": "Web Security",
        "read_time": "8 min read",
        "summary": "Practical production patterns for keeping Cloudflare Turnstile frames operational under strict Content-Security-Policy while failing closed when mail secrets are unset.",
        "takeaways": [
            "Explicitly allow challenges.cloudflare.com in both script-src and frame-src.",
            "Validate request payloads and return HTTP 503 instead of spoofing 200 when keys are missing.",
            "Remove stale external form action attributes when using same-origin API routes.",
        ],
        "snippet": "script-src 'self' https://challenges.cloudflare.com;\nframe-src https://challenges.cloudflare.com;",
        "url": "https://medium.com/@tusharbasak97/",
    },
    {
        "title": "Server-Side Sanitization & Draft Gating in Healthcare CMS",
        "topic": "AppSec",
        "read_time": "7 min read",
        "summary": "Closing IDOR draft leaks on public GET routes and stopping stored XSS via server-side DOMPurify sanitization before Prisma persistence.",
        "takeaways": [
            "Always check admin session before returning non-PUBLISHED rows on [id] endpoints.",
            "Sanitize rich HTML payloads on both POST and PATCH handlers, never trust client-only filters.",
            "Block local filesystem upload fallbacks on ephemeral serverless hosts.",
        ],
        "snippet": "if (post.status !== 'PUBLISHED' && !session?.user) {\n  return NextResponse.json({ error: 'Not found' }, { status: 404 });\n}",
        "url": "https://medium.com/@tusharbasak97/",
    },
    {
        "title": "Linux & Endpoint Troubleshooting Field Notes for Support Teams",
        "topic": "IT Operations",
        "read_time": "5 min read",
        "summary": "Systematic diagnostic sequences for resolving VLAN/VPN dropouts, permission drift, bound ports, and workstation baseline compliance.",
        "takeaways": [
            "Verify Layer 2/3 link state, DNS resolution, and gateway routes before restarting daemons.",
            "Standardize workstation hardening checklists and asset serial tracking.",
        ],
        "snippet": "ss -tulpn | grep LISTEN\nip route get 1.1.1.1",
        "url": "https://medium.com/@tusharbasak97/",
    },
]

HEADER_PRESETS = {
    "tusharbasak.vercel.app (Hardened)": "\n".join([
        "Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'self';",
        "Strict-Transport-Security: max-age=63072000; includeSubDomains; preload",
        "X-Frame-Options: SAMEORIGIN",
        "X-Content-Type-Options: nosniff",
        "Referrer-Policy: origin-when-cross-origin",
        "Permissions-Policy: camera=(), microphone=(), geolocation=()",
    ]),
    "PassG (Strict Air-Gapped CSP)": "\n".join([
        "Content-Security-Policy: default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data: blob:; font-src 'self'; connect-src 'self' https://api.pwnedpasswords.com; object-src 'none'; base-uri 'self'; form-action 'self';",
        "Strict-Transport-Security: max-age=31536000; includeSubDomains; preload",
        "X-Frame-Options: DENY",
        "X-Content-Type-Options: nosniff",
        "Referrer-Policy: strict-origin-when-cross-origin",
        "Permissions-Policy: camera=(), microphone=(), geolocation=()",
    ]),
    "Minimal Legacy Server (Weak Baseline)": "\n".join([
        "Content-Type: text/html; charset=utf-8",
        "Server: Apache/2.4",
    ]),
}
