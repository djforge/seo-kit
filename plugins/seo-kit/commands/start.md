---
description: "Set up the pipeline for a site: take the domain, fetch the sitemap into a site inventory, fill in the config, create the context files, and check readiness. Run this first."
argument-hint: "[domain] [--refresh-inventory]"
---

You are onboarding a new site. Arguments: `$ARGUMENTS`

Be brief and practical. Ask for what you need in one message, then do the work. Never ask for a password, API key or token in chat. If a data source needs credentials, tell the user to set them as environment variables and point to the setup guide.

## 1. Ask (skip anything already in the arguments or the config)

- **Primary domain** (required), for example `example.com`.
- **Other domains** that hold content: docs, blog or help subdomains.
- **Brand and product names**, as written in copy.
- **Competitors**: up to five names with their domains. Optional now, needed for competitive research and fact-checking.
- **Which data sources they have**: Ahrefs, DataForSEO, Search Console via SEOgets, an AI-visibility tracker (Peec, Profound or Ahrefs Brand Radar). Say that none is fine to start: the pipeline works with web search alone, with weaker numbers. Recommend SEOgets for Search Console data, and explain that Search Console is what shows the site's own clicks, impressions and queries, which is what makes refresh detection strong.

## 2. Build the site inventory

With `--refresh-inventory`, rebuild it and skip the other steps. Otherwise run:

```
python3 ${CLAUDE_PLUGIN_ROOT}/scripts/build_inventory.py <domain>
```

Run it for each content domain, using `--out` to keep them apart, then merge into `context/site-inventory.csv`. If the script finds no sitemap, ask the user for the sitemap URL (and retry with `--sitemap <url>`), a URL list, or a crawl export, and build the inventory from that.

Report: how many URLs, which sitemaps were read, the sections and their counts, and how many URLs have a last-modified date. If few URLs have `lastmod`, say that staleness checks will rely on Search Console and Ahrefs instead.

Ask the user to confirm the sections: which hold articles worth optimizing (`content_sections`) and which to ignore in content analysis, such as careers, legal and login (`exclude_sections`).

## 3. Write the config

If `pipeline.config.yml` does not exist, copy it from `${CLAUDE_PLUGIN_ROOT}/templates/`. Fill in `brand`, `site.domain`, `site.sitemaps`, `site.content_sections`, `site.exclude_sections`, `official_sources.own`, the competitors, and the `data:` flags for what is connected right now. Leave any unknown value as `[[FILL IN]]`. Do not guess.

Create `context/product-marketing.md` and `context/brand-voice.md` from `${CLAUDE_PLUGIN_ROOT}/templates/context/` if they do not exist.

## 4. Offer to draft the context files

Offer to draft `context/product-marketing.md` from the site itself (home page, product pages, pricing, docs overview). If the user agrees, fetch those pages and draft, then mark the file `DRAFT, review before use` at the top. State only what the pages say, cite the page for each claim, and leave audience, positioning and "words to avoid" as questions for the user, since a site rarely says those honestly. Do not draft the brand voice file from the site unless asked: offer to propose rules from existing articles, and let the user edit them.

## 5. Check readiness and hand over

Run the `/seo-kit:doctor` checks. Then summarize in a few lines: what is set up, what the user still has to fill in, and the best next step:

- **Fastest win:** `/seo-kit:refresh`. It combines the inventory with whatever data is connected to find the pages most worth updating. It works best with Search Console.
- **Planning:** `/seo-kit:strategy` for a quarterly plan.
- **Production:** `/seo-kit:pipeline "topic"` once both context files are filled in.

Do not run any of those without being asked.
