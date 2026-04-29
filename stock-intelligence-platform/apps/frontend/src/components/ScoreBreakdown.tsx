type ScoreBreakdownProps = {
  valuationScore: number;
  growthScore: number;
  profitabilityScore: number;
  momentumScore: number;
  riskScore: number;
};

const items = [
  ["Valuation", "valuationScore"],
  ["Growth", "growthScore"],
  ["Profitability", "profitabilityScore"],
  ["Momentum", "momentumScore"],
  ["Risk", "riskScore"],
] as const;

export function ScoreBreakdown(props: ScoreBreakdownProps) {
  return (
    <div className="grid gap-2 sm:grid-cols-5">
      {items.map(([label, key]) => (
        <div key={label} className="rounded-xl border border-slate-700 bg-slate-900/60 p-3">
          <div className="text-xs text-slate-400">{label}</div>
          <div className="mt-1 text-lg font-bold text-slate-100">{props[key]}/20</div>
        </div>
      ))}
    </div>
  );
}
