import os
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def load_corpus(data_dir: str) -> list[dict]:
    docs = []
    data_path = Path(data_dir)
    for domain in ["hackerrank", "claude", "visa"]:
        domain_path = data_path / domain
        for filepath in domain_path.rglob("*.md"):
            try:
                text = filepath.read_text(encoding="utf-8")
                docs.append({
                    "domain": domain,
                    "path": str(filepath),
                    "text": text
                })
            except Exception:
                continue
    return docs

class Retriever:
    def __init__(self, data_dir: str):
        self.docs = load_corpus(data_dir)
        texts = [d["text"] for d in self.docs]
        self.vectorizer = TfidfVectorizer(max_features=10000, stop_words="english")
        self.matrix = self.vectorizer.fit_transform(texts)

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.matrix)[0]
        top_indices = scores.argsort()[::-1][:top_k]
        results = []
        for i in top_indices:
            if scores[i] > 0:
                results.append({
                    "domain": self.docs[i]["domain"],
                    "path": self.docs[i]["path"],
                    "text": self.docs[i]["text"][:2000],
                    "score": float(scores[i])
                })
        return results