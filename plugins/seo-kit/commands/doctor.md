---
description: "Check that the pipeline is ready: config, context files, agents, skills, data tier and credentials. Reports what each command needs."
argument-hint: ""
---

Check the setup and report. Change nothing. Never print a credential value: report only whether a variable is set.

1. **Files.** `pipeline.config.yml`, `context/product-marketing.md`, `context/brand-voice.md`, `${CLAUDE_PLUGIN_ROOT}/RULES.md`. For each: present or missing, and whether it still contains `[[FILL IN]]` (list the lines).
1b. **Site inventory.** `site.domain` filled in; `context/site-inventory.csv` present, its URL count, the share of URLs with `lastmod`, and its age. Warn if older than 30 days.
2. **Agents.** The seven agents ship with this plugin: `seo-kit:seo-strategist`, `seo-kit:seo-analyst`, `seo-kit:seo-brief-writer`, `seo-kit:seo-content-writer`, `seo-kit:seo-content-reviewer`, `seo-kit:seo-finalizer`, `seo-kit:seo-claim-verifier`. List the files in `${CLAUDE_PLUGIN_ROOT}/agents/` and report any of the seven that is missing (a broken install).
3. **Skills.** List the directories in `${CLAUDE_PLUGIN_ROOT}/skills/` and confirm `de-slop`, `seo-meta-optimizer` and `internal-linking-optimizer` are present. A missing skill is a warning: the finalizer has fallbacks.
4. **Data tier.** From the tools available to you, report which are connected: Ahrefs (`mcp__ahrefs__`), DataForSEO (a tool name containing `dataforseo` (for example `mcp__plugin_seo-kit_dataforseo__`)), Search Console (SEOgets or similar), and an AI-visibility tracker (Peec, Profound, Ahrefs Brand Radar). Name the highest tier available. For DataForSEO, report whether `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` are set (yes or no), and that Node 18 or newer is installed (`node --version`).
5. **Config consistency.** Flag any `data:` flag in the config that does not match what is connected.

Then print a table of commands and what each needs:

| Command | Needs | Better with |
|---|---|---|
| `/seo-kit:research` | config, product-marketing | any data tier |
| `/seo-kit:strategy` | config, product-marketing | Search Console, tier 1 or 2 |
| `/seo-kit:update` | config, a Search Console or tracker connection | AI-visibility tracker, Ahrefs |
| `/seo-kit:check` | config, Search Console | Ahrefs |
| `/seo-kit:refresh` | config, site inventory | Search Console, Ahrefs, DataForSEO, AI tracker (each adds signals) |
| `/seo-kit:start` | a domain | none |
| `/seo-kit:brief` | config, product-marketing, brand-voice | research file |
| `/seo-kit:draft`, `/seo-kit:review`, `/seo-kit:finalize` | config, product-marketing, brand-voice | brief |
| `/seo-kit:verify` | config | web access |
| `/seo-kit:pipeline` | all three files, all agents | tier 1 or higher |

Mark each row ready, ready with limits, or blocked, and for blocked rows say the exact next step (for example "fill in `context/brand-voice.md`" or "set DATAFORSEO_USERNAME in your shell profile"). If the user has no data source connected, point to the data-source guide at https://github.com/djforge/seo-kit/blob/main/docs/data-sources.md, and recommend SEOgets for Search Console data.
