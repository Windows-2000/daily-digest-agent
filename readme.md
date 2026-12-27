# Daily AI Intelligence Digest

An automated Python agent that searches recent AI and technology news, uses Gemini to select and summarize the top 5 stories, and emails a daily HTML briefing via GitHub Actions.

## Setup
1. Copy `.env.example` to `.env` and fill in your credentials.
2. Install dependencies: `pip install -r requirements.txt`
3. Run locally: `python main.py` (or `python main.py --dry-run` to preview `digest.html`)
