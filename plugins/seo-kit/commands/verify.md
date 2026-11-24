---
description: "Fact-check an article against official sources with the claim verifier."
argument-hint: 'file'
---

Use the **seo-kit:seo-claim-verifier** subagent on: $ARGUMENTS

Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`. Standalone run: write the verified copy to `outputs/verify/<YYYY-MM-DD>-<slug>.md`. Report the verified, partial and unsupported counts and anything the agent could not reach.
