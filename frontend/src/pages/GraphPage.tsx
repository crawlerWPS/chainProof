import { useEffect, useMemo, useState } from "react";
import { graphApi } from "../api/graphApi";
import EnterpriseDetailPanel from "../components/graph/EnterpriseDetailPanel";
import SupplyChainGraph from "../components/graph/SupplyChainGraph";
import type { GraphEdge, GraphNode, GraphResponse } from "../types/graph";

export default function GraphPage() {
  const [graph, setGraph] = useState<GraphResponse | null>(null);
  const [node, setNode] = useState<GraphNode | null>(null);
  const [edge, setEdge] = useState<GraphEdge | null>(null);
  const [role, setRole] = useState("all");
  const [risk, setRisk] = useState("all");
  const [abnormal, setAbnormal] = useState(false);

  useEffect(() => { (abnormal ? graphApi.abnormal() : graphApi.get()).then(setGraph); }, [abnormal]);
  const filtered = useMemo(() => {
    if (!graph) return null;
    const nodes = graph.nodes.filter((n) => (role === "all" || n.role === role) && (risk === "all" || n.risk_level === risk));
    const ids = new Set(nodes.map((n) => n.id));
    return { ...graph, nodes, links: graph.links.filter((l) => ids.has(l.source) && ids.has(l.target)) };
  }, [graph, role, risk]);

  return (
    <div className="grid gap-6 xl:grid-cols-[1fr_320px]">
      <div className="card p-5">
        <div className="mb-4 flex flex-wrap items-center gap-3">
          <select className="input" value={role} onChange={(e) => setRole(e.target.value)}>
            {["all", "core_company", "supplier", "dealer", "logistics", "payer", "payee"].map((v) => <option key={v} value={v}>{v}</option>)}
          </select>
          <select className="input" value={risk} onChange={(e) => setRisk(e.target.value)}>
            {["all", "low", "medium", "high"].map((v) => <option key={v} value={v}>{v}</option>)}
          </select>
          <label className="flex items-center gap-2 text-sm text-slate-600"><input type="checkbox" checked={abnormal} onChange={(e) => setAbnormal(e.target.checked)} />显示异常关系</label>
        </div>
        <SupplyChainGraph data={filtered} onNodeClick={(n) => { setNode(n); setEdge(null); }} onEdgeClick={(e) => { setEdge(e); setNode(null); }} />
      </div>
      <EnterpriseDetailPanel node={node} edge={edge} />
    </div>
  );
}
