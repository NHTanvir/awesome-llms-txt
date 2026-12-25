# Awesome `llms.txt` [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> Sites with a valid llms.txt file, re-fetched every week and checked against the llmstxt.org spec, plus the tools to make one.

An `llms.txt` file is a short Markdown page that tells an AI agent what a site covers and where its clean text lives. Each entry here links the file itself and shows its size and number of links from the last check. One entry per domain.

**Add your llms.txt:**

1. Check your file: `curl -sI https://YOUR-DOMAIN/llms.txt` must show 200 and `text/plain` or `text/markdown`; line 1 must be `# Name`.
2. Fork this repo and branch from `develop`.
3. Add ONE file: `entries/YOUR-DOMAIN.toml` (copy [templates/site.toml](templates/site.toml)).
4. Do not edit README.md, llms.txt, data/ or docs/. They are generated after merge.
5. Open a PR to `develop`. CI validates the entry and fetches your file.

One entry per domain. No fork? Use the "Add a site" issue form. AI agents: read [AGENTS.md](AGENTS.md).
