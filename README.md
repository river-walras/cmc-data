## Usage

Install dependencies with uv:

```bash
uv sync
```

Fetch a single CoinMarketCap time series:

```python
import cmc_data

df = cmc_data.get_global_marketcap_24h()
print(df.head())
```

Fetch every URL from `URL.txt`:

```python
import cmc_data

frames = cmc_data.fetch_all()
print(frames.keys())
```

Every public `get_*` function returns a `pandas.DataFrame` with a UTC `timestamp`
column. Nested series, such as exchange details and top constituents, are
expanded into long-form rows.
