# How do I check that my llms.txt is valid?

<!-- Generated from data/pages/check-your-llms-txt.md. Edit that file. -->

CI runs these checks when you open a pull request, and once a week after that.

| Rule | From | How to check |
| --- | --- | --- |
| The file answers with status 200 on your own domain | This list | `curl -sIL https://YOUR-DOMAIN/llms.txt` |
| The content type is `text/plain` or `text/markdown` | This list | Same command, line `content-type` |
| The first non-empty line is an H1 | Spec | `curl -s https://YOUR-DOMAIN/llms.txt \| head -1` prints `# Name` |
| There is one H1 only | Spec | `grep -c '^# '`; lines inside code blocks do not count |
| At least three links in the form `- [name](url): notes`, below an H2 | This list | Look at your H2 sections |

To run the real check on a local file, clone this repo and use Python 3.11 or newer:

```sh
python scripts/llmstxt.py path/to/llms.txt https://YOUR-DOMAIN/llms.txt
```

## What goes wrong most often

We fetched 317 well-known addresses on 2026-12-23. 219 files passed.

| Result | Files |
| --- | --- |
| Valid | 219 |
| No file (404, or no such host) | 44 |
| Fewer than three links below an H2 | 23 |
| No H1 on the first line, or more than one H1 | 11 |
| Redirect to another domain | 9 |
| No answer (timeout, 429 or 5xx) | 8 |
| Served as HTML | 3 |

- **Links before the first H2.** The spec keeps file lists inside H2 sections. A list right after the title counts as notes. Add a line such as `## Docs` above it.
- **YAML front matter or a comment above the title.** The H1 must come first. Only a byte-order mark may stand before it.
- **HTML instead of the file.** Single-page apps answer every address with the same page. Serve the file itself.
- **403 for our checker.** Let non-browser clients read `/llms.txt`; agents are the readers it is made for.
