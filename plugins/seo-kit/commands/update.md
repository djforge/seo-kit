---
description: "Run the weekly, biweekly or monthly SEO and AEO performance update with the SEO analyst. Works without the pipeline."
argument-hint: '[weekly|biweekly|monthly] [period]'
---

Use the **seo-kit:seo-analyst** subagent in Performance update mode. Arguments: $ARGUMENTS

Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: write to `outputs/analyst/<YYYY-MM-DD>-update.md` and append to `context/performance-log.md`. If the agent needs a manual export that is missing or stale, relay its request to the user and wait. When it finishes, show the executive summary and the file path.
