import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

ESCALATION_RESPONSE = "Thank you for reaching out. Your request involves a sensitive issue that requires human attention. A member of our support team will contact you shortly to assist you further."

def build_context(retrieved_docs: list[dict]) -> str:
    if not retrieved_docs:
        return "No relevant documentation found."
    context = ""
    for i, doc in enumerate(retrieved_docs):
        context += f"\n--- Document {i+1} (from {doc['domain']}) ---\n"
        context += doc["text"][:1500]
        context += "\n"
    return context

def generate_response(issue: str, domain: str, retrieved_docs: list[dict]) -> str:
    context = build_context(retrieved_docs)

    prompt = f"""You are a helpful support agent for {domain}.

A user has submitted the following support ticket:
\"\"\"{issue}\"\"\"

Use ONLY the following documentation to answer. Do not make up policies or information not present in the docs.
If the documentation does not contain enough information to answer, say so honestly.

Documentation:
{context}

Write a clear, concise, helpful response to the user. Do not mention document numbers or internal references."""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
            max_tokens=500
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        return f"Unable to generate response: {str(e)}"


def escalation_response() -> str:
    return ESCALATION_RESPONSE