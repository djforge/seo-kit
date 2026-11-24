---
description: "Research a topic with the SEO strategist: keyword map, SERP read, competitor footprint, AEO read, recommendation. Works without the pipeline."
argument-hint: '"topic or keyword"'
---

Use the **seo-kit:seo-strategist** subagent in Research mode on this topic: $ARGUMENTS

Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. This is a standalone run, so write to `outputs/research/<YYYY-MM-DD>-<slug>.md` and raw pulls to `outputs/data/`. No run directory is needed. If `context/performance-log.md` exists, tell the agent to use it. When it finishes, show the user the recommendation and the file path, and say that `/seo-kit:pipeline "<topic>"` would turn it into an article.
