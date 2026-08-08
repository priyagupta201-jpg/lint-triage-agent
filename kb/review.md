# REVIEW — Lint warnings requiring human judgment

Ambiguous — may or may not be a real issue.
Engineer must review context before deciding to fix or waive.

Common patterns:
- Unused variable: declared but never used
  could be a forgotten assignment (bug) or intentional placeholder (safe to remove)
  (look for: -Wunused-variable, "unused variable")
- Shadowed variable: inner scope variable hides outer scope variable
  could cause subtle wrong-value bugs if unintentional
  (look for: -Wshadow, "declaration shadows")
- Implicit cast: value silently converted between types
  usually safe but can lose precision on narrow conversions

Severity: medium — needs review before deciding.
Action: engineer must read the surrounding code to judge intent.
