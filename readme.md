
# Automated Daily Intelligence & Digest Agent 
  
A scheduled Python agent that finds current AI/tech news, has a language model 
rank and summarize it, and emails a briefing each morning. 
  
## Architecture 
GitHub Actions (cron) -> DuckDuckGo News / RSS -> Google AI Studio (Gemini) -> Gmail SMTP 
  
## Run locally 
    python -m venv .venv 
    source .venv/bin/activate      # Windows: .venv\Scripts\activate 
    pip install -r requirements.txt 
    cp .env.example .env           # then fill it in 
    python main.py --dry-run       # no email sent
  
## Secrets (Settings > Secrets and variables > Actions) 
EMAIL_ADDRESS, EMAIL_APP_PASSWORD, EMAIL_TO, GEMINI_API_KEY 
Optional: add a repository variable GEMINI_MODEL to change the model. 
  
## Design decisions
- The model returns story numbers; the code attaches links, so URLs are never invented.
- Web text is HTML-escaped and treated as untrusted.
- RSS backs up search. 
  
## Limitations 
- AI summaries can sometimes be inaccurate, or maybe completely wrong
- Automated scheduled runs can be delayed.

## What I learned 

.env variables contain sensitive data and an example file of a .env should be made as a template so the consumer can fill their own values in. `git status` checks for files which aren't mentioned in the .gitignore that aren't pushed into the repository and returns them. JSON is very versatile, as it is used to hold any variable of any data type, as well as holding many variables into one variable. 



[Demo Video Link](https://youtu.be/sqbpXR4M40c) 
