# Pit loss by race condition

How much elapsed time did a pit visit cost under each track condition?

Time both routes between identical timing lines in seconds. Each observation pairs a pit visit with a representative on-track traversal under the same conditions. The median and median absolute deviation (MAD) summarise typical loss and spread. Negative differences are retained for audit.

## Try it

Use Python 3.10 or later. All calculations run locally with the standard library.

```sh
python pit_loss_bands.py
python pit_loss_bands.py example.csv
python -m unittest -v
```

Copy [example.csv](example.csv) to try another scenario. Pass its path as the first argument.
The parser accepts UTF-8 CSV, ignores extra named columns and rejects duplicate headers,
missing measurements and non-finite numbers. Input errors go to stderr with exit code 2.

## Input

| Column | Accepted values |
| --- | --- |
| `visit` | non-empty text |
| `condition` | non-empty text |
| `pit_path_s` | positive number |
| `track_path_s` | positive number |

## Example result

```json
{
  "SC": {
    "visits": 2,
    "median_loss_s": 13.2,
    "mad_s": 0.2,
    "negative_losses": 0
  },
  "green": {
    "visits": 3,
    "median_loss_s": 22.0,
    "mad_s": 0.1,
    "negative_losses": 0
  }
}
```

The example uses synthetic data. This independent F1 engineering exercise makes no claim about an actual team or race.
