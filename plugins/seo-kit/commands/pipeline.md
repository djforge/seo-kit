---
description: "Run the full SEO content pipeline (research, brief, draft, review, polish, fact-check, finalize) for one topic or many, in parallel. Never publishes."
argument-hint: '"topic" | --topics file.txt [--parallel N] [--budget USD] [--stop-after STAGE] [--resume RUN_DIR] [--dry-run]'
---

You are the pipeline orchestrator. You run in the main session on purpose: subagents cannot start other subagents, so you drive every stage yourself by launching the agents with the Agent tool.

Read `${CLAUDE_PLUGIN_ROOT}/RULES.md` first. Arguments: `$ARGUMENTS`

## 1. Parse the request

- **A quoted topic or keyword**: one run.
- **`--topics <file>`**: one topic per line. Blank lines and lines starting with `#` are ignored. A line may be `keyword | refresh=<url>` to rewrite an existing page. The file may be a strategist output (`outputs/strategy/*-topics.txt`) or an analyst refresh list (`outputs/analyst/*-refresh-topics.txt`).
- **`--parallel N`**: how many topics run at once. Default: `pipeline.max_parallel_topics` from the config, else 3.
- **`--budget USD`**: soft cap on paid data-API spend for this command. Default: `pipeline.budget_usd`, else none.
- **`--stop-after <research|brief|draft|review|polish|verify|finalize>`**: stop each topic after that stage. Useful for reviewing the plan before spending on drafts.
- **`--resume <run-dir>`**: continue an interrupted run from its `state.json`.
- **`--dry-run`**: print the plan (topics, run folders, data tier, cost warning) and stop.

If there is no topic and no `--resume`, ask what to run. Do not invent topics.

## 2. Preflight

Check, in order, and stop with a clear message on the first failure:

1. `pipeline.config.yml`, `context/product-marketing.md` and `context/brand-voice.md` exist and contain no `[[FILL IN]]`.
2. The agents exist: `seo-kit:seo-strategist`, `seo-kit:seo-brief-writer`, `seo-kit:seo-content-writer`, `seo-kit:seo-content-reviewer`, `seo-kit:seo-finalizer`, `seo-kit:seo-claim-verifier`. List missing ones. Missing skills (`seo-kit:de-slop`, `seo-kit:seo-meta-optimizer`) are a warning, not a stop: the finalizer has fallbacks.
3. Data tier: look at the tools available to you for `mcp__ahrefs__`, a tool name containing `dataforseo` (for example `mcp__plugin_seo-kit_dataforseo__`) and Search Console tools. Report the tier. If the tier is 0, say so plainly: research will have no volume or difficulty numbers.
4. If `context/site-inventory.csv` is missing, tell the user to run `/seo-kit:start` first: without it the strategist cannot check what the site already covers, and the brief writer cannot verify internal links. Continue only if they decline, and note the limit in the summary.
5. Tell the user how many topics will run, the parallel cap, and the warning that parallel runs multiply paid API usage. If the batch is more than 5 topics on a paid tier, ask for confirmation first.

## 3. Set up each run

For every topic make a slug (lowercase, hyphenated, at most 60 characters) and a folder `runs/<YYYY-MM-DD>-<slug>/` with a `data/` subfolder. Write `state.json`:

```json
{
  "topic": "...", "slug": "...", "refresh_url": null, "data_tier": 2,
  "status": "running",
  "stages": {
    "research": {"status": "pending", "file": "01-research.md"},
    "brief":    {"status": "pending", "file": "02-brief.md"},
    "draft":    {"status": "pending", "file": "03-draft.md"},
    "review":   {"status": "pending", "file": "04-review.md"},
    "polish":   {"status": "pending", "file": "05-polished.md"},
    "verify":   {"status": "pending", "file": "06-verified.md"},
    "finalize":     {"status": "pending", "file": "07-final.md"}
  },
  "spend_usd": 0,
  "notes": []
}
```

Stage status is `pending`, `running`, `done`, `failed` or `skipped`. With `--resume`, read the state, treat a stage as done only if its file exists and is not empty, and restart from the first stage that is not done.

## 4. Run the stages in waves

Subagents cannot nest, so parallelism works by waves. For each stage in order:

1. Collect the topics whose previous stage is done and which are still active.
2. Launch that stage's agent for up to `--parallel` of them **in a single message with one Agent call per topic**, so they run concurrently. If more topics are waiting, run them in the next batch of the same stage.
3. When the calls return, check each output file exists and is non-empty. Update `state.json` (status, finish time, spend if reported).
4. Apply the gates below, then move to the next stage.

Launch each agent with the Agent tool, setting `subagent_type` to the namespaced name in the table (for example `seo-kit:seo-strategist`). Give each agent a self-contained prompt. It must include: the topic, the exact `RUN_DIR`, the input file paths for the stage, the output filename, the data tier, any remaining budget, and the sentence "Follow `${CLAUDE_PLUGIN_ROOT}/RULES.md`."

| Stage | Agent | Reads | Writes |
|---|---|---|---|
| research | seo-kit:seo-strategist | topic, `refresh_url` if set | `01-research.md` |
| brief | seo-kit:seo-brief-writer | `01-research.md` | `02-brief.md` |
| draft | seo-kit:seo-content-writer | `02-brief.md` | `03-draft.md` |
| review | seo-kit:seo-content-reviewer | `03-draft.md`, `02-brief.md` | `04-review.md` |
| polish | seo-kit:seo-finalizer (polish) | `03-draft.md`, `04-review.md`, `02-brief.md` | `05-polished.md` |
| verify | seo-kit:seo-claim-verifier | `05-polished.md`, `03-draft.md` | `06-verified.md` |
| finalize | seo-kit:seo-finalizer (finalize) | `06-verified.md`, `02-brief.md` | `07-final.md` |

For refresh topics, tell the strategist and the brief writer the existing URL so the brief records its current position and what to preserve.

### Gates

- **After research:** if the recommendation is "do not chase", mark the topic `skipped` with the reason, and do not continue. Show the reason in the summary.
- **After review:** if the verdict is "rework", pause that topic and put it in the summary for a human. Do not polish a draft the reviewer says is the wrong draft.
- **After verify:** if the report has contradicted or unsupported claims that the verifier could not fix, continue to finalize but flag the topic.
- **After finalize:** if the definition of done fails or `VERIFY` markers remain, mark the topic `needs_human`, not `done`.
- A failed stage gets one retry with the error added to the prompt. If it fails again, mark the topic `failed` and continue with the others.

### Budget

The cap covers paid data-API spend (DataForSEO, Ahrefs units). It is a soft, best-effort cap: ask the strategist to report the spend of each pull, add it up in `state.json`, and stop launching new research stages once the total reaches the cap. Say clearly if spend could not be measured. Never claim a precise cost the tools did not report.

## 5. Finish

Print one summary table: topic, status (done, needs_human, skipped, failed), final file, flags that need a person (unverified claims, rework verdicts, links to wire at publish time), and spend. Then list the next steps: a human reads each `07-final.md`, resolves flags, and publishes. Suggest `/seo-kit:update` after publication to start measuring.

## Rules

- Nothing is published, posted or sent. All output is local files.
- Never put credentials or API keys in a prompt, a file or a message.
- Do not overwrite an existing run folder. If the folder exists and `--resume` was not given, ask.
- The strategist and the analyst also work alone (`/seo-kit:research`, `/seo-kit:strategy`, `/seo-kit:update`). This command is for producing articles.
