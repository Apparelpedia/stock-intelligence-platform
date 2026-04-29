from app.models.stock import StockScore


def clamp(value: int, minimum: int = 0, maximum: int = 20) -> int:
    return max(minimum, min(maximum, value))


def score_valuation(pe_ratio: float | None) -> int:
    if pe_ratio is None or pe_ratio <= 0:
        return 8
    if pe_ratio < 12:
        return 20
    if pe_ratio < 18:
        return 17
    if pe_ratio < 25:
        return 14
    if pe_ratio < 35:
        return 10
    if pe_ratio < 50:
        return 6
    return 3


def score_growth(revenue_growth: float | None) -> int:
    if revenue_growth is None:
        return 8
    if revenue_growth >= 0.30:
        return 20
    if revenue_growth >= 0.15:
        return 17
    if revenue_growth >= 0.08:
        return 14
    if revenue_growth >= 0.03:
        return 10
    if revenue_growth >= 0:
        return 7
    return 3


def score_profitability(net_margin: float | None) -> int:
    if net_margin is None:
        return 8
    if net_margin >= 0.30:
        return 20
    if net_margin >= 0.20:
        return 17
    if net_margin >= 0.12:
        return 14
    if net_margin >= 0.06:
        return 10
    if net_margin >= 0:
        return 6
    return 2


def score_momentum(change_percent: float | None) -> int:
    if change_percent is None:
        return 8
    if change_percent >= 3:
        return 20
    if change_percent >= 1.5:
        return 17
    if change_percent >= 0.5:
        return 14
    if change_percent >= 0:
        return 11
    if change_percent >= -1:
        return 8
    if change_percent >= -3:
        return 5
    return 2


def score_risk(debt_to_equity: float | None, pe_ratio: float | None) -> int:
    score = 20

    if debt_to_equity is not None:
        if debt_to_equity > 2:
            score -= 10
        elif debt_to_equity > 1:
            score -= 6
        elif debt_to_equity > 0.6:
            score -= 3

    if pe_ratio is not None:
        if pe_ratio > 70:
            score -= 7
        elif pe_ratio > 50:
            score -= 5
        elif pe_ratio > 35:
            score -= 3

    return clamp(score)


def signal_from_score(score: int) -> str:
    if score >= 80:
        return "Buy Candidate"
    if score >= 65:
        return "Watch"
    if score >= 50:
        return "Neutral"
    return "Avoid"


def build_reason(valuation: int, growth: int, profitability: int, momentum: int, risk: int) -> str:
    strengths = []
    weaknesses = []

    if growth >= 15:
        strengths.append("strong revenue growth")
    elif growth <= 7:
        weaknesses.append("weak growth")

    if profitability >= 15:
        strengths.append("strong profitability")
    elif profitability <= 7:
        weaknesses.append("thin margins")

    if valuation >= 15:
        strengths.append("attractive valuation")
    elif valuation <= 7:
        weaknesses.append("expensive valuation")

    if momentum >= 15:
        strengths.append("positive momentum")
    elif momentum <= 7:
        weaknesses.append("weak short-term momentum")

    if risk >= 15:
        strengths.append("acceptable balance-sheet risk")
    elif risk <= 10:
        weaknesses.append("higher risk profile")

    if strengths and weaknesses:
        return f"Strengths include {', '.join(strengths)}; concerns include {', '.join(weaknesses)}."
    if strengths:
        return f"Strengths include {', '.join(strengths)}."
    if weaknesses:
        return f"Concerns include {', '.join(weaknesses)}."
    return "Mixed profile with no major standout factor in the current model."


def score_stock(raw: dict) -> StockScore:
    valuation = score_valuation(raw.get("peRatio"))
    growth = score_growth(raw.get("revenueGrowth"))
    profitability = score_profitability(raw.get("netMargin"))
    momentum = score_momentum(raw.get("changePercent"))
    risk = score_risk(raw.get("debtToEquity"), raw.get("peRatio"))

    total = valuation + growth + profitability + momentum + risk

    return StockScore(
        ticker=raw["ticker"],
        companyName=raw.get("companyName", raw["ticker"]),
        price=float(raw.get("price") or 0),
        score=total,
        signal=signal_from_score(total),
        reason=build_reason(valuation, growth, profitability, momentum, risk),
        valuationScore=valuation,
        growthScore=growth,
        profitabilityScore=profitability,
        momentumScore=momentum,
        riskScore=risk,
        peRatio=raw.get("peRatio"),
        revenueGrowth=raw.get("revenueGrowth"),
        netMargin=raw.get("netMargin"),
        debtToEquity=raw.get("debtToEquity"),
        changePercent=raw.get("changePercent"),
    )
