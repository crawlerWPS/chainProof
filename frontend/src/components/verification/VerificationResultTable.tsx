export default function VerificationResultTable({ results = [] }: { results: any[] }) {
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500">
          <tr>{["规则", "类别", "结果", "严重度", "说明", "建议"].map((h) => <th key={h} className="px-4 py-3">{h}</th>)}</tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {results.map((r) => (
            <tr key={r.id ?? r.rule_code}>
              <td className="px-4 py-3 font-medium">{r.rule_code} {r.rule_name}</td>
              <td className="px-4 py-3">{r.rule_category}</td>
              <td className="px-4 py-3">{r.result}</td>
              <td className="px-4 py-3">{r.severity}</td>
              <td className="px-4 py-3">{r.description}</td>
              <td className="px-4 py-3">{r.suggestion}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
