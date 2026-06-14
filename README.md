# Multi-Domain Support Triage Agent

An NLP-based system that classifies and routes support tickets across multiple business domains.

## Problem Statement

Automate the classification of incoming support tickets to reduce manual triage effort and improve response times across diverse domains.

## Approach

- **Text Preprocessing**: Applied tokenization, stopword removal, and stemming to normalize raw ticket text.
- **Retrieval**: Used TF-IDF vectorization to convert preprocessed text into numerical feature vectors and retrieve the most relevant prior tickets/responses.
- **Classification**: Classifies incoming tickets into the correct domain/category based on vectorized features.
- **Routing Logic**: Confidence-threshold based routing — tickets above the threshold are auto-resolved by the responder; low-confidence tickets are escalated for further analysis via an LLM-based intent disambiguation layer (Claude API).
- **Safety Layer**: Validates inputs and outputs to prevent unsafe or inappropriate responses before they reach the user.
- **Logging**: Tracks agent decisions and routing outcomes for traceability.

## Tech Stack

Python, Scikit-learn, NLTK, TF-IDF, Claude API

## Project Structure

```
├── code/
│   ├── classifier.py      # Ticket classification model
│   ├── retriever.py        # TF-IDF based retrieval of relevant context
│   ├── responder.py        # Generates responses for resolved tickets
│   ├── safety.py            # Input/output safety checks
│   ├── logger.py            # Logs agent decisions and outcomes
│   └── main.py               # Entry point — runs the agent end-to-end
├── support_tickets/
│   ├── sample_support_tickets.csv   # Sample tickets for testing
│   ├── support_tickets.csv           # Full ticket dataset
│   └── output.csv                     # Classified and routed output
├── .env.example
├── .gitignore
└── README.md
```

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # add your ANTHROPIC_API_KEY
python code/main.py
```