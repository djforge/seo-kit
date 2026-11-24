---
description: "Write a content brief for a topic with the brief writer. Uses a research file if you give one."
argument-hint: '"topic" [research-file]'
---

Use the **seo-kit:seo-brief-writer** subagent on: $ARGUMENTS

Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: write to `outputs/brief/<YYYY-MM-DD>-<slug>.md`. If the arguments name a research file, read it. If not, the agent does a short SERP check and says the brief rests on lighter evidence.
