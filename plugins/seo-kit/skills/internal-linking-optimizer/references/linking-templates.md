# Linking templates

Output templates for the site audit mode. Fill every bracket from real data, and name the source of each figure.

## 1. Link structure analysis

```markdown
## Internal link structure

**Domain:** [domain]
**Pages analyzed:** [n]   **Internal links:** [n]   **Average per page:** [n]
**Source:** [crawl export | sitemap plus fetched sample | user list]

| Links per page | Pages | Share |
|---|---|---|
| 0 (orphan) | [n] | [%] |
| 1 to 5 | [n] | [%] |
| 6 to 10 | [n] | [%] |
| 11 to 20 | [n] | [%] |
| 20 or more | [n] | [%] |

### Most linked pages
| Page | Inlinks | Notes |
|---|---|---|

### Important pages that are under-linked
| Page | Current inlinks | Traffic or ranking | Target inlinks |
|---|---|---|---|

**Structure score:** [n]/10. [One line on how it was scored.]
```

## 2. Orphan pages

```markdown
## Orphan pages: [n] found

| Page | Traffic | Priority | Action |
|---|---|---|---|

**High priority (traffic or rankings):** [URL]: link from [pages].
**Medium priority:** [URL]: add to [hub or category].
**Low priority:** [URL]: redirect to [better page] or remove.
```

## 3. Anchor text

```markdown
## Anchor text

| Anchor | Count | Target pages | Assessment |
|---|---|---|---|
| "click here" | [n] | [n] | Not descriptive |
| "[exact keyword]" | [n] | [page] | Possibly over-used |
| "[descriptive phrase]" | [n] | [page] | Good |

For each flagged page: three or four anchor variations (exact, partial, branded, natural).
```

## 4. Topic cluster links

```markdown
## Cluster: [topic]

**Pillar:** [URL]
| Spoke | Links to pillar? | Pillar links to it? | Links to related spokes? |
|---|---|---|---|

### Links to add
| From | To | Anchor text | Why |
|---|---|---|---|
```

## 5. Contextual opportunities

```markdown
## Contextual link opportunities

| Source page | Sentence (exact text) | Anchor | Target (from inventory) | Impact |
|---|---|---|---|---|
```

Rank by the importance of the target page and the relevance of the sentence. At most one new link per paragraph.

## 6. Navigation and footer

```markdown
## Navigation

| Location | Current links | Add | Remove | Reason |
|---|---|---|---|---|
| Main navigation | | | | |
| Footer | | | | |
| Sidebar | | | | |
| Breadcrumbs | | | | |
```

## 7. Implementation plan

```markdown
## Implementation plan

**Summary:** [three sentences: current state, biggest problem, expected effect]

**Current state:** pages, internal links, orphans, under-linked priority pages.

### Phase 1 (week 1): fixes
- [orphans with traffic, broken links, redirect chains]

### Phase 2 (weeks 2 to 3): clusters
- [pillar and spoke links]

### Phase 3 (week 4 and after): contextual links and navigation
- [links added to the most important pages first]

**How to implement:** [who edits what, in which system, with a checklist]

**Tracking:**
| Metric | Baseline | Target | Check on |
|---|---|---|---|
| Orphan pages | | | |
| Average inlinks to priority pages | | | |
| Clicks and impressions for priority pages | | | |
```
