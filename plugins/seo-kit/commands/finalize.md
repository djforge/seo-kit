---
description: "Take a reviewed draft to publish-ready with the finalizer: polish (apply review, clean prose, checks) or finalize (metadata and definition of done)."
argument-hint: 'polish|finalize file [review-file]'
---

Use the **seo-kit:seo-finalizer** subagent. Arguments: $ARGUMENTS

The first word is the mode (polish or finalize); if it is missing, let the agent infer it. Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: write to `outputs/finalize/<YYYY-MM-DD>-<slug>.md`. Report failed checks and open items for a human.
