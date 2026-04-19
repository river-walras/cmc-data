from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import httpx
import pandas as pd

Json = dict[str, Any]

DEFAULT_TIMEOUT = 30.0
DEFAULT_HEADERS = {
    "accept": "application/json",
    "user-agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    ),
}

URLS = {
    "global_marketcap_24h": "https://api.coinmarketcap.com/data-api/v4/global-metrics/quotes/historical?range=24h&convertId=2787&module=marketcap",
    "global_marketcap_all": "https://api.coinmarketcap.com/data-api/v4/global-metrics/quotes/historical?range=ALL&convertId=2787&module=marketcap",
    "global_spot_volume_all": "https://api.coinmarketcap.com/data-api/v3/global-metrics/spot/chart?range=ALL&convertId=2787",
    "exchange_spot_cex_all": "https://api.coinmarketcap.com/data-api/v3/global-metrics/exchange-spot/chart?range=ALL&convertId=2787&exchangeType=cex",
    "exchange_spot_dex_all": "https://api.coinmarketcap.com/data-api/v3/global-metrics/exchange-spot/chart?range=ALL&convertId=2787&exchangeType=dex",
    "open_interest_all": "https://api.coinmarketcap.com/data-api/v4/open-interest/chart?range=ALL&convertId=2787",
    "derivatives_all": "https://api.coinmarketcap.com/data-api/v4/derivatives/chart?range=ALL&convertId=2787",
    "volmex_implied_volatility_all": "https://api.coinmarketcap.com/data-api/v4/volmex-implied-volatility/chart?range=ALL&convertId=278",
    "derivatives_all_2": "https://api.coinmarketcap.com/data-api/v4/derivatives/chart?range=ALL&convertId=2787",
    "fear_greed": "https://api.coinmarketcap.com/data-api/v3/fear-greed/chart?start=1773849600&end=1776528000",
    "pi_cycle_top_all": "https://api.coinmarketcap.com/data-api/v3/market-cycles/pi-cycle-top?range=ALL&convertId=2787",
    "rainbow_all": "https://api.coinmarketcap.com/data-api/v3/market-cycles/rainbow?range=all&convertId=2787",
    "dominance_all": "https://api.coinmarketcap.com/data-api/v3/global-metrics/dominance/chart?range=all",
    "top20_historical_all": "https://api.coinmarketcap.com/data-api/v3/top20/historical/chart?range=all",
    "top100_historical_all": "https://api.coinmarketcap.com/data-api/v3/top100/historical/chart?range=all",
    "etf_netflow_all_30d": "https://api.coinmarketcap.com/data-api/v3/etf/overview/netflow/chart?category=all&range=30d&convertId=2787",
    "etf_aum_all_30d": "https://api.coinmarketcap.com/data-api/v3/etf/overview/aum/chart?category=all&range=30d&convertId=2787",
    "etf_aum_market_cap_ratio_all_30d": "https://api.coinmarketcap.com/data-api/v3/etf/aum/market-cap/ratio?category=all&range=30d",
    "etf_netflow_btc_all": "https://api.coinmarketcap.com/data-api/v3/etf/overview/netflow/chart?category=btc&range=all&convertId=2787",
    "etf_aum_btc_all": "https://api.coinmarketcap.com/data-api/v3/etf/overview/aum/chart?category=btc&range=all&convertId=2787",
    "etf_aum_market_cap_ratio_btc_all": "https://api.coinmarketcap.com/data-api/v3/etf/aum/market-cap/ratio?category=btc&range=all",
    "etf_netflow_eth_all": "https://api.coinmarketcap.com/data-api/v3/etf/overview/netflow/chart?category=eth&range=all&convertId=2787",
    "etf_aum_eth_all": "https://api.coinmarketcap.com/data-api/v3/etf/overview/aum/chart?category=eth&range=all&convertId=2787",
    "etf_aum_market_cap_ratio_eth_all": "https://api.coinmarketcap.com/data-api/v3/etf/aum/market-cap/ratio?category=eth&range=all",
}


def fetch_dataframe(
    url: str,
    *,
    client: httpx.Client | None = None,
    timeout: float = DEFAULT_TIMEOUT,
) -> pd.DataFrame:
    """Fetch a CoinMarketCap time-series endpoint as a pandas DataFrame."""
    payload = _get_json(url, client=client, timeout=timeout)
    return _payload_to_dataframe(payload)


def get_global_marketcap_24h(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["global_marketcap_24h"], **kwargs)


def get_global_marketcap_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["global_marketcap_all"], **kwargs)


def get_global_spot_volume_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["global_spot_volume_all"], **kwargs)


