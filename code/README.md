# Support Triage Agent

A terminal-based AI support triage agent built for the HackerRank Orchestrate Hackathon (May 2026). It processes support tickets across three domains — HackerRank, Claude, and Visa — by classifying each ticket, retrieving relevant documentation from the provided corpus, deciding whether to reply or escalate, and generating safe, grounded responses.

---

## Architecture
support ticket
↓
Domain Classifier     → detects HackerRank / Claude / Visa
↓
TF-IDF Retriever      → finds top-3 relevant docs from 774 corpus documents
↓
Safety Checker        → decides if ticket needs escalation
↓
Response Generator    → LLaMA 3.3 70B via Groq generates grounded answer
↓
Output Writer         → writes to output.csv + logs to log.txt

---

## File Structure
code/
├── main.py         → entry point, reads input CSV, writes output CSV
├── retriever.py    → loads corpus, TF-IDF vectorizer, cosine similarity search
├── classifier.py   → domain, request type, and product area classification
├── safety.py       → escalation logic based on sensitive keywords and intent
├── responder.py    → Groq API call with retrieved corpus context
├── logger.py       → append-only log writer per AGENTS.md spec
└── README.md       → this file

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/interviewstreet/hackerrank-orchestrate-may26.git
cd hackerrank-orchestrate-may26
```

### 2. Install dependencies

```bash
pip install groq python-dotenv scikit-learn
```

### 3. Set up environment variables

Create a `.env` file in the repo root:

```bash
echo "GROQ_API_KEY=your_key_here" > .env
```

Get your free Groq API key at https://console.groq.com

---

## Running the Agent

```bash
cd code
python main.py
```

The agent will:
1. Load all 774 corpus documents from `data/`
2. Process each ticket in `support_tickets/support_tickets.csv`
3. Print live progress for each ticket in the terminal
4. Write results to `support_tickets/output.csv`
5. Append conversation log to `~/hackerrank_orchestrate/log.txt`

---

## Output Format

| Column | Description |
|---|---|
| Issue | Original ticket text |
| Subject | Ticket subject line |
| Company | HackerRank / Claude / Visa / None |
| Response | Agent reply or escalation message |
| Product Area | Most relevant support category |
| Status | `Replied` or `Escalated` |
| Request Type | `product_issue`, `bug`, `feature_request`, or `invalid` |
| Justification | Reason for the routing decision |

---

## Escalation Policy

The agent escalates tickets that involve:
- Fraud, stolen cards, or identity theft
- Refund or billing disputes
- Score manipulation requests
- Account access issues where the user is not the owner
- Security vulnerability reports
- Prompt injection attempts
- Requests for internal system logic or documents
- Vague tickets with no identifiable domain

---

## Retrieval Strategy

Uses TF-IDF vectorization with cosine similarity across all 774 corpus documents from the `data/` folder. The top 3 most relevant documents are retrieved per ticket and passed as context to the LLM. The model is strictly instructed to answer only from the provided context and never hallucinate policies.

---

## Model

Uses `llama-3.3-70b-versatile` via Groq API (free tier available at https://console.groq.com). Temperature is set to 0.2 for deterministic, consistent responses.

---

## Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | Your Groq API key |