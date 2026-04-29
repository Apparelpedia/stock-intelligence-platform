import { StockTable } from "@/components/StockTable";
import { fetchStockScreener } from "@/lib/api";

export default async function Home() {
  let stocks = [];
  let error = "";

  try {
    stocks = await fetchStockScreener();
  } catch (err) {
    error = err instanceof Error ? err.message : "Unable to load stock data.";
  }

  return (
    <main className="min-h-screen bg-slate-950 px-4 py-8 text-slate-100 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-7xl">
        <section className="mb-8 rounded-3xl border border-slate-700 bg-gradient-to-br from-slate-900 to-slate-800 p-6 shadow-2xl shadow-slate-950/40 sm:p-8">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-sky-300">MVP Dashboard</p>
          <h1 className="mt-3 text-4xl font-bold tracking-tight text-white sm:text-5xl">Stock Intelligence Platform</h1>
          <p className="mt-4 max-w-3xl text-base leading-7 text-slate-300">
            A starter stock screener that ranks companies using valuation, growth, profitability, momentum, and risk. This is an analysis tool only — not financial advice and not an automated trading bot.
          </p>
        </section>

        {error ? (
          <div className="rounded-2xl border border-rose-500/40 bg-rose-500/10 p-5 text-rose-100">{error}</div>
        ) : (
          <StockTable stocks={stocks} />
        )}
      </div>
    </main>
  );
}
