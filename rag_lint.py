"""
rag_lint.py — RAG retrieval for the lint triage agent.

Two versions, same as triage agent:
  retrieve()          — keyword overlap (simple, fast)
  retrieve_semantic() — embeddings + cosine similarity (accurate, needs Ollama)

Both return the single most relevant KB note for a given lint warning.
The note is then pasted into the user_msg to ground the LLM's classification.
"""

import os
import ollama

KB_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kb")
EMBED_MODEL = "nomic-embed-text"


# ===========================================================================
# VERSION 1 — keyword overlap (no model needed, fast)
# ===========================================================================
def retrieve(warning_text):
    """Return the KB note with most keyword overlap with the warning text."""
    best_note = ""
    best_score = -1
    for name in os.listdir(KB_DIR):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(KB_DIR, name)) as f:
            note = f.read()
        score = 0
        for word in note.split():
            if word.lower() in warning_text.lower():
                score += 1
        if score > best_score:
            best_score = score
            best_note = note
    return best_note


# ===========================================================================
# VERSION 2 — semantic retrieval (embeddings + cosine similarity)
# ===========================================================================
def embed(text):
    """Convert text to a vector of numbers representing its meaning."""
    return ollama.embeddings(model=EMBED_MODEL, prompt=text)["embedding"]


def cosine(a, b):
    """Cosine similarity between two vectors: ~1 = similar meaning, ~0 = unrelated."""
    dot   = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5
    return dot / (norm_a * norm_b)


def retrieve_semantic(warning_text):
    """Return the KB note closest in meaning to the warning text."""
    query_vec = embed(warning_text)
    best_note, best_sim = "", -1
    for name in os.listdir(KB_DIR):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(KB_DIR, name)) as f:
            note = f.read()
        sim = cosine(query_vec, embed(note))
        if sim > best_sim:
            best_sim = sim
            best_note = note
    return best_note
