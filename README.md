# seo-kit

An SEO and AEO content pipeline for Claude Code. Give it a topic and it researches, briefs, drafts, reviews, polishes, fact-checks and finalizes an article, with a separate agent for each stage. It never publishes. Everything it writes is a local file you review.

It works with web search alone. Connecting Ahrefs, DataForSEO or Search Console adds volume, difficulty and your own click data.

## Install

In Claude Code:

```
/plugin marketplace add djforge/seo-kit
/plugin install seo-kit@seo-kit
```

Then, in the project folder where your site's work will live:

```
/seo-kit:start
```

`/seo-kit:start` asks for your domain, builds a site inventory from your sitemap, and creates `pipeline.config.yml` and two context files in your project. Fill those in, then run `/seo-kit:doctor` to check readiness.

## Commands

| Command | What it does |
|---|---|
| `/seo-kit:start` | One-time site setup: inventory, config, context files |
| `/seo-kit:doctor` | Checks config, context, data sources, and what each command needs |
| `/seo-kit:pipeline "topic"` | Full run for one topic or many (`--topics file.txt`, `--dry-run`, `--stop-after brief`) |
| `/seo-kit:refresh` | Finds the pages most worth updating |
| `/seo-kit:strategy` | Quarterly content plan and a topics file for the pipeline |
| `/seo-kit:research`, `brief`, `draft`, `review`, `finalize`, `verify` | Each pipeline stage, usable alone |
| `/seo-kit:update`, `check` | Performance updates and single-page checks |

## How it keeps you honest

- Every number carries its tool and pull date. Unmeasured metrics are labeled "not measured".
- Claims about products are verified against official domains listed in your config. Anything unverified is flagged, hedged or dropped.
- A finished article is marked `needs_human` while any `VERIFY` marker or author placeholder remains.

## Your files

The plugin holds the agents, commands, skills and templates. Your site's files live in your own project and are never part of the plugin:

- `pipeline.config.yml`: brand, domains, official sources, data flags
- `context/product-marketing.md` and `context/brand-voice.md`: the source of truth the agents follow
- `context/site-inventory.csv`: your URLs, from the sitemap
- `runs/` and `outputs/`: everything the agents produce

## Data sources

See [docs/data-sources.md](docs/data-sources.md). DataForSEO needs `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` in your environment and Node 18 or newer. Never paste credentials into chat.

## Contents

Seven agents (strategist, analyst, brief writer, content writer, content reviewer, finalizer, claim verifier), thirteen commands, and three skills (`de-slop`, `seo-meta-optimizer`, `internal-linking-optimizer`).

## License

MIT
