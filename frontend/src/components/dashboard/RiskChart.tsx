import { AlertTriangle } from "lucide-react";

export default function RiskChart({ highRisk = 0, total = 0 }: { highRisk?: number; total?: number }) {
  const ratio = total ? Math.round((highRisk / total) * 100) : 0;
  return (
    <div className="card p-5">
      <div className="flex items-center gap-2 text-sm font-medium text-slate-700">
        <AlertTriangle size={18} className="text-orange-500" />
        风险申请占比
      </div>
      <div className="mt-5 h-3 overflow-hidden rounded-full bg-slate-100">
        <div className="h-full bg-orange-500" style={{ width: `${ratio}%` }} />
      </div>
      <div className="mt-3 text-sm text-slate-500">高风险 {highRisk} / 总申请 {total}，占比 {ratio}%</div>
    </div>
  );
}