def get_exchange_spot_cex_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["exchange_spot_cex_all"], **kwargs)


def get_exchange_spot_dex_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["exchange_spot_dex_all"], **kwargs)


def get_open_interest_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["open_interest_all"], **kwargs)


def get_derivatives_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["derivatives_all"], **kwargs)


def get_volmex_implied_volatility_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["volmex_implied_volatility_all"], **kwargs)


def get_derivatives_all_2(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["derivatives_all_2"], **kwargs)


def get_fear_greed(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["fear_greed"], **kwargs)


def get_pi_cycle_top_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["pi_cycle_top_all"], **kwargs)


def get_rainbow_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["rainbow_all"], **kwargs)


def get_dominance_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["dominance_all"], **kwargs)


def get_top20_historical_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["top20_historical_all"], **kwargs)


def get_top100_historical_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["top100_historical_all"], **kwargs)


def get_etf_netflow_all_30d(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_netflow_all_30d"], **kwargs)


def get_etf_aum_all_30d(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_all_30d"], **kwargs)


def get_etf_aum_market_cap_ratio_all_30d(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_market_cap_ratio_all_30d"], **kwargs)


def get_etf_netflow_btc_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_netflow_btc_all"], **kwargs)


def get_etf_aum_btc_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_btc_all"], **kwargs)


def get_etf_aum_market_cap_ratio_btc_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_market_cap_ratio_btc_all"], **kwargs)


def get_etf_netflow_eth_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_netflow_eth_all"], **kwargs)


def get_etf_aum_eth_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_eth_all"], **kwargs)


def get_etf_aum_market_cap_ratio_eth_all(**kwargs: Any) -> pd.DataFrame:
    return fetch_dataframe(URLS["etf_aum_market_cap_ratio_eth_all"], **kwargs)


def fetch_all(*, timeout: float = DEFAULT_TIMEOUT) -> dict[str, pd.DataFrame]:
    """Fetch every URL from URL.txt, keyed by the function stem in URLS."""
    with httpx.Client(headers=DEFAULT_HEADERS, timeout=timeout) as client:
        return {
            name: fetch_dataframe(url, client=client, timeout=timeout)
            for name, url in URLS.items()
        }


def _get_json(
    url: str,
    *,
    client: httpx.Client | None,
    timeout: float,
) -> Json:
    if client is None:
        with httpx.Client(headers=DEFAULT_HEADERS, timeout=timeout) as new_client:
            response = new_client.get(url)
    else:
        response = client.get(url, timeout=timeout)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict):
        raise ValueError("Expected CoinMarketCap response JSON to be an object.")
    return payload


def _payload_to_dataframe(payload: Json) -> pd.DataFrame:
    data = payload.get("data", payload)
    if not isinstance(data, Mapping):
        raise ValueError("Could not locate a JSON object containing time-series data.")

    configs = _extract_configs(data)
    records = _extract_records(data)
    rows = _records_to_rows(records, configs=configs)
    if not rows:
        raise ValueError("Could not locate time-series rows in response payload.")

    frame = pd.DataFrame(rows)
    if "timestamp" not in frame.columns:
        raise ValueError("Parsed rows do not contain a timestamp column.")

    frame["timestamp"] = _parse_timestamp(frame["timestamp"])
    frame = _convert_numeric_columns(frame)
    frame = frame.sort_values("timestamp").reset_index(drop=True)
    return frame


def _extract_records(data: Mapping[str, Any]) -> Sequence[Any]:
    if isinstance(data.get("points"), list):
        return data["points"]
    if isinstance(data.get("dataList"), list):
        return data["dataList"]

    constituents = data.get("constituents")
    if isinstance(constituents, Mapping) and isinstance(constituents.get("points"), list):
        return constituents["points"]

    for value in data.values():
        if isinstance(value, Mapping):
            try:
                return _extract_records(value)
            except ValueError:
                pass
    raise ValueError("Could not find points/dataList time-series records.")


def _extract_configs(data: Mapping[str, Any]) -> list[str]:
    config_items: Any = data.get("configs")
    constituents = data.get("constituents")
    if not isinstance(config_items, list) and isinstance(constituents, Mapping):
        config_items = constituents.get("configs")

    if not isinstance(config_items, list):
        return []

    names: list[str] = []
    for index, item in enumerate(config_items):
        if isinstance(item, Mapping):
            raw_name = item.get("name") or item.get("type") or item.get("symbol")
        else:
            raw_name = None
        names.append(_safe_column_name(str(raw_name)) if raw_name else f"value_{index}")
    return names


def _records_to_rows(records: Sequence[Any], *, configs: list[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for record in records:
        if not isinstance(record, Mapping):
            continue

        parent = {
            key: value
            for key, value in record.items()
            if not _is_nested_series_field(key, value)
        }

        nested_long_field = _find_long_field(record)
        if nested_long_field is not None:
            nested_values = record[nested_long_field]
            for nested_item in nested_values:
                if isinstance(nested_item, Mapping):
                    row = dict(parent)
                    row.update(_flatten_mapping(nested_item))
                    rows.append(row)
            continue

        row = dict(parent)
        for key, value in record.items():
            if isinstance(value, list):
                row.update(_expand_list(key, value, configs=configs))
            elif isinstance(value, Mapping):
                row.update(_flatten_mapping(value, prefix=key))
        rows.append(row)
    return rows


def _find_long_field(record: Mapping[str, Any]) -> str | None:
    for key in ("details", "points"):
        value = record.get(key)
        if isinstance(value, list) and value and all(isinstance(item, Mapping) for item in value):
            return key
    return None


def _is_nested_series_field(key: str, value: Any) -> bool:
    if isinstance(value, Mapping):
        return True
    if not isinstance(value, list):
        return False
    if key in {"details", "points", "dominance", "layers"}:
        return True
    return bool(value) and all(isinstance(item, Mapping) for item in value)


def _expand_list(key: str, values: list[Any], *, configs: list[str]) -> dict[str, Any]:
    columns = configs if len(configs) == len(values) else []
    result: dict[str, Any] = {}
    for index, value in enumerate(values):
        column = columns[index] if columns else f"{key}_{index}"
        result[column] = value
    return result


def _flatten_mapping(value: Mapping[str, Any], *, prefix: str | None = None) -> dict[str, Any]:
    flattened: dict[str, Any] = {}
    for key, item in value.items():
        column = f"{prefix}_{key}" if prefix else str(key)
        if isinstance(item, Mapping):
            flattened.update(_flatten_mapping(item, prefix=column))
        elif isinstance(item, list):
            flattened.update(_expand_list(column, item, configs=[]))
        else:
            flattened[column] = item
    return flattened


def _parse_timestamp(values: pd.Series) -> pd.Series:
    numeric_values = pd.to_numeric(values, errors="coerce")
    parsed = pd.Series(pd.NaT, index=values.index, dtype="datetime64[ns, UTC]")

    numeric_mask = numeric_values.notna()
    if numeric_mask.any():
        seconds_mask = numeric_mask & (numeric_values.abs() < 10_000_000_000)
        millis_mask = numeric_mask & ~seconds_mask
        parsed.loc[seconds_mask] = pd.to_datetime(
            numeric_values.loc[seconds_mask], unit="s", utc=True
        )
        parsed.loc[millis_mask] = pd.to_datetime(
            numeric_values.loc[millis_mask], unit="ms", utc=True
        )

    text_mask = ~numeric_mask
    if text_mask.any():
        parsed.loc[text_mask] = pd.to_datetime(values.loc[text_mask], utc=True)
    return parsed


def _convert_numeric_columns(frame: pd.DataFrame) -> pd.DataFrame:
    for column in frame.columns:
        if column == "timestamp":
            continue
        converted = pd.to_numeric(frame[column], errors="coerce")
        if converted.notna().sum() == frame[column].notna().sum():
            frame[column] = converted
    return frame


def _safe_column_name(value: str) -> str:
    normalized = []
    previous_underscore = False
    for char in value.strip().lower():
        if char.isalnum():
            normalized.append(char)
            previous_underscore = False
        elif not previous_underscore:
            normalized.append("_")
            previous_underscore = True
    return "".join(normalized).strip("_") or "value"


__all__ = [
    "URLS",
    "fetch_all",
    "fetch_dataframe",
    "get_derivatives_all",
    "get_derivatives_all_2",
    "get_dominance_all",
    "get_etf_aum_all_30d",
    "get_etf_aum_btc_all",
    "get_etf_aum_eth_all",
    "get_etf_aum_market_cap_ratio_all_30d",
    "get_etf_aum_market_cap_ratio_btc_all",
    "get_etf_aum_market_cap_ratio_eth_all",
    "get_etf_netflow_all_30d",
    "get_etf_netflow_btc_all",
    "get_etf_netflow_eth_all",
    "get_exchange_spot_cex_all",
    "get_exchange_spot_dex_all",
    "get_fear_greed",
    "get_global_marketcap_24h",
    "get_global_marketcap_all",
    "get_global_spot_volume_all",
    "get_open_interest_all",
    "get_pi_cycle_top_all",
    "get_rainbow_all",
    "get_top100_historical_all",
    "get_top20_historical_all",
    "get_volmex_implied_volatility_all",
]
