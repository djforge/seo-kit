---
name: internal-linking-optimizer
description: >-
  Analyze and improve a site's internal links. Two modes. Single post (one draft before it publishes: suggests contextual links from a verified URL inventory and never links to unpublished pieces) and site audit (link distribution, orphan pages, anchor text, topic clusters, navigation, implementation plan). Use when asked to fix internal links, add links to a draft, find orphan pages, build a topic-cluster link plan, improve site architecture, or spread authority to important pages.
---

# Internal linking optimizer

Recommend internal links that help readers and help search engines understand how pages relate. Every suggested URL must come from a verified inventory, never from memory or guesswork.

Read `pipeline.config.yml` for the site's domains (`official_sources.own`) and `context/product-marketing.md` for the topics and priority pages. If a brief or planned-content file lists unpublished pieces, read it too.

## Step 1: Build the verified URL inventory

Do this first, in both modes. It prevents broken links and wrong path prefixes.

0. **Existing inventory.** If `context/site-inventory.csv` exists and is under 30 days old, start from it. If it is older, use it but also fetch the sitemaps below to catch new pages, and suggest `/seo-kit:start --refresh-inventory`.
1. **Sitemaps.** Fetch `https://<domain>/robots.txt` and every `Sitemap:` URL it lists. Docs and blog sitemaps are often separate from the main one. If a response is a sitemap index, fetch each child sitemap. Collect every `<loc>`.
2. **Content inventory, if one is connected.** If the user has a content-inventory tool, CMS export, crawl CSV or manual URL list, merge it in. Search it by topic: run one query per main topic or named feature in scope.
3. **Merge and deduplicate by full path**, not by the last path segment (many pages share a slug such as `overview`). Prefer the sitemap's URL form when both sources list a page.
4. **Check** that every URL is a full `https://` URL on the site's own domain, with the correct path prefix for its section.
5. **If a source fails** (404, timeout, malformed XML), continue with the others and say what was missing. If nothing works, stop and ask the user for a URL list.

The inventory is the only source of link targets in every later step. If a URL is not in it, do not suggest it.

## Mode 1: Single post

Use for one article or draft before it publishes, or when the caller says `Mode: single post`. Run only Step 1 and this mode.

**Input.** The post (pasted, a file, or a document export that keeps links as `[text](url)`). Read the brief's link plan and guardrails as constraints: a suggestion that breaks a guardrail, such as another post's territory or a call to action the brief rules out, is not allowed. If the post belongs to a series or planned set, read the list of pieces whose status is not published. They have no live URL. Never suggest them.

**Steps.**

1. Build the inventory (Step 1), scoped to this post's topics.
2. Read the post and find the places where a link would help the reader: a feature or term mentioned without a link, a claim that documentation backs, a related published piece. Skip paragraphs that already have two links. Add at most one new link per paragraph. Never repeat a page the post already links (URLs that differ only by a `#fragment` are the same page). Aim for up to 8 new links, and fewer when the post is already well linked.
3. Open each candidate and confirm it covers what the sentence says. A search snippet is not enough.
4. Return a table with one row per suggestion:
   - the sentence exactly as written, so it can be found in the document
   - the anchor text, a phrase taken from that sentence
   - the URL, from the inventory only
   - one line on why it helps the reader

   Then list **existing links to fix** (links whose page does not cover, or contradicts, the sentence) and **not found** (anything you looked for and could not find in the inventory).

Never edit the post. The caller applies the links the user approves. When the finalizer calls this mode, it applies only links that passed step 3.

## Mode 2: Site audit

Use for a whole site or section, or for a list of priority pages.

### Input

Ask for (or take from the context file): the key pages that need more internal links, how content is organized into topics or clusters, and any link map, crawl export or notes on current structure. A sitemap, URL CSV or crawl export is optional because Step 1 builds the inventory. A crawl export with inlinks and outlinks makes the counts exact. Without one, state that link counts are estimated from the pages you fetched, and fetch a representative sample rather than guessing.

### Analysis

Use the output templates in `references/linking-templates.md`. Every recommendation cites a specific data point and names its source (sitemap, crawl export, fetched page, or user-provided).

1. **Link structure.** Total pages analyzed, total internal links, average links per page, distribution (0, 1 to 5, 6 to 10, 11 to 20, 20+), the most linked pages, and important pages that are under-linked. Give a structure score out of 10 and say how you scored it.
2. **Orphan pages.** Pages with no internal links pointing to them. Prioritize by traffic or rankings when you have them. High priority: link from relevant pages. Medium: add to a category or hub. Low: consider redirecting or removing.
3. **Anchor text.** Count generic anchors ("click here", "read more"), exact-match anchors that may be over-used, and the same anchor pointing to several pages. Aim for variety: exact match about 10 to 20 percent, partial match 30 to 40, branded 10 to 20, natural phrasing 20 to 30. Treat those as guides, not quotas. Suggest three or four variations for each flagged page.
4. **Topic clusters.** Map each pillar and its supporting pages. Check that spokes link to the pillar, the pillar links to spokes, and related spokes link to each other where it helps the reader. List the specific links to add.
5. **Contextual opportunities.** For each priority page, find sentences in other pages where a link would help. Every target must be in the inventory.
6. **Navigation and footer.** Review main navigation, footer, sidebar and breadcrumbs. Recommend pages to add or remove, and keep it to what supports the site's priorities.
7. **Implementation plan.** An executive summary, current-state metrics, phased actions (weeks 1 to 4 and after), and how to track results (see `references/linking-templates.md`).

Save the audit to `outputs/links/<YYYY-MM-DD>-link-audit.md`.

## Validation

Before returning:

- Every suggested URL is in the inventory, uses `https://`, is on the site's own domain, and has the right path prefix. No relative paths.
- Every suggestion names a source page, a target page and anchor text.
- Orphan lists give URLs and a recommended action.
- Each data point names its source.
- Documentation links count equally with blog and guide links when they are the most relevant target.
- No link points to a page that is not published.

## Principles

1. Quality over quantity: relevant links, not random ones.
2. Links should help the reader move to the next useful page.
3. Vary anchor text and avoid stuffing keywords.
4. Point authority at the pages that matter to the business.
5. Re-audit as content grows.

## Reference files

- `references/linking-templates.md`: output templates for the audit steps.
- `references/link-architecture-patterns.md`: hub-and-spoke, silo, flat, pyramid and mesh models, how authority flows, and how to measure results.

## Attribution

Based on the Apache-2.0 licensed `internal-linking-optimizer` skill from `aaron-he-zhu/seo-geo-claude-skills`, with changes: tool-specific dependencies removed, a single-post mode, a verified-inventory rule, and rewritten templates. See `NOTICE.md`.
