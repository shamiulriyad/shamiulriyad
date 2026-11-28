"""Generate the profile's visual assets (assets/*.svg).

    pip install fonttools
    python scripts/brand.py                                # hero without a photo
    python scripts/brand.py --photo assets/hero-photo.jpg  # hero with the photo embedded

The hero photo is embedded as a data URI because GitHub blocks external
images inside SVGs. The brand workflow does this whenever
assets/hero-photo.jpg (or .png) is added or changed.
"""

import argparse
import base64
import hashlib
import os
import re

from typeset import Doc, Font

ROOT = os.path.join(os.path.dirname(__file__), "..")

BG = "#0a0a0b"
LINE = "#232327"
OFF = "#f2efe8"
MUTED = "#a1a1a6"
DIM = "#6b6b70"
EMERALD = "#10b981"
EMERALD_SOFT = "#34d399"
GOLD = "#c8a96a"

DISPLAY = Font("InterDisplay-Light.otf", "dl")
DISPLAY_MED = Font("InterDisplay-Medium.otf", "dm")
SANS = Font("Inter-Regular.otf", "ir")
MONO = Font("IBMPlexMono-Regular.ttf", "pm")
SERIF = Font("InstrumentSerif-Regular.ttf", "sr")
SERIF_IT = Font("InstrumentSerif-Italic.ttf", "si")

W = 1200
PAD = 80


def panel(doc, h, rx=18):
    doc.add(f'<rect width="{doc.w}" height="{h}" rx="{rx}" fill="{BG}"/>')
    doc.add(f'<rect x="0.5" y="0.5" width="{doc.w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{LINE}"/>')


def hairline(doc, x1, y, x2, color=LINE, width=1):
    doc.add(f'<rect x="{x1}" y="{y}" width="{x2 - x1}" height="{width}" fill="{color}"/>')


def fit(font, s, size, max_width, tracking=0):
    while font.width(s, size, tracking) > max_width:
        size -= 0.5
    return size


def save(doc, name, out):
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(doc.render())


# ─────────────────────────────── hero ───────────────────────────────

# Framing for the current hero photo (a square shot with a quote on its left):
# scale the photo up, anchor it top-right and fade further so the quote sinks
# into the black and the player fills the column.
PHOTO_ZOOM = 1.75
PHOTO_FADE = 0.5


