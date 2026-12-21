# CV review: acting on the recruiter's feedback

Target roles: Junior Software Developer, Backend Developer, .NET Developer.
Researched on 2026-12-21 against fresh clones of each repository's default branch.

**Files**

| File | What it is |
|---|---|
| `Md_Shamiul_Islam_Riyad_Junior_Software_Developer_CV.pdf` | The revised CV. One A4 page, selectable text, clickable links |
| `Md_Shamiul_Islam_Riyad_Junior_Software_Developer_CV.html` | Source the PDF is printed from |
| `Md_Shamiul_Islam_Riyad_Junior_Software_Developer_CV.md` | Plain-text copy (paste into job portals) |

The `.docx` copy of this CV has **not** been updated and still shows the old version.

---

## 1. Analysis of the CV before this revision

**What already worked** (the reviewer agreed): single column, standard headings, real text (not images),
keywords that match backend job ads (C#, ASP.NET Core, REST, JWT, EF Core, PostgreSQL), one page.

**What held it back**

| Problem | Why it matters |
|---|---|
| Bullets described tasks, not scale or results | "Built the REST API with JWT auth" says what you did, not how big or how good it was. This was the reviewer's first point |
| Professional Summary was generic | "Passionate about problem-solving… eager to contribute…" could describe any student. It used 6 lines and named no target role |
| Strongest evidence was missing | BunonBrain is live with a public demo; rag-kit is on PyPI with a passing test suite; E-Learning won a prize. None of that was on the page |
| rag-kit said "Source code available on request" | The source is public at `github.com/shamiulriyad/rag-learning` (the PyPI page links to it). Hiding it loses credibility for no reason |
| rag-kit listed Node.js as a stack item | Positions you towards Node.js, which you don't want. The npm package is only a project generator |
| Testing was invisible | You have 1,100+ xUnit cases and 332 pytest tests, but "xUnit" and "pytest" appeared nowhere |
| Python missing from languages | rag-kit is a Python package with 332 tests; a recruiter will notice the gap |
| Only 3 certifications, all from 2025 | The reviewer's second point: no sign of recent, ongoing learning |

---

## 2. Project-by-project impact analysis

"Endpoints" means `[HttpGet/Post/Put/Delete/Patch]` attributes in non-test C# files. "Tables" means
entities in the EF Core model snapshot. Commit counts are non-merge commits.

### BunonBrain (repo `FactoryBrain`), Oct 2026 – present. **Strongest project, now listed first**

What it is: a factory-management platform for Bangladesh's garment (RMG) factories: production,
quality control, documents, compliance, attendance, medical centre, approvals, plus AI assistance.

| Metric | Value | How verified |
|---|---|---|
| Your share | 266 of 271 commits | `git shortlog` (Sayem Rahman 4, "Riyad" 1) |
| REST endpoints | 617 in 30 controllers | counted in code |
| Database | 167 tables, 41 EF Core migrations | model snapshot, `Migrations/` |
| Tests | 586 `[Fact]` + 550 `[InlineData]` cases + 9 `MemberData` generators | counted in 85 test files |
| Test types | xUnit + Testcontainers (real PostgreSQL + pgvector), endpoint access matrix, 17 Playwright specs | test code, `frontend/package.json` |
| Security | deny-by-default JWT, rate limiting, append-only audit log | `Program.cs`, README |
| Deployment | Vercel (web), Render (API, RAG), Supabase (DB), public demo with a daily-reset demo DB | README, `render.yaml` |
| Roles | 23 role constants in `SystemRoles` (README says 28) | `AccessCatalog.cs` |

**Impact angle:** it is *deployed and publicly usable*, which matters more to a recruiter than features.
The test suite and the role-by-route access matrix show engineering discipline that most student
projects don't have.

### ShilpoHubBD, Jul – Oct 2026. **Best evidence of teamwork and scale**

| Metric | Value | How verified |
|---|---|---|
| Team | 5 people | `git shortlog` |
| Your backend share | 789 of 958 backend commits | `git shortlog -- backend` |
| Pull requests merged | 112 merge commits by you (102 as "Riyad", 10 as shamiulriyad) | `git log --merges` |
| REST endpoints | 1,144 in 169 controllers | counted in code |
| Database | 315 tables, 102 migrations | model snapshot |
| Architecture | five-project clean architecture (Domain, Application, Data, Infrastructure, Api) | `backend/src` |
| Security | JWT + BCrypt, refresh-token rotation, 9 roles | `AuthService.cs`, `RoleNames.cs` |

**Impact angle:** you carried the backend of a five-person team and integrated other people's work
through 100+ pull requests. That reads as "can work in a real team", which a fresher CV rarely shows.

### E-Learning Platform (repo `DatabaseHub`), Jan – Sep 2026. **The project with an external result**

| Metric | Value | How verified |
|---|---|---|
| Result | 3rd place (2nd runner-up), UIU CSE Project Show, Mar 2026 | your certificate (profile README) |
| Your share | all backend commits; 28 of 30 frontend commits | `git log` per folder |
| REST endpoints | 308 in 25 controllers | counted in code |
| Database | 48 tables, 89 indexes, 23 migrations | `ApplicationDbContext.cs` |
| Real-time | 2 SignalR hubs, a hosted competition scheduler | `Program.cs` |

**Impact angle:** the prize is the only outside judgement of your work, so it now opens the bullets.

### rag-kit (repo `rag-learning`, PyPI `ragkit-dev`), Aug – Nov 2026. **Proof you ship and test**

| Metric | Value | How verified |
|---|---|---|
| Published | PyPI 0.1.0 → 0.1.3 (4 releases); npm `rag-kit-dev` (generator) | PyPI and npm registry APIs |
| Tests | **332 passed**, 4 skipped (integration tests needing API keys) | **ran `pytest` here, Python 3.12** |
| CI/CD | `ci.yml`, `release.yml`, `links.yml`; tag-based releases | `.github/workflows` |
| Paid-API guard | `pytest-socket` blocks network access in tests | `pyproject.toml` |
| Your share | 73 of 78 commits (4 are Dependabot) | `git shortlog` |

**Not usable:** download counts. pypistats and the npm downloads API are blocked here, and download
numbers for new packages are mostly mirrors and bots, so they would not be a credible "users" figure.

**Note:** your *GitHub repo* named `rag-kit` is a different project (a multi-tenant RAG SaaS starter
with an ASP.NET Core gateway). It is also strong, and better .NET evidence than the PyPI toolkit. See
section 3.

### Other projects checked (not on the page)

| Project | Verified facts | Why it is not on the page |
|---|---|---|
| Supplier Quote Checker | **203 tests pass** (ran here); offline evaluation **10/10** decisions and reasons (ran here); README reports 10/10 live and 20/20 on extra packs; live on Streamlit | Python/LangGraph, not .NET. Best swap if you apply for AI-focused roles |
| rag-kit SaaS (GitHub `rag-kit`) | ASP.NET Core gateway, 20 controllers, 113 endpoints, 40 xUnit tests, Python RAG service, React | Overlaps with BunonBrain and the PyPI toolkit |
| Shikho English | 242 commits, all yours; 180 xUnit + 153 Vitest tests | Replaced by rag-kit at your request |
| Avenzaq, BRUHCODE | small (6 and 4 commits) | Weaker; BRUHCODE stores unsalted SHA-256 passwords |
| NogorSathi, Chokh, hackathon repos | 3–5 commits each | Better shown as achievements than as projects |

### Users, clients, revenue

**None of the repositories shows real users, clients or revenue**, so the CV claims none. The
reviewer asked for "how many users/clients it serves". The honest substitutes are: *live and publicly
usable* (BunonBrain), *published to PyPI* (rag-kit), *won a prize* (E-Learning) and *team scale*
(ShilpoHubBD). If any project has had real users (a factory pilot, classmates using E-Learning, people
who installed rag-kit and wrote to you), tell me and it can go in.

---

## 3. Improvements made, section by section

| Section | Change |
|---|---|
| Professional Summary → **Career Objective** | Rewritten for a fresher, as the reviewer asked: names the three target roles, the core stack and what you want from the job. 4 lines instead of 6 |
| Technical Skills | Added **Python**, **xUnit, pytest, Testcontainers**, **pgvector**, **GitHub Actions (CI/CD)**. Renamed "AI & ML Development" to "AI & ML Integration" (more accurate for a backend role). Dropped "HTTP Status Codes" and "Routing & Navigation" wording to keep each row on one line. Moved C# first |
| Projects | Every bullet now has a number from the code. BunonBrain moved to first place with its live demo link. rag-kit links to its public source; Node.js removed from its stack. E-Learning opens with the prize |
| Achievements → **Achievements & Problem Solving** | Kept every competition result. Split EMK and BuildFest onto their own lines. Added the GDE AI Community Highlights feature and a line on learning new tools under hackathon deadlines (the reviewer's "passion" point). 55+ contests added from your portfolio config |
| Certifications → **Training & Certifications** | Same 3 completed items, renamed so new courses fit naturally. Nothing you haven't completed was added |
| Education | Unchanged |

**Further ideas, not applied**

- **Relevant coursework** under Education (e.g. Data Structures, DBMS, OOP, Software Engineering)
  helps ATS matching. Course names aren't in your repos, so send them if you want them added.
- **For AI-heavy roles,** swap rag-kit for Supplier Quote Checker: it has the most convincing measured
  result (10/10 decisions with correct reasons) and a live app.

---

## 4. Verified metrics you can use

**Verified here by running the code**

- rag-kit: 332 automated tests pass
- Supplier Quote Checker: 203 tests pass; offline evaluation 10/10 decisions and reasons, about 0.04 s per pack

**Verified by counting in the code or git history**

- BunonBrain: 617 endpoints in 30 controllers; 167 tables; 41 migrations; 1,136+ xUnit cases; 266 of 271 commits
- ShilpoHubBD: 1,144 endpoints in 169 controllers; 315 tables; 102 migrations; 789 of 958 backend commits; 112 merges; team of 5
- E-Learning: 308 endpoints in 25 controllers; 48 tables; 89 indexes; 23 migrations; all backend code
- rag-kit: 4 PyPI releases; 3 GitHub Actions workflows
- Codeforces repo: 326 `.cpp` solutions

**Needs your confirmation before using**

| Claim | Status |
|---|---|
| BunonBrain "2,800+ tests" (README) | Plausible once the data-driven matrix expands, but I couldn't run `dotnet test` here (no .NET SDK). Run `dotnet test --list-tests` and count; if it is 2,800+, replace "1,100+" in the CV |
| BunonBrain "28 roles", "22 modules", "71 document types" (README) | I counted 23 role constants. Not used in the CV |
| BunonBrain live demo is up | The demo URL is blocked from this sandbox. Open it before sending the CV |
| 575+ problems, 55+ contests, LeetCode 1562, CodeChef 1448 | From your profile README and portfolio config (Oct 2026 snapshot). Live profiles are blocked here; check they are current |
| Top 10 of 144 at EMK, GDE Highlights feature | From you and your profile README; no repository records them |

---

## 5. Recommended training and certifications

**Completed (on the CV):** ICPC Preparation Bootcamp (Shohoj Coding, Dec 2025); Problem Solving (Basic),
HackerRank (Nov 2025); Introduction to the Fundamentals of Databases, Simplilearn (Nov 2025).
Your profile README also lists hackathon certificates (LofiStack 2026, Infinity AI BuildFest 2026).
They are left out because the hackathons already appear under Achievements.

**Recommended (not taken, do not list until finished).** In priority order for backend/.NET roles.
Prices and free access change, so check each page before enrolling.

| # | Course | Provider | Cost | Why it fits |
|---|---|---|---|---|
| 1 | [Foundational C# with Microsoft](https://www.freecodecamp.org/news/free-microsoft-c-sharp-certification/) | Microsoft + freeCodeCamp | Free (~35 h training + 80-question exam) | An official Microsoft-branded C# credential. Quickest win for .NET roles |
| 2 | [Postman API Fundamentals Student Expert](https://academy.postman.com/postman-api-fundamentals-student-expert-certification-1) | Postman | Free (~2–3 h) | Backs up the "API Testing" skills row. Postman says the course is being updated in 2026, so check the badge is still awarded |
| 3 | [Applied Skills: Develop an ASP.NET Core web app that consumes an API](https://learn.microsoft.com/en-us/credentials/applied-skills/develop-an-aspnet-core-web-app-that-consumes-an-api/) | Microsoft Learn | Free training; assessment taken on Microsoft Learn | Microsoft credential tied directly to ASP.NET Core |
| 4 | [Retrieval Optimization: From Tokenization to Vector Quantization](https://learn.deeplearning.ai/courses/retrieval-optimization-from-tokenization-to-vector-quantization) | DeepLearning.AI with Qdrant | Free at launch (~1.5 h) | Matches your Qdrant/RAG work exactly |
| 5 | [Introduction to Generative AI](https://www.cloudskillsboost.google/course_templates/536) | Google Cloud Skills Boost | Free (~45 min, completion badge) | The Google item the reviewer mentioned; can lead to the Generative AI Fundamentals skill badge |
| 6 | [Microsoft Back-End Developer Professional Certificate](https://www.coursera.org/professional-certificates/microsoft-back-end-developer) | Microsoft on Coursera | Paid subscription; Coursera financial aid can be requested | Longer, but covers ASP.NET Core APIs, EF Core and JWT security: exactly your target role |

Items 1, 2, 4 and 5 together take roughly 45 hours, and all are free. Finishing two or three in the next
month answers the reviewer's second point. Add each one to "Training & Certifications" with its month.

---

## 6. The revised CV

See the PDF. Every number in it is traceable to section 4. Before sending it:

- [ ] Open bunonbrain.vercel.app and check the demo loads
- [ ] Check the LeetCode and CodeChef ratings are current
- [ ] Optionally run `dotnet test --list-tests` in `FactoryBrain` and use 2,800+ if confirmed
- [ ] Update the `.docx` copy, or ask me to regenerate it
