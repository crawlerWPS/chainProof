import { useEffect, useState } from "react";
import { api } from "../api/client";
import RiskChart from "../components/dashboard/RiskChart";
import SummaryCards from "../components/dashboard/SummaryCards";

export default function Dashboard() {
  const [data, setData] = useState<any>({});
  useEffect(() => { api.get("/dashboard/summary").then((res) => setData(res.data)); }, []);
  return (
    <div className="space-y-6">
      <SummaryCards data={data} />
      <div className="grid gap-6 lg:grid-cols-[1fr_2fr]">
        <RiskChart highRisk={data.high_risk_count} total={data.application_count} />
        <div className="card p-5">
          <h2 className="font-semibold text-slate-900">最近核验记录</h2>
          <div className="mt-4 divide-y divide-slate-100">
            {(data.recent_records || []).map((r: any) => (
              <div className="flex items-center justify-between py-3 text-sm" key={r.id}>
                <span>{r.rule_code} {r.rule_name}</span>
                <span className={r.result === "pass" ? "text-emerald-600" : "text-orange-600"}>{r.result}</span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
