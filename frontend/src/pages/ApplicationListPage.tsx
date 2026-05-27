import { Eye, FileUp, PlayCircle, ScrollText, Wand2 } from "lucide-react";
import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { applicationApi } from "../api/applicationApi";
import type { FinancingApplication } from "../types/application";
import { useAppStore } from "../store/useAppStore";

export default function ApplicationListPage() {
  const [apps, setApps] = useState<FinancingApplication[]>([]);
  const setSelected = useAppStore((s) => s.setSelectedApplicationId);
  useEffect(() => { applicationApi.list().then(setApps); }, []);
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500">
          <tr>{["申请编号", "申请企业", "核心企业", "融资类型", "申请金额", "状态", "风险", "创建时间", "操作"].map((h) => <th key={h} className="px-4 py-3">{h}</th>)}</tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {apps.map((app) => (
            <tr key={app.id}>
              <td className="px-4 py-3 font-medium">{app.application_no}</td>
              <td className="px-4 py-3">{app.applicant_name}</td>
              <td className="px-4 py-3">{app.core_enterprise_name}</td>
              <td className="px-4 py-3">{app.financing_type}</td>
              <td className="px-4 py-3">{app.amount.toLocaleString()}</td>
              <td className="px-4 py-3">{app.status}</td>
              <td className="px-4 py-3">{app.risk_score}</td>
              <td className="px-4 py-3">{new Date(app.created_at).toLocaleDateString()}</td>
              <td className="px-4 py-3">
                <div className="flex flex-wrap gap-2">
                  <Link className="btn-secondary" to={`/applications/${app.id}`} onClick={() => setSelected(app.id)}><Eye size={15} />详情</Link>
                  <Link className="btn-secondary" to="/upload" onClick={() => setSelected(app.id)}><FileUp size={15} />上传</Link>
                  <Link className="btn-secondary" to="/extraction" onClick={() => setSelected(app.id)}><Wand2 size={15} />识别</Link>
                  <button className="btn-secondary" onClick={() => applicationApi.verify(app.id).then(() => applicationApi.list().then(setApps))}><PlayCircle size={15} />核验</button>
                  <Link className="btn-secondary" to="/report" onClick={() => setSelected(app.id)}><ScrollText size={15} />报告</Link>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