def hero(out, photo):
    H = 660
    doc = Doc(W, H, "Md Shamiul Islam Riyad — AI/ML Engineer · Software Engineer · CSE Student. "
                    "Building intelligent systems. Solving real-world problems.")

    px = 620  # photo column starts here
    doc.define(f'<clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath>')
    doc.define(f'<linearGradient id="fadeX" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
               f'<stop offset="{PHOTO_FADE if photo else 0.38}" stop-color="#fff" stop-opacity="1"/></linearGradient>')
    doc.define('<linearGradient id="fadeY" x1="0" y1="0" x2="0" y2="1"><stop offset="0.62" stop-color="#fff" stop-opacity="1"/>'
               '<stop offset="1" stop-color="#fff" stop-opacity="0.05"/></linearGradient>')
    doc.define(f'<mask id="mX"><rect x="{px}" width="{W - px}" height="{H}" fill="url(#fadeX)"/></mask>')
    doc.define(f'<mask id="mY"><rect x="{px}" width="{W - px}" height="{H}" fill="url(#fadeY)"/></mask>')
    doc.define(f'<radialGradient id="glow" cx="0.08" cy="1" r="0.75"><stop offset="0" stop-color="{EMERALD}" stop-opacity="0.13"/>'
               f'<stop offset="1" stop-color="{EMERALD}" stop-opacity="0"/></radialGradient>')
    doc.define('<linearGradient id="topshade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.55"/>'
               '<stop offset="0.22" stop-color="#000" stop-opacity="0"/></linearGradient>')
    doc.define(f'<linearGradient id="grade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{EMERALD}" stop-opacity="0.16"/>'
               f'<stop offset="1" stop-color="#000" stop-opacity="0.35"/></linearGradient>')

    doc.add('<g clip-path="url(#card)">')
    doc.add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    if photo:
        with open(photo, "rb") as f:
            data = base64.b64encode(f.read()).decode()
        mime = "image/png" if photo.lower().endswith(".png") else "image/jpeg"
        doc.add(f'<g mask="url(#mY)"><g mask="url(#mX)">'
                f'<image x="{W - (W - px) * PHOTO_ZOOM:.0f}" y="0" width="{(W - px) * PHOTO_ZOOM:.0f}" '
                f'height="{H * PHOTO_ZOOM:.0f}" preserveAspectRatio="xMaxYMin slice" '
                f'xlink:href="data:{mime};base64,{data}"/>'
                f'<rect x="{px}" width="{W - px}" height="{H}" fill="url(#grade)"/></g></g>')
        # The photo has a quote printed on it; one closing mark survives the fade.
        doc.define(f'<radialGradient id="hush"><stop offset="0.35" stop-color="{BG}" stop-opacity="0.95"/>'
                   f'<stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>')
        doc.add('<ellipse cx="655" cy="548" rx="70" ry="55" fill="url(#hush)"/>')
    else:
        # No photo yet: an outlined numeral holds the right side of the frame.
        doc.add(f'<g mask="url(#mY)"><g mask="url(#mX)"><rect x="{px}" width="{W - px}" height="{H}" fill="url(#grade)"/></g></g>')
        doc.text(SERIF, "10", W - 40, H - 70, 560, "none", anchor="end", stroke=EMERALD, stroke_width=1.2, opacity=0.55)
    doc.add(f'<rect width="{W}" height="{H}" fill="url(#topshade)"/>')
    doc.add(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')
    doc.add("</g>")
    doc.add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="none" stroke="{LINE}"/>')

    # top bar
    doc.text(SERIF, "MSIR", PAD, 64, 22, OFF, tracking=2)
    doc.text(MONO, "GITHUB.COM/SHAMIULRIYAD", W - PAD + 20, 62, 11, OFF, anchor="end", tracking=2.4, opacity=0.75)

    # eyebrow
    doc.add(f'<circle cx="{PAD + 4}" cy="146" r="3.5" fill="{EMERALD}"/>')
    doc.text(MONO, "PROFILE  ·  Nº 10  ·  2026", PAD + 18, 150, 12, MUTED, tracking=3)

    # name
    max_w = px - PAD - 40
    size = fit(DISPLAY, "MD SHAMIUL", 80, max_w, 1)
    line2_islam = DISPLAY.width("ISLAM ", size, 1)
    while line2_islam + DISPLAY_MED.width("RIYAD", size, 1) > max_w:
        size -= 0.5
        line2_islam = DISPLAY.width("ISLAM ", size, 1)
    doc.text(DISPLAY, "MD SHAMIUL", PAD - 4, 246, size, OFF, tracking=1)
    doc.text(DISPLAY, "ISLAM", PAD - 4, 246 + size * 1.04, size, OFF, tracking=1)
    doc.text(DISPLAY_MED, "RIYAD", PAD - 4 + line2_islam, 246 + size * 1.04, size, EMERALD_SOFT, tracking=1)

    y = 246 + size * 1.04 + 48
    hairline(doc, PAD, y, PAD + 56, EMERALD, 1.5)
    doc.add(f'<circle cx="{PAD + 66}" cy="{y + 0.75}" r="2" fill="{GOLD}"/>')

    roles = "AI/ML ENGINEER  ·  SOFTWARE ENGINEER  ·  CSE STUDENT"
    doc.text(MONO, roles, PAD, y + 40, fit(MONO, roles, 13.5, max_w, 2.2), MUTED, tracking=2.2)

    doc.text(SERIF, "Building intelligent systems.", PAD, y + 104, 34, OFF)
    doc.text(SERIF_IT, "Solving real-world problems.", PAD, y + 144, 34, MUTED)

    # spec strip
    sy = H - 112
    hairline(doc, PAD, sy, px - 20)
    specs = [("POSITION", "AI/ML Engineer"), ("CLUB", "UIU · CSE"), ("BASE", "Bangladesh"), ("FOCUS", "NLP · RAG")]
    colw = (px - 20 - PAD) / len(specs)
    for i, (k, v) in enumerate(specs):
        x = PAD + i * colw
        doc.text(MONO, k, x, sy + 34, 10, DIM, tracking=2.4)
        doc.text(SANS, v, x, sy + 62, 15.5, OFF)

    # photo caption
    if photo:
        doc.text(SERIF_IT, "“1% chance, 99% faith.”", W - PAD + 20, H - 74, 26, GOLD, anchor="end")
        doc.text(MONO, "—  NEYMAR JR", W - PAD + 20, H - 48, 9.5, OFF, anchor="end", tracking=2.4, opacity=0.7)
    else:
        doc.text(MONO, "FLAIR IN THE IDEA · DISCIPLINE IN THE BUILD", W - PAD + 20, H - 48, 9.5, OFF,
                 anchor="end", tracking=2, opacity=0.7)
    save(doc, "hero.svg", out)


# ─────────────────────────────── section band ───────────────────────────────

def band(out, slug, num, title, note):
    H = 108
    doc = Doc(W, H, f"{num} — {title}")
    panel(doc, H, 16)
    doc.text(SERIF, num, PAD - 6, 72, 52, EMERALD_SOFT)
    nx = PAD - 6 + SERIF.width(num, 52) + 22
    hairline(doc, nx, 55, nx + 28, DIM)
    doc.text(DISPLAY, title, nx + 50, 66, 25, OFF, tracking=8)
    doc.text(MONO, note, W - PAD, 64, 11, DIM, anchor="end", tracking=2.4)
    save(doc, f"s-{slug}.svg", out)


def subband(out, slug, label, note):
    H = 76
    doc = Doc(W, H, f"{label.title()} — {note.lower()}")
    panel(doc, H, 14)
    doc.add(f'<circle cx="{PAD + 4}" cy="38" r="3.5" fill="{GOLD}"/>')
    doc.text(MONO, label, PAD + 20, 43, 13, OFF, tracking=4)
    doc.text(MONO, note, W - PAD, 43, 10.5, DIM, anchor="end", tracking=2.4)
    save(doc, f"sub-{slug}.svg", out)


# ─────────────────────────────── 01 identity ───────────────────────────────

def identity(out):
    H = 420
    doc = Doc(W, H, "Identity: AI/ML and software engineer building AI systems end to end.")
    panel(doc, H)
    doc.text(MONO, "STATEMENT", PAD, 92, 10.5, DIM, tracking=2.4)
    statement = ("I build AI systems end to end — retrieval pipelines, agents and vision models, "
                 "shipped as products people actually use.")
    last = doc.paragraph(SERIF, statement, PAD, 148, 36, OFF, 560, leading=1.22)
    doc.text(SANS, "Python handles the intelligence; ASP.NET Core and React carry it to users.",
             PAD, last + 62, 15, MUTED)

    fx, fw = 720, W - PAD
    facts = [
        ("DISCIPLINE", "AI/ML · Software Engineering"),
        ("STUDY", "BSc CSE · United International University"),
        ("BASE", "Bangladesh"),
        ("NOW", "Multi-tenant RAG and LLM agents"),
        ("TRAINING", "575+ problems solved · 55+ contests"),
    ]
    for i, (k, v) in enumerate(facts):
        y = 92 + i * 58
        doc.text(MONO, k, fx, y, 10.5, DIM, tracking=2.4)
        doc.text(SANS, v, fx, y + 26, 16, OFF)
        hairline(doc, fx, y + 42, fw)
    save(doc, "identity.svg", out)


# ─────────────────────────────── 02 current form ───────────────────────────────

FORM = [
    ("AI/ML", "Models that see, classify and decide under real constraints.", "Mango Fraud · Smart Shelf"),
    ("NLP", "Bangla-first generation with voice in and voice out.", "Chokh · Study Assistant"),
    ("RAG", "Chunking, embeddings, vector search and cited answers.", "rag-kit · rag-learning"),
    ("Full-Stack", "React and Next.js over ASP.NET Core or Node, Python for the ML.", "TakaRunway · ShilpoHubBD"),
    ("Research", "Agents that reason over conflicting real-world signals.", "NogorSathi AI"),
]


def form(out):
    H = 330
    doc = Doc(W, H, "Current form: " + ", ".join(f[0] for f in FORM))
    panel(doc, H)
    gap = 28
    colw = (W - 2 * PAD - gap * (len(FORM) - 1)) / len(FORM)
    for i, (title, desc, proof) in enumerate(FORM):
        x = PAD + i * (colw + gap)
        hairline(doc, x, 72, x + colw, EMERALD if i == 0 else LINE, 1.5 if i == 0 else 1)
        doc.text(MONO, f"0{i + 1}", x, 106, 11, EMERALD_SOFT, tracking=2)
        doc.text(DISPLAY, title, x, 146, fit(DISPLAY, title, 27, colw), OFF)
        doc.paragraph(SANS, desc, x, 184, 14, MUTED, colw, leading=1.55)
        doc.text(MONO, "IN PLAY", x, 268, 9.5, DIM, tracking=2.4)
        doc.text(SANS, proof, x, 290, fit(SANS, proof, 13, colw), EMERALD_SOFT)
    save(doc, "form.svg", out)


# ─────────────────────────────── 03 selected work ───────────────────────────────
#
# Ranked by strength, not by date: a flagship, eight featured cards, a build log
# that puts every project on a 2026 calendar, then compact tiles (newest first).
# Dates come from each repository's first and last push.

SKY = "#60a5fa"
VIOLET = "#a78bfa"
CORAL = "#f0876a"
TEAL = "#2dd4bf"
ROSE = "#f472b6"
AMBER = "#f5b942"
SOFT = "#d6d3cc"
CARD = "#111114"

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]


def span(start, end=None):
    """'2026-07-26', '2026-10-29' -> 'JUL → OCT 2026'."""
    (y1, m1), (y2, m2) = (int(start[:4]), int(start[5:7])), (int((end or start)[:4]), int((end or start)[5:7]))
    if (y1, m1) == (y2, m2):
        return f"{MONTHS[m1 - 1]} {y1}"
    if y1 == y2:
        return f"{MONTHS[m1 - 1]} → {MONTHS[m2 - 1]} {y2}"
    return f"{MONTHS[m1 - 1]} {y1} → {MONTHS[m2 - 1]} {y2}"


