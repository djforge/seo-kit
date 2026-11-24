# Data sources

seo-kit works with web search alone (tier 0). Each source below adds signals. Run `/seo-kit:doctor` to see what the plugin detects.

| Source | What it adds | How to connect |
|---|---|---|
| Ahrefs | Volume, difficulty, rankings, backlinks, traffic estimates | Connect the Ahrefs MCP server in Claude Code. |
| DataForSEO | Volume, difficulty, SERPs, AI Overview presence | Set `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` in your shell profile, then restart Claude Code. The plugin ships an MCP entry that reads them. Needs Node 18 or newer. |
| Search Console | Your own clicks, impressions and queries, which makes refresh detection strong | Recommended: SEOgets, connected as an MCP server. Put the exact property id (for example `sc-domain:example.com`) in `data.search_console_property`. |
| AI-visibility tracker | Whether the brand is cited in AI answers, by engine and prompt | Peec, Profound or Ahrefs Brand Radar. Without one, the pipeline makes no AI-citation claims. |

Never paste an API key or password into chat or into `pipeline.config.yml`. Credentials belong in environment variables or in each connector's own sign-in.

After connecting a source, set the matching flag under `data:` in `pipeline.config.yml`.
