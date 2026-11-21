# Lint Warning Triage Agent

A **RAG-grounded LLM pipeline** that classifies C++ lint warnings from EDA codebases into actionable categories — so engineers focus on real bugs, not noise.

> **Why:** a large C++ codebase generates hundreds of lint warnings per build. Manually triaging which are real bugs vs style issues vs safe-to-ignore wastes engineering time. This automates the first-pass classification with domain-aware reasoning.

Built by an EDA engineer applying 15+ years of C++ and simulation domain expertise to AI-assisted code quality tooling. Warnings are synthetic (no proprietary data), but the patterns are real.

---

## What it demonstrates

| Capability | Where |
|---|---|
| **RAG** (retrieve → augment → generate) | `rag_lint.py`, `kb/` |
| **Semantic retrieval** (embeddings + cosine similarity) | `rag_lint.py` |
| **Structured output** (category + severity + reasoning) | `lint_lib.py` |
| **Automated evaluation harness** (scored vs golden key) | `eval_lint.py`, `golden_lint.json` |
| **Domain-aware classification** (EDA C++ context) | `kb/` knowledge base |

---

## Categories

| Category | Meaning |
|---|---|
| `BUG` | Real defect — uninitialized variable, memory error, logic flaw |
| `STYLE` | Cosmetic — naming, formatting, no runtime impact |
| `REVIEW` | Needs human judgment — unused variable, possible dead code |
| `IGNORE` | Informational only — line length, complexity suggestions |

---

## Sample Input / Output

**Input** — a C++ lint warning (`lint_warnings/sim_scheduler.cpp.lint`):
```
sim_scheduler.cpp:42:12: warning: variable 'timeout_cycles' is used uninitialized [-Wuninitialized]
    if (timeout_cycles > MAX_CYCLES) return false;
sim_scheduler.cpp:38:9: note: 'timeout_cycles' declared here
    int timeout_cycles;
```

**Output** — structured JSON from the triage agent:
```json
{
  "category":  "BUG",
  "severity":  "critical",
  "reasoning": "Uninitialized variable in simulation scheduler. If timeout_cycles holds garbage, the branch condition is undefined — can cause simulation hang or wrong early exit. Critical in EDA runtime context.",
  "action":    "Initialize timeout_cycles at declaration: int timeout_cycles = 0; and verify correct default."
}
```

The agent retrieves similar past warnings from the knowledge base (`kb/`) via embedding-based semantic search, then classifies using that context.

---

## Architecture

```
 lint warning ──▶ embed warning ──▶ cosine search kb/ ──▶ retrieve similar examples
                                                              │
                                                              ▼
                                              LLM: classify + severity + fix
                                                              │
                                                              ▼
                                              { category, severity, reasoning, action }

 eval_lint.py ──▶ runs agent over golden_lint.json ──▶ accuracy vs expected categories
```

---

## Run it

**Prereqs:** [Ollama](https://ollama.com) running locally with a model pulled.
```bash
brew install ollama && brew services start ollama
ollama pull qwen2.5:7b
```

**Triage a warning:**
```bash
python rag_lint.py lint_warnings/sim_scheduler.cpp.lint
```

**Run evaluation harness:**
```bash
python eval_lint.py
```
Prints accuracy against `golden_lint.json` — the hand-labeled expected categories for each warning.

---

## The verification mindset, applied to AI

The agent is treated as a **design under test**: `golden_lint.json` is the expected-results file, `eval_lint.py` is the scoreboard. Re-running after any prompt or model change is regression testing for the agent — the same discipline applied to RTL verification.

---

## Limitations

- **Synthetic data** — built on 5 synthetic lint warnings; production use needs a larger golden set from real codebases.
- **Keyword-based kb retrieval** — upgrading to full vector DB would improve recall on large knowledge bases.
- **No auto-fix** — classifies and recommends; applying the fix and re-linting to confirm is the next step.
