import json
import os
import ollama
from rag_lint import retrieve_semantic
MODEL = "qwen2.5:7b"
WARNINGS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lint_warnings")
CATEGORIES = ["BUG", "STYLE", "IGNORE", "REVIEW"]
SEVERITIES = ["critical", "medium", "low"]
LINT_SCHEMA = {
    "type": "object",
    "properties": {
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "filename":      {"type": "string"},
                    "line_no":       {"type": "string"},
                    "rule_id":       {"type": "string"},
                    "message":       {"type": "string"},
                    "category":      {"type": "string", "enum": CATEGORIES},
                    "severity":      {"type": "string", "enum": SEVERITIES},
                    "suggested_fix": {"type": "string"},
                },
                "required": ["filename", "line_no", "rule_id", "message",
                             "category", "severity", "suggested_fix"],
            }
        }
    },
    "required": ["findings"],
}
SYSTEM_PROMPT = """\
You are a senior C++/EDA software engineer reviewing lint warnings.
You are precise and never invent details not present in the warning.

Classify each warning into exactly one category:
  BUG     - could cause functional failure or build error
            (uninitialized variable, missing return, undeclared function)
  STYLE   - coding convention violation, not functional
            (naming convention, indentation, formatting)
  IGNORE  - informational, safe to skip
            (line too long, function too long, split suggestion)
  REVIEW  - ambiguous, needs human judgment
            (unused variable, shadowed variable, implicit cast)

Severity:
  critical - fix before any commit (BUG that causes build failure or data corruption)
  medium   - fix soon (BUG that may cause runtime issues)
  low      - fix when convenient (STYLE or IGNORE)

For EACH warning, return one finding with:
filename, line_no, rule_id, message (verbatim), category, severity, suggested_fix (one sentence).
"""
def read_all_warnings():
    warnings = {}
    for name in sorted(os.listdir(WARNINGS_DIR)):
        if name.endswith(".lint"):
            with open(os.path.join(WARNINGS_DIR, name)) as f:
                warnings[name] = f.read()
    return warnings


def validate(findings):
    if not isinstance(findings, list):
        raise ValueError("findings is not a list")
    for i, f in enumerate(findings):
        for key in ("filename", "line_no", "rule_id", "message",
                    "category", "severity", "suggested_fix"):
            if key not in f:
                raise ValueError(f"finding[{i}] missing '{key}'")
        if f["category"] not in CATEGORIES:
            raise ValueError(f"finding[{i}] bad category {f['category']!r}")
        if f["severity"] not in SEVERITIES:
            raise ValueError(f"finding[{i}] bad severity {f['severity']!r}")
    return findings


def classify(filename, content, max_retries=2):
    note = retrieve_semantic(content)          # RAG: get relevant KB note
    user_msg = (
        "Reference knowledge for this type of warning:\n" + note +
        "\n\nClassify the lint warnings in this file:\n\n"
        "===== " + filename + " =====\n" + content +
        "\n\nReturn one finding per warning."
    )
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": user_msg},
    ]
    last_err = None
    for attempt in range(max_retries + 1):
        resp = ollama.chat(
            model=MODEL,
            messages=messages,
            format=LINT_SCHEMA,
            options={"temperature": 0},
        )
        raw = resp["message"]["content"]
        try:
            obj = json.loads(raw)
            return validate(obj["findings"])
        except (json.JSONDecodeError, ValueError) as e:
            last_err = e
            messages.append({"role": "assistant", "content": raw})
            messages.append({
                "role": "user",
                "content": f"Invalid output: {e}. Re-emit valid JSON matching the schema.",
            })
    raise RuntimeError(f"model failed after retries: {last_err}")


def lint():
    """Full pipeline: read all warnings (code) → classify each file (model) → validated findings."""
    all_findings = []
    for filename, content in read_all_warnings().items():
        findings = classify(filename, content)
        all_findings.extend(findings)
    return all_findings
