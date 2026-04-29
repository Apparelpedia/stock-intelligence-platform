type SignalBadgeProps = {
  signal: string;
};

export function SignalBadge({ signal }: SignalBadgeProps) {
  const classes =
    signal === "Buy Candidate"
      ? "border-emerald-500/50 bg-emerald-500/10 text-emerald-200"
      : signal === "Watch"
        ? "border-sky-500/50 bg-sky-500/10 text-sky-200"
        : signal === "Neutral"
          ? "border-amber-500/50 bg-amber-500/10 text-amber-200"
          : "border-rose-500/50 bg-rose-500/10 text-rose-200";

  return <span className={`rounded-full border px-3 py-1 text-xs font-semibold ${classes}`}>{signal}</span>;
}
