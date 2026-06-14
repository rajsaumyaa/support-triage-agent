import os
from pathlib import Path
from datetime import datetime

def get_log_path() -> Path:
    home = Path.home()
    log_dir = home / "hackerrank_orchestrate"
    log_dir.mkdir(parents=True, exist_ok=True)
    return log_dir / "log.txt"

def log_turn(ticket_id: str, issue: str, domain: str, status: str, response: str, justification: str):
    log_path = get_log_path()
    timestamp = datetime.now().isoformat()
    
    entry = f"""
## [{timestamp}] Ticket {ticket_id} — {domain} — {status}

User Prompt (verbatim):
{issue}

Agent Response Summary:
Domain: {domain} | Status: {status} | Justification: {justification}

Response:
{response}

Context:
tool=triage-agent
branch=main
---
"""
    with open(log_path, "a", encoding="utf-8") as f:
        f.write(entry)