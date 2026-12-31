# Automated Daily Intelligence & Digest Agent

***Wake up to a curated AI & tech news briefing in your inbox every morning.***

This autonomous Python agent runs on a daily schedule in the cloud, gathers the latest AI and technology headlines, uses Google Gemini to filter out noise and rank the top 5 stories, and emails a clean HTML summary straight to your inbox before your day begins.

---

## How It Works in Plain English
1. **Wakes Up Automatically:** Every morning, a scheduled GitHub Actions timer triggers the agent without needing your computer turned on.
2. **Gathers Fresh News:** It pulls the latest AI and tech stories from DuckDuckGo News (with TechCrunch and MIT RSS feeds as a backup).
3. **Reads, Ranks & Summarizes:** Google Gemini analyzes the headlines, picks the top 5 distinct stories, and writes concise takeaways.
4. **Delivers to Your Inbox:** Python formats the summaries into an HTML briefing with verified source links and emails the final digest directly to you.

---

## Demo & Live Preview
* **Demo Video:** [Watch Walkthrough Video](https://www.youtube.com/watch?v=sqbpXR4M40c) 
* **Automation Status:** Scheduled daily via GitHub Actions (`cron` + manual `workflow_dispatch`)

---

## System Architecture

```text
[GitHub Actions (Cron Trigger)]
              │
              ▼
[Data Ingestion Layer] ──────► Primary: DuckDuckGo News Search (ddgs)
              │            ──► Fallback: TechCrunch & MIT RSS Feeds
              ▼
[Sanitization & Grounding] ──► HTML-escaping & indexing stories by ID
              ▼
[Intelligence Layer] ────────► Google AI Studio (Gemini API)
              │                 • Ranks top 5 stories by relevance
              │                 • Generates structured summaries (JSON)
              │                 • Returns Story IDs (prevents hallucinated URLs)
              ▼
[Delivery Layer] ────────────► Python smtplib & email.message (Gmail SMTP)
                                • Re-attaches verified source URLs
                                • Dispatches formatted HTML morning briefing
```

---

## Key Features & Engineering Design Decisions
* **Zero Hallucinated Links (ID-Based Grounding):** Instead of asking the LLM to output URLs, which models frequently fabricate or alter, the prompt instructs Gemini to return only the numeric IDs of the top-ranked stories. `agent.py` then maps those IDs back to the verified source URLs fetched during ingestion.
* **Prompt Injection & XSS Defense:** All scraped headlines and snippets from the web are HTML-escaped via `html.escape()` and treated strictly as untrusted data before being passed into the prompt or rendered into the email template.
* **Resilient Data Ingestion:** If the primary DuckDuckGo News search hits a rate limit or returns fewer than 5 results, the agent automatically falls back to curated tech RSS feeds so the morning briefing never fails silently.
* **Safe Local Testing (`--dry-run`):** Includes a CLI flag to execute the full fetch, rank, and summarize pipeline and save `digest.html` locally without sending an email.

---

## Tech Stack
* **Language:** Python 3.10+
* **LLM & AI:** Google AI Studio (`google-genai` / Gemini API)
* **Data Sources:** DuckDuckGo News (`ddgs`), RSS (`urllib.request` + `xml.etree.ElementTree`)
* **Automation & CI/CD:** GitHub Actions (Cron Scheduler)
* **Email Delivery:** Python `smtplib` & `email.message` (Gmail SMTP over SSL)

---

## Project Structure

```text
daily-digest-agent/
├── .github/
│   └── workflows/
│       └── daily_digest.yml   # Cron schedule and CI execution pipeline
├── agent.py                   # News ingestion, RSS fallback, and Gemini JSON ranking
├── main.py                    # HTML email formatting, --dry-run preview, and SMTP delivery
├── requirements.txt           # Python dependencies
├── .env.example               # Template for required environment variables
└── .gitignore                 # Excludes .env, .venv, __pycache__, and digest.html
```

---

## Local Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com
cd daily-digest-agent
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows (Command Prompt):
.venv\Scripts\activate.bat
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy the example environment file and add your credentials:
```bash
cp .env.example .env
```

Open `.env` and fill in your values (without quotes):
```env
GEMINI_API_KEY=your_google_ai_studio_api_key
GEMINI_MODEL=gemini-3.5-flash
EMAIL_ADDRESS=your_sender_gmail@gmail.com
EMAIL_APP_PASSWORD=your_16_character_gmail_app_password
EMAIL_TO=recipient_email@gmail.com
```

### 5. Run a test (Dry Run or Live Email)
Preview the HTML output locally (`digest.html`) without sending an email:
```bash
python main.py --dry-run
```

Send a live test email immediately:
```bash
python main.py
```

---

## GitHub Actions Deployment (Automated Daily Runs)
To run this agent automatically every morning in the cloud:
1. Push this repository to GitHub.
2. Go to **Settings → Secrets and variables → Actions**.
3. Under **Repository secrets**, click **New repository secret** and add:
   * `GEMINI_API_KEY` -> Your API key from Google AI Studio.
   * `EMAIL_ADDRESS` -> The Gmail account sending the briefing.
   * `EMAIL_APP_PASSWORD` -> Your 16-character Google App Password (requires 2-Step Verification enabled on the Google account).
   * `EMAIL_TO` -> The destination email address for the daily digest.
4. *(Optional)* Under the **Variables** tab, add `GEMINI_MODEL` (e.g., `gemini-3.5-flash`) to override the default model without changing code.

---

## Known Limitations
* **LLM Accuracy:** AI-generated summaries can occasionally misinterpret nuance or produce inaccurate takeaways from short news snippets.
* **Cron Scheduling Delays:** GitHub Actions scheduled workflows run on shared infrastructure and can experience queue delays during peak hours.
* **Snippet-Level Context:** The agent ranks and summarizes based on headlines and RSS/search summaries rather than scraping full paywalled articles.

---

## What I Learned
* **Secrets Management:** `.env` files hold sensitive credentials that must never be committed to version control. Creating a `.env.example` template lets other developers configure the project safely without exposing private keys.
* **Git Hygiene:** Using `git status` alongside a properly configured `.gitignore` ensures untracked local environments (`.venv`) and secret files stay out of the public repository.
* **Structured Data with JSON:** JSON is a versatile format for holding nested data types and structured lists, making it ideal for enforcing predictable outputs between an LLM and a Python script.

---

## Future Improvements (V2 Roadmap)
* Add topic filters (e.g., AI Agents, Cybersecurity, Cloud Infrastructure) via a config file.
* Store past story URLs in a lightweight SQLite or JSON log to prevent duplicate stories across consecutive days.
* Add mobile-responsive media queries to the HTML email layout.

---

## Author & Mentorship
* **Built by:** Abdullah *(Winter Break AI Engineering & Automation Program)*