FLAGSHIP = dict(
    slug="factorybrain", name="FactoryBrain", start="2026-10-23", end="2026-11-20",
    kind="AI OPERATIONS PLATFORM  ·  GARMENT MANUFACTURING",
    tagline="The whole factory floor, live, in one place.",
    desc=("Operations platform for Bangladeshi garment (RMG) factories: live line throughput, "
          "machine health and energy, QC defects and floor alerts, with AI agents working over "
          "a factory knowledge graph."),
    stats=[("20+", "MODULES"), ("8", "ACCESS ROLES"), ("38", "DOCUMENT TYPES")],
    modules=[
        ("Line board", "Throughput, bottlenecks, WIP"),
        ("QC vision", "Defect boxes, DHU from reviews"),
        ("Ask BunonBrain", "Hybrid RAG that cites sources"),
        ("Agents", "Risk tiers and an approval queue"),
        ("Machines & IoT", "Telemetry, uptime, downtime"),
        ("Floor alerts", "Broadcast live over SignalR"),
    ],
    stack=["Next.js 15", "ASP.NET Core 9", "PostgreSQL · pgvector", "SignalR", "FastAPI", "YOLO · ByteTrack", "Gemini"],
)

FEATURED = [
    dict(slug="rag-kit", name="rag-kit", start="2026-09-07", end="2026-10-05", accent=SKY,
         kind="RAG PLATFORM  ·  SAAS", tagline="Clone, configure, ingest, ask.",
         desc="Multi-tenant RAG SaaS: knowledge bases, PDF ingestion, cited chat, teams, usage limits and an operator admin panel.",
         points=["One Qdrant collection per knowledge base", "API keys, billing plans and usage analytics",
                 "React talks only to .NET; Python runs the RAG"],
         stack=["React", "TypeScript", "ASP.NET Core", "FastAPI", "Qdrant", "Gemini", "PostgreSQL"],
         live=False, context="PERSONAL BUILD"),
    dict(slug="nogorsathi", name="NogorSathi AI", start="2026-07-26", end="2026-07-26", accent=EMERALD_SOFT,
         kind="AUTONOMOUS AGENT", tagline="The right route in Dhaka, not just the fastest.",
         desc="A Gemma 4 function-calling agent that weighs traffic, waterlogging, night safety and fare to choose a commute.",
         points=["Gemma 4 MoE with native tool calling", "Puts safety and reliability ahead of raw ETA",
                 "Bangla in and out, no translation step"],
         stack=["Gemma 4", "Gemini API", "Python", "Function calling", "JavaScript"],
         live=False, context="BUILD WITH GEMMA  ·  GDE FEATURED", award=True),
    dict(slug="supplier-quote", name="Supplier Quote Checker", start="2026-11-03", end="2026-11-05", accent=AMBER,
         kind="AGENTIC DOCUMENT AI", tagline="AI reads. Code decides. A person settles doubt.",
         desc="Checks supplier quotations against the purchase request and company rules, then approves, rejects or asks a person.",
         points=["Pulls 24 fields out of every supplier PDF", "Re-checks quantity, price, VAT and totals",
                 "Quotes the exact PDF text behind each reason"],
         stack=["Python", "LangGraph", "OpenAI", "Streamlit"],
         live=True, context="PERSONAL BUILD"),
    dict(slug="chokh", name="Chokh", start="2026-08-17", end="2026-08-20", accent=ROSE,
         kind="VISION  ·  ACCESSIBILITY", tagline="AI eyes for people who cannot see.",
         desc="Narrates the surroundings and reads printed text aloud in Bengali, hazards first, with no button to press.",
         points=["Continuous narration from the live camera", "Hazards are always spoken first",
                 "Mobile-first, a single large on/off toggle"],
         stack=["React", "Vite", "ASP.NET Core", "Gemini Vision", "Web Speech API"],
         live=True, context="ML BANGLADESH HACKATHON", award=True),
    dict(slug="shilpohub", name="ShilpoHubBD", start="2026-07-27", end="2026-10-29", accent=GOLD,
         kind="HERITAGE MARKETPLACE", tagline="Crafts sold by the people who make them.",
         desc="Connects Bangladeshi artisans with buyers through direct commerce, live auctions, realtime chat and traceability.",
         points=["Live auctions and chat over SignalR", "Clean Architecture backend, feature-based UI",
                 "Culture, tourism and education in one place"],
         stack=["React 19", "ASP.NET Core 8", "SignalR", "PostgreSQL", "Supabase"],
         live=False, context="PERSONAL BUILD"),
    dict(slug="bruhcode", name="BruhCode", start="2026-10-14", end="2026-10-14", accent=VIOLET,
         kind="COMPETITIVE PROGRAMMING HUB", tagline="Every coding contest in one calendar.",
         desc="Pulls contests from Codeforces, LeetCode, AtCoder, CodeChef and GeeksforGeeks into one calendar, with live rooms.",
         points=["Practice rooms with a live leaderboard", "Discussions stay locked until you solve it",
                 "Brain Gym: complexity and debugging games"],
         stack=["React 19", "ASP.NET Core 10", "SignalR", "PostgreSQL", "Tailwind CSS"],
         live=False, context="PERSONAL BUILD"),
    dict(slug="mango", name="Mango Fraud Detection", start="2026-07-30", end="2026-09-17", accent=CORAL,
         kind="COMPUTER VISION", tagline="Know the mango before you pay for it.",
         desc="Identifies a mango's real variety from a photo and scores fraud against the seller's claimed variety and price.",
         points=["Variety classification from a single photo", "Fraud score with an instant verdict",
                 "Swappable AI backend, optional persistence"],
         stack=["PyTorch", "FastAPI", "ASP.NET Core 8", "React", "PostgreSQL"],
         live=False, context="PERSONAL BUILD"),
    dict(slug="takarunway", name="TakaRunway", start="2026-08-30", end="2026-08-30", accent=TEAL,
         kind="FINTECH  ·  FULL-STACK", tagline="How long will this month's money last?",
         desc="Personal ledger and cashflow-runway manager for salaried professionals in Dhaka.",
         points=["Live burn rate, surplus and runway", "What-if: what a spending cut would recover",
                 "Every figure recomputed as the ledger changes"],
         stack=["Next.js 15", "React 19", "TypeScript", "Supabase", "Tailwind CSS"],
         live=True, context="LOFISTACK HACKATHON", award=True),
]

