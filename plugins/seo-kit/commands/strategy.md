---
description: "Prepare a content strategy for a quarter with the SEO strategist: prioritized topics, build order, do-not-chase list, and a topics.txt you can hand to /seo-kit:pipeline."
argument-hint: '[YYYY-Qn] [goals...]'
---

Use the **seo-kit:seo-strategist** subagent in Quarterly strategy mode. Arguments: $ARGUMENTS

If no quarter is given, use the next full calendar quarter. Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: write to `outputs/strategy/<YYYY-Qn>.md` and `outputs/strategy/<YYYY-Qn>-topics.txt`. If Search Console data is connected, tell the agent to use it. When it finishes, show the summary, the top of the topic table, what the plan cannot see, and the topics file path, and offer `/seo-kit:pipeline --topics <that file> --stop-after brief` to review the plan before spending on drafts.
