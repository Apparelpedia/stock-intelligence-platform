export type StockScore = {
  ticker: string;
  companyName: string;
  price: number;
  score: number;
  signal: "Buy Candidate" | "Watch" | "Neutral" | "Avoid" | string;
  reason: string;
  valuationScore: number;
  growthScore: number;
  profitabilityScore: number;
  momentumScore: number;
  riskScore: number;
  peRatio?: number | null;
  revenueGrowth?: number | null;
  netMargin?: number | null;
  debtToEquity?: number | null;
  changePercent?: number | null;
};

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export async function fetchStockScreener(): Promise<StockScore[]> {
  const response = await fetch(`${API_URL}/stocks/screener`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error("Unable to load stock screener data.");
  }

  return response.json();
}
