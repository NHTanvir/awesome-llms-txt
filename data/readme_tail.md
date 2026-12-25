## For AI Agents

```
To find a site's LLM-readable docs, read data/sites.json (fields: name, site, llms_txt_url, llms_full_txt_url, category, kind, health, size_bytes, checked).
Prefer entries with health = "ok". Fetch llms_full_txt_url only when you need the full text.
This list has its own llms.txt at the repo root.
```

## Guides

- [What is llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/what-is-llms-txt.md) - The format in one page.
- [Sites with llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/sites-with-llms-txt.md) - Every site in one table, with size, links and state.
- [Check your llms.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/check-your-llms-txt.md) - The rules, a command for each, and the faults we saw most.
- [Files llms.txt and llms-full.txt](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/llms-txt-vs-llms-full-txt.md) - Which one an agent should fetch.
- [Compared with llms-txt-hub](https://github.com/NHTanvir/awesome-llms-txt/blob/develop/docs/vs-llms-txt-hub.md) - What each list is good at.

## Limits

- Valid means: the file answers, starts with one H1 and has at least three links in H2 sections. The spec requires only the H1; the link minimum is a rule of this list.
- The check does not open the linked pages or judge the text.
- A site that blocks our checker, or answers too slowly, is `unknown` in `data/sites.json`. It is never called broken for that.
- The spec is a proposal, now at v2.1. It does not define `llms-full.txt`.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/` or `tools/`. Entries by the maintainer are tagged "(maintainer)". No sponsors and no affiliate links.
