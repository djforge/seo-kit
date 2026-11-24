---
name: seo-meta-optimizer
description: Optimize title tags, meta descriptions and JSON-LD structured data. Two modes. Single page (one draft or one URL, returns three title options and three description options with exact character counts and a recommendation) and batch (a CSV export from Ahrefs, Screaming Frog or similar, or a site crawl, returns an optimized CSV with grammar, length and duplicate checks). Use when asked to write or fix title tags, meta descriptions, snippets, SERP titles, or schema markup, or to prepare metadata for an article about to publish.
---

# SEO meta optimizer

Produce title tags, meta descriptions and JSON-LD that fit search limits, read as complete sentences, and are unique across the site.

Read `pipeline.config.yml` for the brand name and optional `seo.title_suffix`. Read `context/brand-voice.md` for voice and `context/product-marketing.md` for product names. Use those spellings and capitalizations exactly. If the files are missing, ask the user for the brand name and a one-line description, and say so.

## Limits

| Element | Limit | Notes |
|---|---|---|
| Title tag | 60 characters or fewer, including any suffix | Primary keyword near the front. Search results show the whole title. |
| Meta description | 120 to 160 characters | Complete sentences, states the answer or benefit. |
| JSON-LD `headline` | 110 characters or fewer | Article and BlogPosting. |

Count characters, do not estimate. If you can run code, measure with `len()` and report the exact count including spaces.

## Mode 1: Single page

Use for one article, one draft or one URL, or when the caller says `Mode: single page`. This is the mode the finalizer uses.

1. **Input.** The H1, the page text (pasted, a file, or a URL), and the primary keyword if one exists. A brief names it. With no keyword, infer the phrase a reader with this page's problem would search, say that you inferred it, and write for it.
2. **Search phrasing, not just the H1.** The title tag may differ from the H1 on purpose. The H1 speaks to someone already on the page. The title tag has to match what people search. Do not assume they are equal.
3. **Options.** Write three title tags and three descriptions, each with one line on its angle (keyword first, problem first, outcome first). Give every option its exact character count.
   - Keep the brand suffix on every title option if the config sets one. If a title does not fit with the suffix, write a shorter title. Do not silently drop the suffix.
   - Write from the page. Do not pad with stock phrases.
   - Follow the grammar rules below and the brand voice file. No em dashes.
4. **Recommend** one title and one description, and say why.
5. **Extras, only if asked.** A social (Open Graph) title and description. BlogPosting JSON-LD from the templates in `reference.md`. Two URL slug options: lowercase, hyphenated, about 4 to 7 words with stopwords dropped, taken from the search phrasing. Say that many CMSs generate the slug from the H1 unless someone sets it by hand.
6. **Check the suffix.** Tell the user to confirm on the published page that the CMS does not add the suffix a second time.
7. **Never apply anything.** Return the options in the response and wait for the user to choose. When the finalizer calls this mode, it picks your recommendation and records the choice.

## Mode 2: Batch

Use for many pages: a CSV export (Ahrefs, Screaming Frog, Semrush, or a plain URL, title, description file) or a site to crawl.

Write and run a Python script that does the following.

### 1. Ingest

- **From CSV:** auto-detect encoding (UTF-8 or UTF-16) and delimiter (comma or tab). Decode HTML entities with `html.unescape()`. Map columns to url, current title, current description, and organic traffic if present. Ask if the mapping is ambiguous. Merge multiple files on URL. `reference.md` lists the column names the common tools use.
- **From a site:** read `robots.txt` for `Sitemap:` lines, fetch the sitemaps (following sitemap indexes), and collect every `<loc>`. If there is no sitemap, crawl internal links from the homepage up to a sensible limit (about 500 pages). For each page, extract `<title>`, `<meta name="description">` and every `application/ld+json` block. Skip pages marked `noindex`. Wait 0.5 to 1 second between requests and use one session. Save `crawled_meta_tags.csv` and report counts of pages found, crawled, and missing a title, description or JSON-LD.
- Identify the page type from the URL path (`reference.md` has a starting map). Adjust it to the site's actual structure.