MORE = [
    dict(slug="rag-universe", name="RAG Universe", start="2026-11-12", end="2026-11-12", kind="LEARNING RESOURCE",
         desc="An open course on RAG: maths, algorithms, evaluation and production systems.",
         stack="Python · Jupyter"),
    dict(slug="avenzaq", name="Avenzaq", start="2026-10-11", end="2026-10-11", kind="E-COMMERCE",
         desc="Multi-vendor marketplace with seller shops, product variants and live notifications.",
         stack="ASP.NET Core 10 · React 19 · SignalR · PostgreSQL"),
    dict(slug="shikho-english", name="Shikho English", start="2026-10-14", end="2026-10-15", kind="AI TUTOR",
         desc="English tutor for SSC students: grammar checks, explanations, quizzes and progress.",
         stack="ASP.NET Core 10 · React 19 · Gemini · PostgreSQL"),
    dict(slug="synapsegrid", name="SynapseGrid.ai", start="2026-09-18", end="2026-09-18", kind="ENERGY OPTIMISATION",
         desc="An LLM reads operator notes; a linear program schedules solar, battery and grid.",
         stack="Python · FastAPI · LLM · Linear programming", live=True, event="BUP CSE FEST"),
    dict(slug="study-assistant", name="AI Study Assistant", start="2026-09-12", end="2026-09-12", kind="VOICE · BANGLA",
         desc="Ask by text or voice and get a simple Bangla answer, read aloud.",
         stack="React · .NET 8 · Gemini"),
    dict(slug="smart-shelf", name="Smart Shelf Robot", start="2026-09-20", end="2026-09-20", kind="ROBOTICS · VISION",
         desc="Vision-guided pick-and-place with ArUco markers and A* path planning.",
         stack="Python · OpenCV"),
    dict(slug="english-rag", name="English Learning RAG", start="2026-08-31", end="2026-11-27", kind="RAG · NLP",
         desc="Ask your own PDFs and see the page behind every claim in the answer.",
         stack="Python · Qdrant · bge-m3 · Gemini"),
    dict(slug="smart-office", name="Smart Office Monitor", start="2026-07-04", end="2026-07-04", kind="IOT",
         desc="Simulated IoT office with a live 3D dashboard and a Discord bot.",
         stack="Node.js · Socket.IO · React · SQLite", event="IUT TECHATHON"),
    dict(slug="cowork", name="CoWork Booking API", start="2026-07-09", end="2026-07-09", kind="BACKEND",
         desc="Multi-tenant coworking booking API, bugs fixed to a strict contract.",
         stack="FastAPI · SQLAlchemy · JWT", event="IUT ICT FEST"),
    dict(slug="queuestorm", name="QueueStorm Investigator", start="2026-06-26", end="2026-06-26", kind="AI SUPPORT COPILOT",
         desc="Checks each complaint against the customer's transactions and drafts a safe reply.",
         stack="ASP.NET Core 8 · Claude API · Docker", event="BKASH SUST"),
    dict(slug="doctor-mcp", name="Doctor MCP Server", start="2026-06-11", end="2026-06-11", kind="MCP",
         desc="MCP server for doctor scheduling over an existing MySQL database.",
         stack="Node.js · Express · MySQL"),
    dict(slug="ai-algorithms", name="AI Algorithms", start="2026-04-25", end="2026-10-22", kind="FROM SCRATCH",
         desc="Constraint satisfaction and A* search, implemented from first principles.",
         stack="Python · Jupyter"),
    dict(slug="portfolio", name="Portfolio", start="2026-03-08", end="2026-10-15", kind="PERSONAL SITE",
         desc="Personal portfolio site, live on Vercel.",
         stack="React · .NET · Supabase", live=True),
    dict(slug="web-builds", name="learnEnglish & web builds", start="2026-02-21", end="2026-05-03", kind="FULL-STACK",
         desc="AI grammar platform plus FreshBox, Startup and coding-platform builds.",
         stack="React · ASP.NET Core · OpenAI"),
    dict(slug="elearning-api", name="E-Learning API", start="2026-01-07", end="2026-09-16", kind="BACKEND",
         desc="Courses, assessments, payments and gamification behind a REST API.",
         stack="ASP.NET Core · PostgreSQL"),
    dict(slug="flappy", name="Flappy Bird", start="2025-05-13", end="2025-05-13", kind="GAME",
         desc="A Java Swing take on the flappy-bird arcade game.",
         stack="Java · Swing"),
]

MORE.sort(key=lambda p: p["start"], reverse=True)  # newest first

_GRAD = [0]


