from pydantic import BaseModel
from typing import Optional


class StockScore(BaseModel):
    ticker: str
    companyName: str
    price: float
    score: int
    signal: str
    reason: str
    valuationScore: int
    growthScore: int
    profitabilityScore: int
    momentumScore: int
    riskScore: int
    peRatio: Optional[float] = None
    revenueGrowth: Optional[float] = None
    netMargin: Optional[float] = None
    debtToEquity: Optional[float] = None
    changePercent: Optional[float] = None
