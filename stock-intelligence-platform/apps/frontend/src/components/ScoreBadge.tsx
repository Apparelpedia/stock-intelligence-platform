type ScoreBadgeProps = {
  score: number;
};

export function ScoreBadge({ score }: ScoreBadgeProps) {
  const label = score >= 80 ? "Excellent" : score >= 65 ? "Good" : score >= 50 ? "Mixed" : "Weak";

  return (
    <div className="inline-flex min-w-20 items-center justify-center rounded-full border border-slate-600 bg-slate-800 px-3 py-1 text-sm font-semibold text-slate-100">
      {score} <span className="ml-1 text-xs font-normal text-slate-400">{label}</span>
    </div>
  );
}
