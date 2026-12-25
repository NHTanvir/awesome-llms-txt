# Contributing

The steps and the templates are in [AGENTS.md](AGENTS.md). This page is the selection policy.

## Selection criteria

- The site publishes a valid `llms.txt` on its own domain. The check in `scripts/health.py` decides.
- One entry per registrable domain. `www.example.com` and `docs.example.com` are the same site. On shared hosts such as `github.io`, each account is its own domain.
- The site is useful to a reader or an agent: documentation, a product, a blog or a tool.
- Tools make, check or read `llms.txt` files, and are maintained.
- The blurb is one factual sentence in your own words.

Not accepted: preview hosts (`vercel.app`, `netlify.app`, `pages.dev` and others in `data/blocked_domains.txt`), shorteners, gambling or adult sites, link farms, and marketing copy. Only the first three open PRs from one account are reviewed.

## Review

- A correct one-file PR passes `pr.yml`. The review target is 48 hours.
- PRs are merged with a merge commit, never squashed, so your commit stays in the history.
- After the merge, `render.yml` rebuilds the generated files.
- A weekly job fetches every file and updates one "llms.txt health" issue. A site that is `invalid` or `broken` two weeks in a row is listed there for removal. A timeout, 403, 429 or 5xx is `unknown` and never counts.

## Maintainer setup (once)

```sh
gh api -X PUT repos/NHTanvir/awesome-llms-txt/actions/permissions/fork-pr-contributor-approval \
  -f approval_policy=first_time_contributors_new_to_github
gh repo edit NHTanvir/awesome-llms-txt --add-topic awesome,awesome-list,llms-txt,llmstxt,llms-full-txt,llms,llm,ai-agents \
  --add-topic aeo,geo,ai-seo,generative-engine-optimization,documentation,directory \
  --description "awesome-llms-txt is a curated list of sites with a valid llms.txt file, re-fetched weekly and checked against the llmstxt.org spec, plus llms.txt tools"
```

The first command lets `pr.yml` run on most first-time contributors' PRs without a click. The second is needed because awesome-lint fails without a description and the topics `awesome` and `awesome-list`. Merge only when `pr.yml` is green. Do not make it a required check, because `render.yml` pushes the generated files straight to `develop`.

## Development

```sh
uv sync
uv run ruff check . && uv run mypy && uv run pytest
uv run python scripts/validate.py
uv run python scripts/health.py
uv run python scripts/render.py
```

`data/public_suffix_list.dat` is a copy of the [Public Suffix List](https://publicsuffix.org) (Mozilla Public License 2.0, version 2026-12-22). Replace the whole file to update it. Everything else in this repo is CC0-1.0.
