# Lint Warning Triage Agent

A RAG-grounded LLM pipeline that classifies C++ lint warnings into actionable categories with severity scores.

## What it does

Takes a C++ lint warning as input and classifies it into one of:
- **BUG** — likely defect, fix immediately
- **STYLE** — code quality issue, low urgency
- **IGNORE** — known false positive, safe to suppress
- **REVIEW** — needs human judgement

Each classification includes a severity score and reasoning.

## How it works

1. **RAG retrieval** (`rag_lint.py`) — embeds the input warning and retrieves similar examples from the knowledge base (`kb/`) using cosine similarity
2. **LLM classification** (`gen_lint.py`) — sends retrieved context + warning to an LLM with a structured prompt
3. **Evaluation** (`eval_lint.py`) — scores agent output against hand-labeled golden set (`golden_lint.json`)

## Project structure

