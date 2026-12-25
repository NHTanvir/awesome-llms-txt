# What is llms.txt?

<!-- Generated from data/pages/what-is-llms-txt.md. Edit that file. -->

`llms.txt` is a Markdown file that a site publishes at `/llms.txt`, or below any path such as `/docs/llms.txt`. It gives an AI agent a short overview of the site and links to pages in clean text, so the agent does not have to dig through HTML.

It is a proposal by Jeremy Howard, first published in 2024. The current version is 2.1. No standards body has adopted it.

## The parts, in order

1. An H1 with the name of the project or site. This is the only required part.
2. A blockquote with a short summary.
3. An optional line `Base URL: https://example.com/docs/` for relative links.
4. Any Markdown except H1 and H2: notes on how to use the files below.
5. H2 sections. Each may start with a short paragraph, then holds a list of links: `- [name](url): notes`.

```markdown
# Example Payments

> SDKs and API reference for the Example payments service.

Use the v3 API. Version 2 stops in March.

## Docs

- [Quickstart](https://example.com/docs/quickstart.md): Take a first test payment
- [API reference](https://example.com/docs/api.md): Every endpoint

## Optional reading

- [Changelog](https://example.com/changelog.md)
```

## How it differs from other files

| File | For | Holds |
| --- | --- | --- |
| `robots.txt` | Crawlers | What may be fetched |
| `sitemap.xml` | Search engines | Every indexable page |
| `llms.txt` | Agents at work on a task | A short overview and the pages worth reading |

Source: [llmstxt.org](https://llmstxt.org), read on 2026-12-23.
