# Submitting a site or a tool (for AI agents and people)

1. Fetch the site's `llms.txt` and check it (see [docs/check-your-llms-txt.md](docs/check-your-llms-txt.md)).
2. Fork the repo and branch from `develop`.
3. Add one file: `entries/<registrable-domain>.toml`, from `templates/site.toml`. For `docs.example.co.uk` the file is `entries/example.co.uk.toml`.
4. Run `python scripts/validate.py entries/<domain>.toml` and `python scripts/health.py entries/<domain>.toml` (Python 3.11+, no installs needed).
5. Open a PR to `develop` titled `Add <domain>` and tick the checklist. If CI fails, push the fix to the same PR.

No fork? Use the "Add a site" issue form.

## Template for a site

```toml
name = "Example Docs"
site = "https://docs.example.com"
llms_txt_url = "https://docs.example.com/llms.txt"   # same domain as site
llms_full_txt_url = ""                               # optional
category = "coding-tools"                            # an id from data/categories.toml
kind = "docs"                                        # docs | product | blog | tool
blurb = "API reference and guides for the Example payments SDK."
maintainer = false                                   # true only for the maintainer's own sites
```

## Template for a tool

`tools/<slug>.toml`, for software that makes, checks or reads llms.txt files:

```toml
name = "Example Generator"
url = "https://github.com/example/generator"
kind = "generator"                                   # generator | validator | cms-plugin | library
open_source = true
blurb = "Writes llms.txt from a folder of Markdown files."
```

## What CI checks

- One new or changed file under `entries/` or `tools/`, and no generated file (`README.md`, `llms.txt`, `data/sites.json`, `data/health.json`, `docs/`).
- Fields and values; the file name is the site's registrable domain; one entry per domain; no preview hosts, shorteners or tunnels.
- The live file: status 200 on the same domain, `text/plain` or `text/markdown`, one H1 on the first non-empty line, and at least three links below an H2. No answer gives a warning, not a failure.

## Common rejections

- A generated file was edited -> remove that change.
- The file name is not the domain -> rename it to `<domain>.toml`.
- The URL returns HTML or not 200 -> serve the file itself as `text/plain` or `text/markdown`.
- 403 for non-browser clients -> allow bots to read `/llms.txt`.
- No H1 first, two H1s, or fewer than three links -> fix the file: add H2 sections with `- [name](url): notes`.
- The blurb is marketing copy or over 160 characters -> write one factual sentence that ends with a period.
