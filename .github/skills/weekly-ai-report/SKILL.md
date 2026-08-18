---
name: weekly-ai-report
description: Generate a weekly report of GitHub Copilot CLI updates relevant to this course - use when asked for a weekly AI report, Copilot CLI changelog digest, or update summary.
---

# Weekly AI Report Skill

Generate an on-demand Markdown report summarizing GitHub Copilot CLI updates
from the past 7 days that are relevant to this course. This skill is invoked
manually — it does not run on a schedule and does not open a pull request.

## Step 1 — Gather recent Copilot CLI updates

Check the following sources for entries from the past 7 days:

- `https://github.com/github/copilot-cli/blob/main/changelog.md` (fetch with
  `web-fetch`)
- The latest releases and commits in the `github/copilot-cli` repo (check
  with the `gh` CLI)

Look for:

- New features or capabilities (e.g., new commands, tools, integrations)
- Significant changes to existing features (renames, deprecations)
- New customization options (e.g., instructions, agents, skills, MCP,
  plugins)

## Step 2 — Filter for beginner relevance

This course targets beginners with no AI/ML experience. Only include updates
that are appropriate for that audience. Exclude anything that is advanced,
marked as experimental, or would otherwise overwhelm a learner. If you are
unsure whether an update is beginner-relevant, leave it out.

## Step 3 — Write the report file

Save the report to `reports/YYYY-MM-DD-ai-report.md`, where `YYYY-MM-DD` is
today's date (create the `reports/` directory if it does not already
exist). Use this structure:

```markdown
# Weekly AI Report — YYYY-MM-DD

## Sources Checked

- Copilot CLI changelog: https://github.com/github/copilot-cli/blob/main/changelog.md
- Copilot CLI releases/commits (via `gh`)

## New Features & Capabilities

- ...

## Changes, Renames & Deprecations

- ...

## New Customization Options

- ...

## Notes

Beginner-relevance filter applied: advanced or experimental features are
excluded.
```

If there are no relevant updates from the past 7 days, still create the
report file, but replace the section content with a single line: "No
beginner-relevant Copilot CLI updates this week." Keep the "Sources Checked"
section either way.

## Step 4 — Confirm with the user

After writing the file, tell the user the report's file path and give a
one- or two-sentence summary of what it contains (or that no updates were
found).
