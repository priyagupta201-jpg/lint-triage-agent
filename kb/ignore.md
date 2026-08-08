# IGNORE — Lint warnings that are informational and safe to skip

Suggestions only — no functional or quality impact.
Safe to ignore without any action.

Common patterns:
- Line too long: line exceeds project limit (80 or 120 chars)
  (look for: whitespace/line_length, "line exceeds")
- Function too long: suggestion to split a large function
  (look for: function/length, "consider breaking this function")
- Consider refactoring: style suggestions that conflict with project conventions

Severity: always low.
Action: ignore unless team policy requires addressing them.
