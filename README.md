# Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

[![make.fun](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3](https://img.shields.io/badge/Python-3-blue.svg)](https://www.python.org/)

Entry for the Make Fun bounty
[Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce).

A kitchen-table DIY perfume recipe in the Santal 33 style, written for a
complete beginner in under 1000 characters: all eight notes (sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus, cedar) with exact grams
for a 100.0 g batch (15.0 g oils + 85.0 g perfumer's alcohol), simple
base-to-top mixing, a plain 4-week maceration/cure, and a clear patch test.

## Run

```sh
python3 main.py
```

This writes the recipe to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`). To write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/santal33-out python3 main.py
```

Python 3 standard library only; deterministic, no network. The script
asserts the batch totals exactly 100.0 g, the text is at most 1000
characters, and all eight required notes are present before writing.

## License

MIT — see [LICENSE](LICENSE).
