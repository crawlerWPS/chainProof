const labels: Record<string, string> = {
  enterprise_count: "企业总数",
  application_count: "融资申请总数",
  pending_count: "待预审申请数",
  high_risk_count: "高风险申请数",
  missing_count: "材料缺失申请数",
  document_count: "材料记录数"
};

export default function SummaryCards({ data }: { data: Record<string, number> }) {
  return (
    <div className="grid grid-cols-1 gap-4 md:grid-cols-3 xl:grid-cols-6">
      {Object.entries(labels).map(([key, label]) => (
        <div className="card p-4" key={key}>
          <div className="text-sm text-slate-500">{label}</div>
          <div className="mt-3 text-3xl font-semibold text-navy">{data?.[key] ?? 0}</div>
        </div>
      ))}
    </div>
  );
}
