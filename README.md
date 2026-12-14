# GA6 on Render
Separate service from Telegram. No local Docker required. Use a private source repository and separate dedicated answer repository. Never commit browser authentication, .env or tokens.

## Login on Windows
Install Python 3.11 or 3.12. In PowerShell in this folder:
```
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m playwright install chromium
.\.venv\Scripts\python agent.py login
```
Sign in normally, open GA6, press Enter. data/auth.json is created. Copy its base64 encoding directly to clipboard (this is a reusable login secret, not encryption):
```
Set-Clipboard -Value ([Convert]::ToBase64String([IO.File]::ReadAllBytes((Resolve-Path 'data/auth.json').Path)))
```
Paste only in your private Render GA6_AUTH_B64 environment variable. Clear clipboard with `Set-Clipboard -Value ' '`. Never share the state. Repeat login and update variable if expired. Session-storage-only authentication may not restore; test `/health`.

## Render
Push source (check `git status` for secrets) to private GitHub repo. New > Web Service > connect repository > Docker > Free. Health check `/live`; start command default. Set GA6_AUTH_B64, AI_API_KEY, AI_BASE_URL, AI_MODEL (vision capable), GITHUB_REPO (owner/repo), GITHUB_TOKEN (fine-grained contents write only for answer repo), GITHUB_BRANCH=main, LINK_TYPE=raw, AUTO_SUBMIT=false. Use a separate answer repo with visibility allowed by course, as private raw URLs are generally inaccessible to external grading. Initialize its branch before use. Set QUESTION_SELECTOR if automatic card discovery fails. ANSWER_SELECTOR and SUBMIT_SELECTOR must match the actual active question card and correct submission control. Do not guess them. Configure those after inspecting active portal DOM locally. Only turn AUTO_SUBMIT=true after testing. Preview files are local to service and ephemeral; run locally in dry-run to inspect them.

UptimeRobot HTTP monitor: https://YOUR-SERVICE.onrender.com/health, every 5 minutes. /live is process liveness, /health checks recent successful question-card inspection (503 after 180 seconds stale). It does not mean submission succeeded. Render free services can sleep/restart, have shared usage limits and ephemeral files; uptime monitoring is not a guarantee. Chromium may exceed free memory. Browser state is restored from secret on restart; GitHub existing path prevents some duplicate submissions but task text changes or different output filename may defeat deduplication. A previously published file without confirmed submission is deliberately not resubmitted automatically. The agent checks every 30 seconds when idle; solving may take longer. Page itself updates dynamically. No score verification or retry of failed submissions, and no guarantee of correct chart reconstruction. Only single text-file outputs supported. Do not expose public debugging endpoints or log credentials. Local auth and Docker build/live portal need testing. No deployment has been performed.
