---
description: "Find the pages most worth updating by combining the site inventory with every connected data source (Search Console, Ahrefs, DataForSEO, AI-visibility tracker), and produce a topics list for /seo-kit:pipeline. Works without the pipeline."
argument-hint: '[section or limit]'
---

Use the **seo-kit:seo-analyst** subagent in Refresh opportunities mode. If `context/site-inventory.csv` is missing, tell the user to run `/seo-kit:start` first. Arguments: $ARGUMENTS

Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: it writes `outputs/analyst/<YYYY-MM-DD>-refresh.md` and `-refresh-topics.txt`. Show the top candidates with their evidence and offer `/seo-kit:pipeline --topics <that file>`.
