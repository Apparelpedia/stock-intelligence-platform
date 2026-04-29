from fastapi import APIRouter, Query

from app.models.stock import StockScore
from app.services.fmp_client import STARTER_TICKERS, get_screener_data
from app.services.scoring import score_stock

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.get("/screener", response_model=list[StockScore])
async def get_stock_screener(tickers: str | None = Query(default=None)):
    """
    Returns scored stocks for the dashboard.

    Optional query parameter:
    /stocks/screener?tickers=AAPL,MSFT,NVDA
    """
    ticker_list = [ticker.strip().upper() for ticker in tickers.split(",")] if tickers else STARTER_TICKERS
    raw_stocks = await get_screener_data(ticker_list)
    scored = [score_stock(stock) for stock in raw_stocks]
    return sorted(scored, key=lambda item: item.score, reverse=True)
