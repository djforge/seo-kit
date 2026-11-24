# Reference: word lists, patterns and JSON-LD templates

## Words a title must not end on

Check the last word before any suffix.

- **Prepositions and conjunctions:** with, for, on, in, and, or, to, at, by, from, of, into, about, than, but
- **Articles and determiners:** the, a, an, its, your, our, their, my, this, these, those
- **Verbs that need an object:** is, are, using, open, prevents, enables, provides, offers, builds
- **Pronouns and clause starters:** you, they, we, it, who, which, what, where, when, why, how, that
- **Modals and auxiliaries:** can, could, should, would, will, do, does, did, have, has, had
- **Subordinating conjunctions:** while, before, after, until, because, since, whether, although, though
- **Extended prepositions:** through, between, without, within, during, across, over, under, among, along, toward, against
- **Other:** other, another, each, every, all, both, either, neither, such, no, any, some, more, most, also, even, just, only, then, very, many, much, few, several

## Modifiers that need a following noun

When one of these is the last word, the phrase is unfinished: real-time, open-source, high-performance, cloud-native, semi-structured, distributed, compressed, advanced, large, recent, various, multiple, specific, particular, sample.

## Title shortening, in order

| Remove or replace | With |
|---|---|
| "Understanding " | nothing |
| "Introducing " | nothing |
| "A Guide to " | nothing |
| "How to " | nothing, only if the title still reads as a phrase |
| " - ", " – " or " — " | ": " |

Capitalize the first letter if shortening lowercased it.

## Contractions that are not unclosed quotes

n't, 's, 're, 'll, 've, 'd, 'm

## Description expansion (last resort)

Prefer adding a specific fact from the page: a number, a named feature, who it is for. Stock phrases such as "A practical guide for developers" add length without information and weaken the snippet. Use them only when the page offers nothing specific, and flag the page for a human rewrite.

## Common export formats

| Tool | Encoding | Delimiter | Key columns |
|---|---|---|---|
| Ahrefs site audit | UTF-16 | Tab | URL, Is indexable page, Organic traffic, Title, Title length, Meta description, Meta description length |
| Screaming Frog | UTF-8 | Comma | Address, Title 1, Title 1 Length, Meta Description 1, Meta Description 1 Length |
| Generic | UTF-8 | Comma | May contain HTML entities. Decode with `html.unescape()`. |

## URL to page type (starting point)

Adapt the folders to the site.

```python
from urllib.parse import urlparse

def get_page_type(url):
    path = urlparse(url).path.rstrip('/')
    if path == '':                     return 'homepage'
    if '/blog/tag/' in url:            return 'blog_tag'
    if '/blog/author/' in url:         return 'blog_author'
    if path.endswith('/blog'):         return 'blog_index'
    if '/blog/' in url:                return 'blog'
    if '/docs/' in url or path.endswith('/docs'):   return 'docs'
    if '/guides/' in url or '/learn/' in url:       return 'guide'
    if '/legal/' in url or '/privacy' in url:       return 'legal'
    if path.endswith('/about'):        return 'about'
    if path.endswith('/contact'):      return 'contact'
    return 'website'
```

## Page type to schema type

| Page type | `@type` |
|---|---|
| homepage | WebSite plus Organization (or Person for a personal site) |
| blog | BlogPosting (or Article) |
| blog_index | CollectionPage plus Blog |
| blog_tag | CollectionPage |
| blog_author | ProfilePage plus Person |
| about | AboutPage plus Organization or Person |
| contact | ContactPage |
| docs, guide, legal, website | WebPage (use TechArticle for technical docs, FAQPage only where the page really is a Q and A list) |

Add `BreadcrumbList` to every page except the homepage.

## JSON-LD templates

Replace `{variables}` with real values. Never invent a date or an author.

### BlogPosting

```json
[
  {
    "@context": "https://schema.org",
    "@type": "BlogPosting",
    "headline": "{title_without_suffix}",
    "description": "{meta_description}",
    "url": "{page_url}",
    "mainEntityOfPage": { "@type": "WebPage", "@id": "{page_url}" },
    "datePublished": "{iso8601_date}",
    "dateModified": "{iso8601_date}",
    "author": { "@type": "Person", "name": "{author_name}", "url": "{author_page_url}" },
    "publisher": { "@type": "Organization", "name": "{brand_name}", "url": "{homepage_url}" },
    "image": "{featured_image_url}"
  },
  {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "{homepage_url}" },
      { "@type": "ListItem", "position": 2, "name": "Blog", "item": "{blog_index_url}" },
      { "@type": "ListItem", "position": 3, "name": "{title_without_suffix}" }
    ]
  }
]
```

### Homepage (WebSite plus Organization)

```json
[
  {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "{site_name}",
    "url": "{homepage_url}",
    "description": "{meta_description}"
  },
  {
    "@context": "https://schema.org",
    "@type": "Organization",
    "name": "{brand_name}",
    "url": "{homepage_url}",
    "description": "{brand_description}",
    "sameAs": ["{profile_url_1}", "{profile_url_2}"]
  }
]
```

Add a `SearchAction` to `WebSite` only if the site really has a search results URL.

### FAQ (raw entries)

Only where the page has a visible question and answer section. Entries must match the visible text.

```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "{question}",
      "acceptedAnswer": { "@type": "Answer", "text": "{answer}" }
    }
  ]
}
```

### Generic page (WebPage)

```json
[
  {
    "@context": "https://schema.org",
    "@type": "WebPage",
    "name": "{title_without_suffix}",
    "description": "{meta_description}",
    "url": "{page_url}",
    "mainEntityOfPage": { "@type": "WebPage", "@id": "{page_url}" }
  },
  {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    "itemListElement": [
      { "@type": "ListItem", "position": 1, "name": "Home", "item": "{homepage_url}" },
      { "@type": "ListItem", "position": 2, "name": "{page_name}" }
    ]
  }
]
```

For other types (CollectionPage, ProfilePage, AboutPage, ContactPage), follow the schema.org property lists and the same pattern: `name`, `description`, `url`, `mainEntityOfPage`, then a breadcrumb.
