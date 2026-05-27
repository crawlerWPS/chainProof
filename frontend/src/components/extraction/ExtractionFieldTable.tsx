import ConfidenceBadge from "./ConfidenceBadge";

export default function ExtractionFieldTable({ data, confidence }: { data: Record<string, unknown>; confidence: number }) {
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500">
          <tr><th className="px-4 py-3">字段</th><th className="px-4 py-3">值</th></tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          <tr><td className="px-4 py-3">confidence</td><td className="px-4 py-3"><ConfidenceBadge value={confidence} /></td></tr>
          {Object.entries(data).map(([key, value]) => (
            <tr key={key}><td className="px-4 py-3 font-medium">{key}</td><td className="px-4 py-3 text-slate-700">{String(value ?? "")}</td></tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
