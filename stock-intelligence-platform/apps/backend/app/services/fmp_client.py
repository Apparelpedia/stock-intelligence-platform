import asyncio
from typing import Iterable

import httpx

from app.config import settings
from app.services.mock_data import MOCK_STOCKS

BASE_URL = "https://financialmodelingprep.com/api/v3"
STARTER_TICKERS = [
    "AAPL",
    "MSFT",
    "NVDA",
    "GOOGL",
    "AMZN",
    "META",
    "TSLA",
    "SHOP.TO",
    "RY.TO",
    "TD.TO",
]


async def _get_json(client: httpx.AsyncClient, path: str, params: dict) -> list | dict:
    response = await client.get(f"{BASE_URL}{path}", params=params, timeout=15)
    response.raise_for_status()
    return response.json()


async def fetch_stock_from_fmp(client: httpx.AsyncClient, ticker: str) -> dict | None:
    api_key = settings.fmp_api_key
    params = {"apikey": api_key}

    try:
        quote_data, profile_data, ratios_data, growth_data = await asyncio.gather(
            _get_json(client, f"/quote/{ticker}", params),
            _get_json(client, f"/profile/{ticker}", params),
            _get_json(client, f"/ratios-ttm/{ticker}", params),
            _get_json(client, f"/financial-growth/{ticker}", {**params, "limit": 1}),
        )
    except Exception:
        return None

    quote = quote_data[0] if isinstance(quote_data, list) and quote_data else {}
    profile = profile_data[0] if isinstance(profile_data, list) and profile_data else {}
    ratios = ratios_data[0] if isinstance(ratios_data, list) and ratios_data else {}
    growth = growth_data[0] if isinstance(growth_data, list) and growth_data else {}

    if not quote:
        return None

    return {
        "ticker": ticker,
        "companyName": profile.get("companyName") or quote.get("name") or ticker,
        "price": quote.get("price") or 0,
        "peRatio": ratios.get("priceEarningsRatioTTM") or quote.get("pe"),
        "revenueGrowth": growth.get("revenueGrowth"),
        "netMargin": ratios.get("netProfitMarginTTM"),
        "debtToEquity": ratios.get("debtEquityRatioTTM"),
        "changePercent": quote.get("changesPercentage"),
    }


async def get_screener_data(tickers: Iterable[str] | None = None) -> list[dict]:
    tickers = list(tickers or STARTER_TICKERS)

    if not settings.fmp_api_key:
        return MOCK_STOCKS

    async with httpx.AsyncClient() as client:
        results = await asyncio.gather(*(fetch_stock_from_fmp(client, ticker) for ticker in tickers))

    valid_results = [item for item in results if item]
    return valid_results or MOCK_STOCKS