def glow(doc, cx, cy, r, color, opacity):
    _GRAD[0] += 1
    gid = f"g{_GRAD[0]}"
    doc.define(f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="{r}" gradientUnits="userSpaceOnUse">'
               f'<stop offset="0" stop-color="{color}" stop-opacity="{opacity}"/>'
               f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
    doc.add(f'<rect width="{doc.w}" height="{doc.h}" rx="16" fill="url(#{gid})"/>')


def pill(doc, x, y, label, color, fill=CARD, dot=False, text=None, anchor="start", size=10, h=26):
    """A rounded label; y is the top. Returns its width."""
    tw = MONO.width(label, size, 1.8)
    w = tw + 28 + (14 if dot else 0)
    if anchor == "end":
        x -= w
    doc.add(f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{fill}" '
            f'stroke="{color}" stroke-opacity="0.55"/>')
    tx = x + 14
    if dot:
        doc.add(f'<circle cx="{tx + 3:.1f}" cy="{y + h / 2}" r="3" fill="{color}"/>')
        tx += 14
    doc.text(MONO, label, tx, y + h / 2 + size * 0.36, size, text or OFF, tracking=1.8)
    return w


def chips(doc, items, x, y, max_w, size=11.5, h=28, gap=8):
    """Wrapped row of stack chips; y is the top of the first row. Returns the bottom."""
    cx, cy = x, y
    for item in items:
        w = SANS.width(item, size) + 26
        if cx > x and cx + w > x + max_w:
            cx, cy = x, cy + h + gap
        doc.add(f'<rect x="{cx:.1f}" y="{cy}" width="{w:.1f}" height="{h}" rx="7" fill="#16161a" stroke="{LINE}"/>')
        doc.text(SANS, item, cx + 13, cy + h / 2 + size * 0.36, size, SOFT)
        cx += w + gap
    return cy + h


def one_line(font, s, size, max_w):
    assert font.width(s, size) <= max_w, f"does not fit on one line: {s!r}"


def flagship(out):
    p = FLAGSHIP
    CW, CH = W, 640
    doc = Doc(CW, CH, f"Flagship project: {p['name']} — {p['kind'].title()}. {p['desc']}")
    panel(doc, CH, 18)
    glow(doc, 140, 60, 620, EMERALD, 0.16)
    glow(doc, 1080, 600, 520, GOLD, 0.07)
    x, colw = PAD, 560

    doc.add(f'<rect x="{x}" y="64" width="9" height="9" transform="rotate(45 {x + 4.5} 68.5)" fill="{GOLD}"/>')
    doc.text(MONO, "FLAGSHIP PROJECT", x + 22, 73, 11, GOLD, tracking=3)
    right = W - PAD
    right -= pill(doc, right, 52, "ACTIVE", EMERALD, dot=True, anchor="end") + 10
    pill(doc, right, 52, span(p["start"], p["end"]), LINE, anchor="end", text=MUTED)

    doc.text(MONO, p["kind"], x, 142, 11, EMERALD_SOFT, tracking=2.4)
    doc.text(DISPLAY, p["name"], x, 214, 66, OFF)
    one_line(SERIF_IT, p["tagline"], 27, colw)
    doc.text(SERIF_IT, p["tagline"], x, 262, 27, SOFT)
    last = doc.paragraph(SANS, p["desc"], x, 312, 16, MUTED, colw, leading=1.6)
    assert last <= 312 + 2 * 16 * 1.6 + 0.1, "flagship description longer than 3 lines"

    sy = 440
    for i, (num, label) in enumerate(p["stats"]):
        sx = x + i * 190
        doc.text(SERIF, num, sx, sy, 46, OFF)
        doc.text(MONO, label, sx, sy + 26, 9.5, DIM, tracking=2.2)
    bottom = chips(doc, p["stack"], x, 500, colw)
    assert bottom <= 572, "flagship stack chips overflow"

    # module map on the right
    mx, my, mw = 700, 112, W - PAD - 700
    doc.text(MONO, "MODULE MAP", mx, my, 10, DIM, tracking=2.4)
    hairline(doc, mx + MONO.width("MODULE MAP", 10, 2.4) + 16, my - 4, mx + mw)
    tw, th, g = (mw - 16) / 2, 112, 16
    for i, (title, sub) in enumerate(p["modules"]):
        tx, ty = mx + (i % 2) * (tw + g), my + 24 + (i // 2) * (th + g)
        hot = i == 0
        doc.add(f'<rect x="{tx:.1f}" y="{ty}" width="{tw:.1f}" height="{th}" rx="12" fill="{CARD}" '
                f'stroke="{EMERALD if hot else LINE}" stroke-opacity="{0.8 if hot else 1}"/>')
        doc.add(f'<rect x="{tx + 20:.1f}" y="{ty + 22}" width="18" height="2" fill="{EMERALD_SOFT if hot else GOLD}"/>')
        doc.text(MONO, f"{i + 1:02d}", tx + tw - 20, ty + 28, 10, DIM, anchor="end", tracking=1.5)
        doc.text(DISPLAY_MED, title, tx + 20, ty + 62, fit(DISPLAY_MED, title, 19, tw - 40), OFF)
        doc.text(SANS, sub, tx + 20, ty + 88, fit(SANS, sub, 13, tw - 40), MUTED)

    hairline(doc, x, 584, W - PAD)
    doc.text(MONO, "UI BRANDED BUNONBRAIN  ·  ENGLISH + BANGLA", x, 614, 10, DIM, tracking=2)
    doc.text(MONO, "OPEN REPOSITORY  ↗", W - PAD, 614, 10.5, EMERALD_SOFT, anchor="end", tracking=2)
    save(doc, f"work-{p['slug']}.svg", out)


def feature_card(out, idx, p):
    CW, CH = 580, 600
    a = p["accent"]
    doc = Doc(CW, CH, f"{p['name']} ({span(p['start'], p['end'])}) — {p['kind'].title()}. {p['desc']}")
    panel(doc, CH, 16)
    glow(doc, CW - 40, 20, 420, a, 0.14)
    x, iw = 44, CW - 88

    doc.text(SERIF, f"{idx:02d}", x - 2, 84, 46, a)
    right = CW - x
    if p.get("live"):
        right -= pill(doc, right, 52, "LIVE", EMERALD, dot=True, anchor="end") + 8
    pill(doc, right, 52, span(p["start"], p["end"]), LINE, anchor="end", text=MUTED)

    doc.text(MONO, p["kind"], x, 134, 10.5, a, tracking=2.2)
    doc.text(DISPLAY, p["name"], x, 182, fit(DISPLAY, p["name"], 38, iw), OFF)
    one_line(SERIF_IT, p["tagline"], 21, iw)
    doc.text(SERIF_IT, p["tagline"], x, 220, 21, SOFT)
    last = doc.paragraph(SANS, p["desc"], x, 262, 15, MUTED, iw, leading=1.55)
    assert last <= 262 + 2 * 15 * 1.55 + 0.1, f"{p['name']}: description longer than 3 lines"

    doc.text(MONO, "HIGHLIGHTS", x, 350, 9.5, DIM, tracking=2.4)
    for i, pt in enumerate(p["points"]):
        y = 382 + i * 30
        doc.add(f'<rect x="{x}" y="{y - 9}" width="6" height="6" rx="1" fill="{a}"/>')
        one_line(SANS, pt, 14.5, iw - 20)
        doc.text(SANS, pt, x + 20, y, 14.5, SOFT)

    bottom = chips(doc, p["stack"], x, 462, iw, size=11, h=26, gap=7)
    assert bottom <= 530, f"{p['name']}: stack chips overflow"

    hairline(doc, x, 546, CW - x)
    if p.get("award"):
        doc.add(f'<rect x="{x}" y="568" width="7" height="7" transform="rotate(45 {x + 3.5} 571.5)" fill="{GOLD}"/>')
        doc.text(MONO, p["context"], x + 18, 576, fit(MONO, p["context"], 10, iw - 150, 1.8), GOLD, tracking=1.8)
    else:
        doc.text(MONO, p["context"], x, 576, 10, DIM, tracking=1.8)
    doc.text(MONO, "REPO  ↗", CW - x, 576, 10.5, a, anchor="end", tracking=2)
    save(doc, f"card-{p['slug']}.svg", out)


def tile(out, p):
    CW, CH = 580, 212
    doc = Doc(CW, CH, f"{p['name']} ({span(p['start'], p['end'])}) — {p['desc']}")
    panel(doc, CH, 14)
    x, iw = 36, CW - 72
    when = span(p["start"], p["end"])
    doc.text(MONO, when, x, 50, 10.5, EMERALD_SOFT, tracking=2)
    doc.text(MONO, p["kind"], x + MONO.width(when, 10.5, 2) + 18, 50, 10.5, DIM, tracking=2)
    right = CW - x
    if p.get("live"):
        right -= pill(doc, right, 32, "LIVE", EMERALD, dot=True, anchor="end", size=9.5, h=24) + 8
    if p.get("event"):
        pill(doc, right, 32, p["event"], GOLD, anchor="end", size=9.5, h=24, text=GOLD)
    doc.text(DISPLAY, p["name"], x, 96, fit(DISPLAY, p["name"], 27, iw), OFF)
    last = doc.paragraph(SANS, p["desc"], x, 128, 14.5, MUTED, iw, leading=1.5)
    assert last <= 128 + 14.5 * 1.5 + 0.1, f"{p['name']}: description longer than 2 lines"
    hairline(doc, x, 168, CW - x)
    doc.text(MONO, p["stack"], x, 192, fit(MONO, p["stack"], 11, iw - 40, 0.3), DIM, tracking=0.3)
    doc.text(SANS, "↗", CW - x, 194, 16, EMERALD_SOFT, anchor="end")
    save(doc, f"more-{p['slug']}.svg", out)


def build_log(out):
    """Every 2026 project on one calendar, packed into lanes."""
    from datetime import date
    items = [dict(FLAGSHIP, accent=EMERALD_SOFT, star=True)] + FEATURED + [m for m in MORE if m["start"] >= "2026"]
    x0, x1 = PAD + 10, W - PAD - 10
    t0, t1 = date(2026, 1, 1).toordinal(), date(2026, 12, 1).toordinal()
    def X(d):
        return x0 + (date.fromisoformat(d).toordinal() - t0) / (t1 - t0) * (x1 - x0)

    lanes, placed = [], []
    for p in sorted(items, key=lambda p: p["start"]):
        bx1, bx2 = X(p["start"]), max(X(p["end"]), X(p["start"]) + 12)
        lw = SANS.width(p["name"], 13) + 12 + (18 if p.get("award") or p.get("event") else 0)
        options = [(False, bx1, bx2 + lw), (True, bx1 - lw, bx2)]
        options = [o for o in options if x0 - 6 <= o[1] and o[2] <= x1 + 2]
        choice = None
        for li, spans in enumerate(lanes):
            for left, lo, hi in options:
                if all(hi + 16 < a or lo > b + 16 for a, b in spans):
                    choice = (li, left, lo, hi)
                    break
            if choice:
                break
        if not choice:
            left, lo, hi = options[0]
            lanes.append([])
            choice = (len(lanes) - 1, left, lo, hi)
        li, left, lo, hi = choice
        lanes[li].append((lo, hi))
        placed.append((p, li, bx1, bx2, left))

    top, lane_h = 150, 34
    H = top + len(lanes) * lane_h + 70
    doc = Doc(W, H, "Build log: every 2026 project placed on a calendar by the dates it was built.")
    panel(doc, H, 18)
    doc.text(MONO, "BUILD LOG", PAD, 70, 11, OFF, tracking=3)
    doc.text(SERIF_IT, "When each project was built, 2026", PAD + MONO.width("BUILD LOG", 11, 3) + 20, 71, 19, MUTED)
    lx = W - PAD
    for label, color, shape in [("HACKATHON", GOLD, "d"), ("FEATURED", EMERALD_SOFT, "b"), ("OTHER", DIM, "b")]:
        lx -= MONO.width(label, 9.5, 2)
        doc.text(MONO, label, lx, 72, 9.5, DIM, tracking=2)
        lx -= 18
        if shape == "d":
            doc.add(f'<rect x="{lx + 2}" y="63" width="7" height="7" transform="rotate(45 {lx + 5.5} 66.5)" fill="{color}"/>')
        else:
            doc.add(f'<rect x="{lx}" y="63" width="12" height="6" rx="3" fill="{color}"/>')
        lx -= 22

    axis_y = 112
    for m in range(12):
        mx = X(f"2026-{m + 1:02d}-01")
        nx = X(f"2026-{m + 2:02d}-01") if m < 11 else x1
        doc.text(MONO, MONTHS[m], (mx + nx) / 2, axis_y, 10, DIM if m < 11 else "#3a3a40", anchor="middle", tracking=2)
        doc.add(f'<rect x="{mx:.1f}" y="{axis_y + 16}" width="1" height="{H - axis_y - 60}" fill="{LINE}" opacity="0.7"/>')
    doc.add(f'<rect x="{x1:.1f}" y="{axis_y + 16}" width="1" height="{H - axis_y - 60}" fill="{LINE}" opacity="0.7"/>')

    now = X("2026-11-28")
    doc.add(f'<rect x="{now:.1f}" y="{axis_y + 16}" width="1.5" height="{H - axis_y - 60}" fill="{EMERALD}" opacity="0.8"/>')
    doc.text(MONO, "NOW", now, H - 26, 9.5, EMERALD_SOFT, anchor="middle", tracking=2)

    featured = {f["slug"] for f in FEATURED} | {FLAGSHIP["slug"]}
    for p, li, bx1, bx2, left in placed:
        cy = top + li * lane_h + 4
        is_feat = p["slug"] in featured
        color = p.get("accent", EMERALD_SOFT) if is_feat else "#4a4a52"
        doc.add(f'<rect x="{bx1:.1f}" y="{cy - 4}" width="{bx2 - bx1:.1f}" height="8" rx="4" fill="{color}"/>')
        hack = p.get("award") or p.get("event")
        name_color = OFF if is_feat else MUTED
        if left:
            tx = bx1 - 10
            if hack:
                tx -= 14
                doc.add(f'<rect x="{tx + 4}" y="{cy - 4}" width="7" height="7" transform="rotate(45 {tx + 7.5} {cy - 0.5})" fill="{GOLD}"/>')
                tx -= 4
            doc.text(SANS, p["name"], tx, cy + 4.5, 13, name_color, anchor="end")
        else:
            tx = bx2 + 10
            if hack:
                doc.add(f'<rect x="{tx}" y="{cy - 4}" width="7" height="7" transform="rotate(45 {tx + 3.5} {cy - 0.5})" fill="{GOLD}"/>')
                tx += 16
            doc.text(SANS, p["name"], tx, cy + 4.5, 13, name_color)
    save(doc, "work-timeline.svg", out)


# ─────────────────────────────── 04 toolkit ───────────────────────────────

TOOLKIT = [
    ("INTELLIGENCE", ["Python", "PyTorch", "OpenCV", "Gemini · Gemma", "Qdrant", "FastAPI"]),
    ("SYSTEMS", ["C# · ASP.NET Core", "Node.js · Express", "Spring Boot", "PostgreSQL · MySQL", "Supabase", "Docker"]),
    ("INTERFACE", ["React", "Next.js", "TypeScript", "JavaScript", "Tailwind CSS", "Vite"]),
    ("FOUNDATIONS", ["C++", "C", "Java", "Algorithms & DS", "Git"]),
]


def toolkit(out):
    H = 400
    doc = Doc(W, H, "Toolkit: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in TOOLKIT))
    panel(doc, H)
    gap = 40
    colw = (W - 2 * PAD - gap * 3) / 4
    for i, (cat, items) in enumerate(TOOLKIT):
        x = PAD + i * (colw + gap)
        doc.text(MONO, cat, x, 90, 10.5, EMERALD_SOFT, tracking=2.6)
        hairline(doc, x, 108, x + colw)
        for j, item in enumerate(items):
            y = 152 + j * 38
            doc.text(MONO, f"{j + 1:02d}", x, y - 1, 9.5, DIM, tracking=1)
            doc.text(SANS, item, x + 34, y, 17, OFF)
    save(doc, "toolkit.svg", out)


# ─────────────────────────────── 05 achievements ───────────────────────────────

SCOREBOARD = [("55", "CONTESTS", "Programming contests entered"),
              ("575", "PROBLEMS SOLVED", "Across three online judges"),
              ("7", "HACKATHONS", "Built against the clock"),
              ("5", "CERTIFICATIONS", "Professional and bootcamp")]

HONOURS = [
    ("2nd", "RUNNER-UP", "UIU CSE Project Show", "United International University · Mar 2026",
     "Full-stack application, industry judges"),
    ("GDE", "FEATURED", "Build with Gemma @ Bangladesh", "Machine Learning Bangladesh · Jul 2026",
     "Google Developer Experts AI Community Highlights"),
    ("Top 10%", "OF 700+ TEAMS", "Infinity AI BuildFest", "CloudCamp Bangladesh · Jun 2026",
     "Top 70 · team Nurtureglow"),
    ("4th", "PLACE", "UIU Team Contest", "United International University · Jul 2026", "Team UIU_No_Signal"),
    ("15th", "PLACE", "Beatcode", "UIU Intra Junior Programming Contest · Mar 2024", ""),
]

CP = [("Codeforces", "Riyad_shamiul", 1035, 252),
      ("CodeChef", "riyad_1418", 1448, 192),
      ("LeetCode", "shamiulislamriyad", 1562, 131)]
LEETCODE_SPLIT = [("EASY", 65, EMERALD), ("MEDIUM", 50, GOLD), ("HARD", 16, "#c2654f")]

CERTIFICATIONS = [
    ("LofiStack Hackathon 2026", "Certificate of Participation", "LofiStack", "Aug 2026"),
    ("The Infinity AI BuildFest 2026", "Certificate of Participation", "CloudCamp Bangladesh", "Jun 2026"),
    ("ICPC Preparation Bootcamp", "Batch 5", "Shohoj Coding", "Dec 2025"),
    ("Problem Solving (Basic)", "", "HackerRank", "Nov 2025"),
    ("Introduction to the Fundamentals of Databases", "", "Simplilearn", "Nov 2025"),
]

TROPHIES = [
    ("gemma", "JUL 2026", "Build with Gemma @ Bangladesh", "Machine Learning Bangladesh · 42+ universities",
     "GDE AI Highlights", "NOGORSATHI AI"),
    ("buildfest", "JUN 2026", "Infinity AI BuildFest", "CloudCamp Bangladesh · 700+ teams", "Top 70 · top 10%", "NURTURE-GLOW"),
    ("lofistack", "AUG 2026", "LofiStack Hackathon", "Team T035 · two problem tracks", "P01 + P12", "TAKARUNWAY · LOADSHED"),
    ("mlbd", "2026", "ML Bangladesh Hackathon", "Accessibility · Computer vision", "Deployed live", "CHOKH"),
    ("sust", "2026", "bKash SUST CSE Carnival", "Codex Community Hackathon", "Online preliminary", "QUEUESTORM INVESTIGATOR"),
    ("ictfest", "2026", "IUT 12th ICT Fest", "Bdapps Agentic AI Hackathon", "Preliminary round", "COWORK BOOKING API"),
    ("techathon", "2026", "IUT Techathon", "Nationals & Rover Summit", "IoT + Discord", "SMART OFFICE MONITOR"),
]


def section_label(doc, label, note=None, y=74):
    doc.add(f'<circle cx="{PAD + 4}" cy="{y - 4}" r="3.5" fill="{GOLD}"/>')
    doc.text(MONO, label, PAD + 20, y, 12, OFF, tracking=3.6)
    if note:
        doc.text(MONO, note, W - PAD, y, 10.5, DIM, anchor="end", tracking=2.4)


def scoreboard(out):
    H = 300
    doc = Doc(W, H, "Highlights: " + ", ".join(f"{n}+ {k.lower()}" if k != "HACKATHONS" and k != "CERTIFICATIONS"
                                               else f"{n} {k.lower()}" for n, k, _ in SCOREBOARD))
    panel(doc, H)
    section_label(doc, "SEASON TOTALS", "AS OF OCT 2026")
    colw = (W - 2 * PAD) / 4
    for i, (n, k, sub) in enumerate(SCOREBOARD):
        x = PAD + i * colw + (32 if i else 0)
        if i:
            doc.add(f'<rect x="{PAD + i * colw:.0f}" y="118" width="1" height="130" fill="{LINE}"/>')
        w = doc.text(DISPLAY, n, x - 4, 198, 92, OFF)
        if k in ("CONTESTS", "PROBLEMS SOLVED"):
            doc.text(SERIF, "+", x + w + 2, 170, 48, GOLD)
        doc.text(MONO, k, x, 230, 11, EMERALD_SOFT, tracking=2.6)
        doc.text(SANS, sub, x, 254, 13.5, DIM)
    save(doc, "ach-scoreboard.svg", out)


def honours(out):
    row = 106
    H = 116 + row * len(HONOURS) + 30
    doc = Doc(W, H, "Honours: " + "; ".join(f"{a} {b.lower()}, {c}" for a, b, c, _, _ in HONOURS))
    panel(doc, H)
    section_label(doc, "HONOURS BOARD", "COMPETITIONS & AWARDS")
    for i, (big, small, event, meta, detail) in enumerate(HONOURS):
        y = 116 + i * row
        hairline(doc, PAD, y, W - PAD)
        doc.text(SERIF, big, PAD - 2, y + 62, fit(SERIF, big, 50, 190), GOLD if i < 3 else OFF)
        doc.text(MONO, small, PAD, y + 86, 9.5, DIM, tracking=2.4)
        doc.text(DISPLAY, event, 310, y + 50, fit(DISPLAY, event, 27, 460), OFF)
        doc.text(SANS, meta, 310, y + 78, 14, MUTED)
        doc.text(SANS, detail, W - PAD, y + 50, fit(SANS, detail, 14.5, 330), EMERALD_SOFT if i < 3 else MUTED,
                 anchor="end")
    hairline(doc, PAD, 116 + row * len(HONOURS), W - PAD)
    save(doc, "ach-honours.svg", out)


def competitive(out):
    H = 400
    total = sum(c[3] for c in CP)
    doc = Doc(W, H, "Competitive programming: " + "; ".join(f"{p} {h}: rating {r}, {n} solved" for p, h, r, n in CP))
    panel(doc, H)
    section_label(doc, "COMPETITIVE PROGRAMMING", f"{total} SOLVED ACROSS PLATFORMS")
    gap = 48
    colw = (W - 2 * PAD - 2 * gap) / 3
    for i, (plat, handle, rating, solved) in enumerate(CP):
        x = PAD + i * (colw + gap)
        hairline(doc, x, 116, x + colw, EMERALD if i == 0 else LINE, 1.5 if i == 0 else 1)
        doc.text(DISPLAY, plat, x, 160, 26, OFF)
        doc.text(MONO, handle, x, 184, 10.5, DIM, tracking=1.2)
        doc.text(DISPLAY, str(rating), x - 3, 262, 66, OFF)
        doc.text(MONO, "RATING", x + DISPLAY.width(str(rating), 66) + 12, 262, 10, EMERALD_SOFT, tracking=2.4)
        doc.text(SANS, f"{solved} problems solved", x, 298, 14.5, MUTED)
        by = 326
        doc.add(f'<rect x="{x}" y="{by}" width="{colw:.0f}" height="5" rx="2.5" fill="#1a1a1d"/>')
        if plat == "LeetCode":
            bx = x
            for name, n, color in LEETCODE_SPLIT:
                w = colw * n / solved
                doc.add(f'<rect x="{bx:.1f}" y="{by}" width="{w:.1f}" height="5" fill="{color}"/>')
                bx += w
            legend = "  ·  ".join(f"{n} {name}" for name, n, _ in LEETCODE_SPLIT)
            doc.text(MONO, legend, x, by + 32, 9.5, DIM, tracking=1.6)
        else:
            doc.add(f'<rect x="{x}" y="{by}" width="{colw * solved / total:.1f}" height="5" rx="2.5" fill="{EMERALD}"/>')
            doc.text(MONO, f"{100 * solved / total:.0f}% OF ALL SOLVES", x, by + 32, 9.5, DIM, tracking=1.6)
    save(doc, "ach-cp.svg", out)


def certifications(out):
    row = 64
    H = 116 + row * len(CERTIFICATIONS) + 40
    doc = Doc(W, H, "Certifications: " + "; ".join(f"{n} — {iss}, {d}" for n, _, iss, d in CERTIFICATIONS))
    panel(doc, H)
    section_label(doc, "CERTIFICATIONS", f"{len(CERTIFICATIONS)} EARNED")
    for i, (name, kind, issuer, date) in enumerate(CERTIFICATIONS):
        y = 116 + i * row
        hairline(doc, PAD, y, W - PAD)
        doc.text(MONO, f"{i + 1:02d}", PAD, y + 40, 10.5, GOLD, tracking=1.5)
        doc.text(DISPLAY, name, PAD + 54, y + 41, 21, OFF)
        doc.text(SANS, kind, 640, y + 40, 14, MUTED)
        doc.text(MONO, f"{issuer.upper()}  ·  {date.upper()}", W - PAD, y + 40, 10, EMERALD_SOFT, anchor="end", tracking=1.6)
    hairline(doc, PAD, 116 + row * len(CERTIFICATIONS), W - PAD)
    save(doc, "ach-certs.svg", out)


def cabinet_summary(out):
    PW, PH = 580, 210
    doc = Doc(PW, PH, f"{len(TROPHIES)} hackathons in 2026")
    panel(doc, PH, 16)
    doc.text(SERIF, f"{len(TROPHIES):02d}", 44, 136, 104, GOLD)
    doc.text(MONO, "HACKATHONS", 200, 92, 12, OFF, tracking=3.6)
    doc.text(SANS, "Seven builds under the clock in 2026,", 200, 124, 15, MUTED)
    doc.text(SANS, "from agents and vision to fintech.", 200, 148, 15, MUTED)
    save(doc, "trophy-summary.svg", out)


def trophy_icon(doc, cx, cy):
    s = f'fill="none" stroke="{GOLD}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"'
    doc.add(f'<g transform="translate({cx} {cy})" {s}>'
            '<path d="M-17 -26H17V-8C17 3 9 11 0 11C-9 11 -17 3 -17 -8Z"/>'
            '<path d="M-17 -20H-25C-25 -10 -21 -5 -15 -4"/><path d="M17 -20H25C25 -10 21 -5 15 -4"/>'
            '<path d="M0 11V21"/><path d="M-11 27H11"/><path d="M-7 21H7V27H-7Z"/></g>')


def plaque(out, slug, year, event, sub, detail, project):
    PW, PH = 580, 210
    doc = Doc(PW, PH, f"{year} — {event}, {sub}. {detail}. Project: {project.title()}")
    panel(doc, PH, 16)
    doc.add(f'<circle cx="92" cy="105" r="46" fill="none" stroke="{GOLD}" stroke-opacity="0.25"/>')
    trophy_icon(doc, 92, 104)
    x = 176
    doc.text(MONO, year, x, 62, 10.5, GOLD, tracking=2.6)
    doc.text(DISPLAY, event, x, 100, fit(DISPLAY, event, 27, PW - x - 40), OFF)
    doc.text(SANS, sub, x, 128, 14.5, MUTED)
    hairline(doc, x, 148, PW - 40)
    doc.text(MONO, project, x, 176, 10.5, EMERALD_SOFT, tracking=2.2)
    doc.text(SANS, detail, PW - 40, 176, 12.5, DIM, anchor="end")
    save(doc, f"trophy-{slug}.svg", out)


# ─────────────────────────────── 07 connect ───────────────────────────────

CONTACTS = [
    ("linkedin", "LINKEDIN", "Md Shamiul Islam Riyad"),
    ("facebook", "FACEBOOK", "shamiul.islam.riyad.2024"),
    ("x", "X / TWITTER", "@sami46982396523"),
    ("youtube", "YOUTUBE", "@ZeroTo420perfect"),
    ("portfolio", "PORTFOLIO", "riyadsn.vercel.app"),
    ("github", "GITHUB", "shamiulriyad"),
    ("codeforces", "CODEFORCES", "Riyad_shamiul"),
    ("codechef", "CODECHEF", "riyad_1418"),
    ("leetcode", "LEETCODE", "shamiulislamriyad"),
    ("hackerrank", "HACKERRANK", "shamiulriyad96"),
]


def contact(out, slug, label, handle):
    CW, CH = 300, 170
    doc = Doc(CW, CH, f"{label.title()}: {handle}")
    panel(doc, CH, 16)
    doc.text(MONO, label, 28, 52, 15, EMERALD_SOFT, tracking=2.4)
    doc.text(SANS, "↗", CW - 28, 56, 26, OFF, anchor="end")
    doc.text(DISPLAY, handle, 28, 130, fit(DISPLAY, handle, 30, CW - 56), OFF)
    save(doc, f"connect-{slug}.svg", out)


def footer(out):
    H = 120
    doc = Doc(W, H, "Md Shamiul Islam Riyad — AI/ML and Software Engineering")
    hairline(doc, PAD, 30, W - PAD, LINE)
    doc.text(SERIF, "MSIR", PAD, 82, 26, OFF)
    doc.text(MONO, "AI/ML  ·  SOFTWARE ENGINEERING  ·  BANGLADESH", W - PAD, 78, 10.5, DIM, anchor="end", tracking=2.6)
    save(doc, "footer.svg", out)


def publish_versioned(name):
    """Rename assets/<stem>.svg to <stem>-<content hash>.svg and point the README at it.

    GitHub redirects README images to raw.githubusercontent.com and drops any
    query string, so browsers kept showing a cached old hero. A new file name
    per version is the only reliable cache buster.
    """
    stem = name[:-len(".svg")]
    assets = os.path.join(ROOT, "assets")
    src = os.path.join(assets, name)
    with open(src, "rb") as f:
        version = hashlib.sha256(f.read()).hexdigest()[:10]
    versioned = f"{stem}-{version}.svg"
    for old in os.listdir(assets):
        if re.fullmatch(rf"{re.escape(stem)}-[0-9a-f]{{10}}\.svg", old) and old != versioned:
            os.remove(os.path.join(assets, old))
    os.replace(src, os.path.join(assets, versioned))

    path = os.path.join(ROOT, "README.md")
    with open(path, encoding="utf-8") as f:
        text = f.read()
    text = re.sub(rf"\./assets/{re.escape(stem)}(-[0-9a-f]{{10}})?\.svg(\?v=[0-9a-f]+)?\"", f'./assets/{versioned}"', text)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--photo", help="hero photo to embed (JPEG or PNG)")
    ap.add_argument("--out", default=os.path.join(ROOT, "assets"))
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)

    hero(args.out, args.photo)
    if os.path.abspath(args.out) == os.path.abspath(os.path.join(ROOT, "assets")):
        publish_versioned("hero.svg")
    for slug, num, title, note in [
        ("identity", "01", "IDENTITY", "WHO · WHAT · HOW"),
        ("form", "02", "CURRENT FORM", "WHERE THE WORK IS"),
        ("work", "03", "SELECTED WORK", "BEST FIRST · DATED"),
        ("toolkit", "04", "TOOLKIT", "INSTRUMENTS OF CHOICE"),
        ("achievements", "05", "ACHIEVEMENTS", "THE CABINET"),
        ("performance", "06", "PERFORMANCE", "LIVE · REFRESHED EVERY 6H"),
        ("connect", "07", "CONNECT", "OPEN CHANNEL"),
    ]:
        band(args.out, slug, num, title, note)
    subband(args.out, "more", "MORE BUILDS", "EVERY OTHER PROJECT · NEWEST FIRST")
    subband(args.out, "practice", "TRAINING GROUND", "PROBLEM-SOLVING ARCHIVES")
    subband(args.out, "cabinet", "HACKATHON CABINET", "SEVEN BUILDS · 2026")
    subband(args.out, "social", "SOCIAL", "FOLLOW · MESSAGE · WATCH")
    subband(args.out, "code", "CODE", "REPOSITORIES · CONTEST PROFILES")
    identity(args.out)
    form(args.out)
    flagship(args.out)
    for i, p in enumerate(FEATURED, 1):
        feature_card(args.out, i, p)
    build_log(args.out)
    for p in MORE:
        tile(args.out, p)
    toolkit(args.out)
    scoreboard(args.out)
    honours(args.out)
    competitive(args.out)
    certifications(args.out)
    for t in TROPHIES:
        plaque(args.out, *t)
    cabinet_summary(args.out)
    for c in CONTACTS:
        contact(args.out, *c)
    footer(args.out)


if __name__ == "__main__":
    main()
