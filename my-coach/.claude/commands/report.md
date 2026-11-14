---
description: Summarise interview-practice results into a short progress report.
---

Read `data/results.json` (or call `GET /progress`) and produce a short progress
report containing:

- how many rounds have been practised
- the average total score (out of 20)
- the weakest rubric category across all attempts
- one concrete suggestion for what to focus on next

New scorecards store their category breakdowns. Older scorecards may only have
totals; exclude them from category comparisons and say when there is not enough
category data to identify a weakest area.

Keep it to a few lines. If there are no results yet, say so and suggest running
a round first.

<!--
This is a CUSTOM SLASH COMMAND (Module 6). Type /report in Claude Code and
this prompt runs. Compare the three ways to customise the agent:
  * CLAUDE.md        - always-loaded context, every session
  * slash command    - a canned prompt YOU trigger manually  (this file)
  * Skill            - a capability CLAUDE decides to invoke itself
-->