### 2. Optimize titles

Apply this chain in order and stop at the first result that fits in 60 characters and passes the grammar checks:

1. A manual override for that URL, if the user gave one. Always check overrides first.
2. Full title plus suffix.
3. Remove filler openers ("Understanding", "Introducing", "A Guide to") plus suffix. The shortening list is in `reference.md`.
4. Grammar-aware truncation at a clean break plus suffix.
5. Full title without the suffix (for titles that are fine standalone).
6. Shortened title without the suffix.
7. Unpack parentheticals (keep the content, drop the brackets).
8. Truncate without the suffix.
9. Remove parentheticals entirely plus suffix.
10. Cut at the first colon or dash plus suffix.

A grammatically broken title at 59 characters is worse than dropping the suffix.

### 3. Optimize descriptions

- Too long: cut at a sentence boundary, then a phrase boundary, then a comma, then a word boundary, checking grammar each time.
- Too short: expand with specific, page-relevant information. Page-type templates are a last resort and are listed in `reference.md` with a warning.
- Missing: write one from the title and page content.
- Template pages (tags, indexes, legal): build from the URL path and page purpose.

### 4. Grammar checks

Every title and description must pass:

- No trailing comma, unclosed parenthesis, bracket or quotation mark (contractions such as "n't" and "'s" are fine).
- Does not end on a preposition, conjunction, article, determiner, pronoun, modal, auxiliary, or a verb that needs an object. The word lists are in `reference.md`.
- Does not end on a modifier that needs a following noun ("high-performance", "distributed", "multiple").
- No incomplete clause such as a trailing "how", "what" or "why" plus a noun.
- No stray `&`, trailing `|`, `?.`, or truncated code identifier.
- Technical terms keep their correct case. Build a term map from the config, the product marketing file and the brand voice file, plus common terms (API, SQL, AWS, GitHub, JavaScript, macOS). Apply it before using any words taken from a URL.

### 5. Duplicates

Flag identical or near-identical titles and descriptions across pages, plus URL case variants that normalize to the same text. Fix by adding context from the URL path or the page's specific subject. Common sources: tag and index pages, versioned documentation, legal pages, near-identical blog and guide pages, and query-parameter variants.

### 6. JSON-LD

For each page, choose the schema type from the page type (`reference.md` has the map and templates).

- Valid and correct: keep it, mark `unchanged`.
- Present but wrong type or incomplete: fix it, mark `improved`.
- Absent: generate it, mark `generated`.

Rules: use the optimized title (without the suffix) for `name` or `headline` and the optimized description for `description`. Take dates from the sitemap `lastmod` or the page's `<time>` and meta tags, and never invent a date. Take author details from real author pages. Generate `BreadcrumbList` from the URL structure. Set `@context` to `https://schema.org`. Use the page's canonical URL.

### 7. Output

- A CSV with: URL, page type, organic traffic, issues, current title and length, optimized title and length, title changed, current description and length, optimized description and length, description changed, JSON-LD status. Sort by organic traffic, highest first.
- `schema_markup.json`: each URL mapped to its JSON-LD objects.
- Optionally the CSV split by page type into a `by_section/` folder.

Save to `outputs/meta/`. Do not edit the site.

### 8. Validate

Print and fix until errors are zero: total pages, titles and descriptions changed, length violations, grammar violations, remaining duplicates, and JSON-LD checks (parses, has `@context` and `@type`, `headline` within 110 characters, ISO 8601 dates, author has a type and name, no duplicate types on one page, breadcrumb items have position and name). Missing recommended fields (image, `sameAs`) are warnings and do not block.

## Principles

1. Overrides before algorithms.
2. Grammar over character count.
3. The suffix is optional when keeping it would break the sentence.
4. Every page gets a unique title and description.
5. When a page has no useful metadata, take context from its URL path.
6. Validate, fix, repeat until clean.

## Attribution

Adapted from the author's own MIT-licensed `seo-meta-optimizer` project. See `NOTICE.md`.
