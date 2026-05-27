export default function ConfidenceBadge({ value }: { value: number }) {
  const color = value >= 0.85 ? "bg-emerald-50 text-emerald-700" : value >= 0.75 ? "bg-orange-50 text-orange-700" : "bg-red-50 text-red-700";
  return <span className={`badge ${color}`}>{Math.round(value * 100)}%</span>;
}
