import type { GraphEdge, GraphNode } from "../../types/graph";

export default function EnterpriseDetailPanel({ node, edge }: { node?: GraphNode | null; edge?: GraphEdge | null }) {
  if (!node && !edge) {
    return <div className="card p-5 text-sm text-slate-500">点击图谱节点或关系线查看详情。</div>;
  }
  if (edge) {
    return (
      <div className="card p-5">
        <h3 className="font-semibold text-slate-900">交易关系详情</h3>
        <dl className="mt-4 space-y-3 text-sm">
          <Row label="关系类型" value={edge.relation_type} />
          <Row label="交易金额" value={`${edge.amount.toLocaleString()} 元`} />
          <Row label="异常关系" value={edge.is_abnormal ? edge.abnormal_reason || "是" : "否"} danger={edge.is_abnormal} />
        </dl>
      </div>
    );
  }
  return (
    <div className="card p-5">
      <h3 className="font-semibold text-slate-900">企业详情</h3>
      <dl className="mt-4 space-y-3 text-sm">
        <Row label="企业名称" value={node!.name} />
        <Row label="企业角色" value={node!.role} />
        <Row label="风险等级" value={node!.risk_level} danger={node!.risk_level === "high"} />
        <Row label="关联金额" value={`${node!.amount.toLocaleString()} 元`} />
      </dl>
    </div>
  );
}

function Row({ label, value, danger = false }: { label: string; value: string; danger?: boolean }) {
  return (
    <div className="flex justify-between gap-4">
      <dt className="text-slate-500">{label}</dt>
      <dd className={danger ? "font-medium text-red-600" : "font-medium text-slate-900"}>{value}</dd>
    </div>
  );
}
