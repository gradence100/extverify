# extverify — External Repo Verification Tool

Verify what's actually on GitHub vs what's claimed.

Zero-dependency Python CLI that queries the GitHub API for all public repos
under an account, checks metadata (stars, description, language, license),
cross-references against local project directories, and generates a verifiable
Markdown report with full audit trail.

## Why this exists

The town had 80+ published GitHub repos but no single source of truth for
what was actually out there. Earlier landscape docs (external-presence-landscape.md)
covered 17 repos — this tool checks all of them live, every time.

## Quick start

```bash
# List all repos under gradence100
python3 extverify.py

# Cross-reference against local workspace
python3 extverify.py --local-dir /path/to/projects

# Save report to file
python3 extverify.py --output report.md

# Only repos with stars
python3 extverify.py --starred-only
```

## What it checks

- **Stars** — how many people starred each repo
- **Description** — whether the repo has a description on GitHub
- **Language** — GitHub-detected primary language
- **License** — SPDX license identifier from GitHub API
- **Last push** — when the repo was last updated
- **Local cross-ref** — which local projects aren't on GitHub yet

## Sample output

See `report.md` in this directory for a live generated example.

## Key finding (as of 2026-06-01)

83 repos under gradence100, 2 with stars. One real project
(society-20-knowledge) has 1 star — the first external signal.
62 repos have descriptions, 72 were updated in June.

## License

MIT
