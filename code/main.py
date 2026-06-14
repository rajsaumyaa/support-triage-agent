import os
import csv
from pathlib import Path
from dotenv import load_dotenv
from retriever import Retriever
from classifier import classify_domain, classify_request_type, classify_product_area
from safety import should_escalate
from responder import generate_response, escalation_response
from logger import log_turn

load_dotenv()

REPO_ROOT = Path(__file__).parent.parent
DATA_DIR = REPO_ROOT / "data"
INPUT_CSV = REPO_ROOT / "support_tickets" / "support_tickets.csv"
OUTPUT_CSV = REPO_ROOT / "support_tickets" / "output.csv"

OUTPUT_COLUMNS = ["Issue", "Subject", "Company", "Response", "Product Area", "Status", "Request Type", "Justification"]

def main():
    print("Loading corpus...")
    retriever = Retriever(str(DATA_DIR))
    print(f"Loaded {len(retriever.docs)} documents.\n")

    with open(INPUT_CSV, newline="", encoding="utf-8") as f:
        tickets = list(csv.DictReader(f))

    results = []

    for i, ticket in enumerate(tickets):
        issue = ticket.get("Issue", "").strip()
        subject = ticket.get("Subject", "").strip()
        company = ticket.get("Company", "").strip()

        print(f"[{i+1}/{len(tickets)}] Processing: {subject or issue[:50]}")

        domain = classify_domain(issue, company)
        request_type = classify_request_type(issue)
        escalate, reason = should_escalate(issue, company)

        retrieved_docs = retriever.search(f"{issue} {subject}", top_k=3)
        product_area = classify_product_area(issue, domain, retrieved_docs)

        if escalate:
            status = "Escalated"
            response = escalation_response()
            justification = f"Escalated because: {reason}"
        else:
            status = "Replied"
            response = generate_response(issue, domain, retrieved_docs)
            justification = f"Answered using {domain} corpus. Top doc: {retrieved_docs[0]['path'] if retrieved_docs else 'none'}"

        log_turn(str(i+1), issue, domain, status, response, justification)

        results.append({
            "Issue": issue,
            "Subject": subject,
            "Company": company,
            "Response": response,
            "Product Area": product_area,
            "Status": status,
            "Request Type": request_type,
            "Justification": justification
        })

        print(f"  → {status} | {product_area} | {request_type}\n")

    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_COLUMNS)
        writer.writeheader()
        writer.writerows(results)

    print(f"Done! Output written to {OUTPUT_CSV}")

if __name__ == "__main__":
    main()