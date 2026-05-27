import * as echarts from "echarts";
import { useEffect, useRef } from "react";
import type { GraphEdge, GraphNode, GraphResponse } from "../../types/graph";

const colors: Record<string, string> = {
  core_company: "#123C69",
  supplier: "#2E86AB",
  dealer: "#1B998B",
  logistics: "#6C63FF",
  payer: "#F59E0B",
  payee: "#14B8A6"
};

export default function SupplyChainGraph({
  data,
  onNodeClick,
  onEdgeClick
}: {
  data: GraphResponse | null;
  onNodeClick: (node: GraphNode) => void;
  onEdgeClick: (edge: GraphEdge) => void;
}) {
  const ref = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!ref.current || !data) return;
    const chart = echarts.init(ref.current);
    chart.setOption({
      tooltip: { trigger: "item" },
      legend: [{ top: 0, data: data.categories.map((c) => c.name) }],
      series: [
        {
          type: "graph",
          layout: "force",
          roam: true,
          draggable: true,
          categories: data.categories,
          force: { repulsion: 180, edgeLength: [70, 190] },
          edgeSymbol: ["none", "arrow"],
          label: { show: true, formatter: "{b}", fontSize: 11 },
          lineStyle: { color: "source", curveness: 0.12 },
          data: data.nodes.map((n) => ({ ...n, itemStyle: { color: n.risk_level === "high" ? "#DC2626" : colors[n.role] || "#64748B" } })),
          links: data.links.map((l) => ({
            ...l,
            lineStyle: { width: Math.max(1, Math.min(8, l.amount / 1000000)), color: l.is_abnormal ? "#EA580C" : "#94A3B8" }
          }))
        }
      ]
    });
    chart.on("click", (params) => {
      if (params.dataType === "node") onNodeClick(params.data as GraphNode);
      if (params.dataType === "edge") onEdgeClick(params.data as GraphEdge);
    });
    const resize = () => chart.resize();
    window.addEventListener("resize", resize);
    return () => {
      window.removeEventListener("resize", resize);
      chart.dispose();
    };
  }, [data, onNodeClick, onEdgeClick]);

  return <div ref={ref} className="h-[640px] w-full" />;
}
