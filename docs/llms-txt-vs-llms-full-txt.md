# llms.txt vs llms-full.txt: which one should an agent fetch?

<!-- Generated from data/pages/llms-txt-vs-llms-full-txt.md. Edit that file. -->

| | `llms.txt` | `llms-full.txt` |
| --- | --- | --- |
| Holds | An overview and links | The full text of the docs in one file |
| In the spec | Yes, v2.1 | No. It is a habit that some docs platforms follow |
| Size | Usually a few kilobytes up to a few hundred | Often several megabytes, more than fits in a model's context |
| Use it to | Find the right page, then fetch that page | Search offline, build an index, or give a small product's docs to a model at once |

Start with `llms.txt`. Follow the one or two links that fit the question. Fetch `llms-full.txt` only when you need everything, and check its size first:

```sh
curl -sI https://example.com/llms-full.txt | grep -i content-length
```

In `data/sites.json`, `llms_full_txt_url` is `null` when we found no such file next to `llms.txt`.
