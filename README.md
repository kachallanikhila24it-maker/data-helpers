# data-helpers

Small Python functions for cleaning and summarising lists of data.

## Setup
Needs Python 3.10 or newer.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -e ".[test]"
```

## Functions
| Signature | What it does |
|---|---|
| `remove_duplicates(items) -> list` | Removes duplicates, keeps order |
| `fill_missing(values, fill=0) -> list` | Replaces `None` with `fill` |
| `normalize(values) -> list` | Scales values to 0–1 |
| `summarize(values) -> dict` | Count, min, max, mean, median |

`normalize` and `summarize` raise `ValueError` for empty input.

## Usage
```python
from data_helpers import fill_missing, normalize

clean = fill_missing([10, None, 20], fill=15)
print(normalize(clean))  # [0.0, 0.5, 1.0]
```

## Run tests
```bash
pytest -v
```
