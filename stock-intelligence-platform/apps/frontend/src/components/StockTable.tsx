import { StockScore } from "@/lib/api";
import { ScoreBadge } from "./ScoreBadge";
import { SignalBadge } from "./SignalBadge";
import { ScoreBreakdown } from "./ScoreBreakdown";

function formatPercent(value?: number | null) {
  if (value === null || value === undefined) return "N/A";
  return `${(value * 100).toFixed(1)}%`;
}

function formatChange(value?: number | null) {
  if (value === null || value === undefined) return "N/A";
  return `${value.toFixed(2)}%`;
}

function formatNumber(value?: number | null) {
  if (value === null || value === undefined) return "N/A";
  return value.toFixed(2);
}

export function StockTable({ stocks }: { stocks: StockScore[] }) {
  return (
    <div className="space-y-4">
      {stocks.map((stock) => (
        <article key={stock.ticker} className="rounded-2xl border border-slate-700 bg-slate-800/70 p-5 shadow-xl shadow-slate-950/20">
          <div className="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
            <div>
              <div className="flex flex-wrap items-center gap-3">
                <h2 className="text-2xl font-bold text-white">{stock.ticker}</h2>
                <SignalBadge signal={stock.signal} />
              </div>
              <p className="mt-1 text-slate-300">{stock.companyName}</p>
              <p className="mt-3 max-w-3xl text-sm leading-6 text-slate-400">{stock.reason}</p>
            </div>

            <div className="flex flex-wrap items-center gap-3 lg:justify-end">
              <div className="rounded-xl border border-slate-700 bg-slate-900 p-3 text-right">
                <div className="text-xs text-slate-400">Price</div>
                <div className="text-lg font-bold text-white">${stock.price.toFixed(2)}</div>
              </div>
              <ScoreBadge score={stock.score} />
            </div>
          </div>

          <div className="mt-5">
            <ScoreBreakdown
              valuationScore={stock.valuationScore}
              growthScore={stock.growthScore}
              profitabilityScore={stock.profitabilityScore}
              momentumScore={stock.momentumScore}
              riskScore={stock.riskScore}
            />
          </div>

          <div className="mt-5 grid gap-3 text-sm sm:grid-cols-2 lg:grid-cols-5">
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-slate-500">P/E Ratio</div>
              <div className="font-semibold text-slate-200">{formatNumber(stock.peRatio)}</div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-slate-500">Revenue Growth</div>
              <div className="font-semibold text-slate-200">{formatPercent(stock.revenueGrowth)}</div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-slate-500">Net Margin</div>
              <div className="font-semibold text-slate-200">{formatPercent(stock.netMargin)}</div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-slate-500">Debt / Equity</div>
              <div className="font-semibold text-slate-200">{formatNumber(stock.debtToEquity)}</div>
            </div>
            <div className="rounded-xl bg-slate-900/60 p-3">
              <div className="text-slate-500">Daily Change</div>
              <div className="font-semibold text-slate-200">{formatChange(stock.changePercent)}</div>
            </div>
          </div>
        </article>
      ))}
    </div>
  );
}
