# STYLE — Lint warnings for coding convention violations

Not functional — code works correctly but doesn't follow team conventions.
Fix when convenient, not blocking commits.

Common patterns:
- Naming convention: variable/function not following snake_case or camelCase
  (look for: readability-identifier-naming, "does not follow naming convention")
- Indentation: inconsistent spaces or tabs
- Braces: missing braces around single-statement if/for blocks
- Magic numbers: literal constants not named

Severity: always low — style issues never cause runtime problems.
