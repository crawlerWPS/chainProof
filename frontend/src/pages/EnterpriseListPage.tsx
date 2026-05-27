import { useEffect, useState } from "react";
import { enterpriseApi } from "../api/enterpriseApi";
import type { Enterprise } from "../types/enterprise";

export default function EnterpriseListPage() {
  const [items, setItems] = useState<Enterprise[]>([]);
  useEffect(() => { enterpriseApi.list().then(setItems); }, []);
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500"><tr>{["企业名称", "信用代码", "类型", "行业", "区域", "角色", "风险"].map((h) => <th className="px-4 py-3" key={h}>{h}</th>)}</tr></thead>
        <tbody className="divide-y divide-slate-100">
          {items.map((e) => <tr key={e.id}><td className="px-4 py-3 font-medium">{e.name}</td><td className="px-4 py-3">{e.credit_code}</td><td className="px-4 py-3">{e.enterprise_type}</td><td className="px-4 py-3">{e.industry}</td><td className="px-4 py-3">{e.region}</td><td className="px-4 py-3">{e.role_type}</td><td className="px-4 py-3">{e.risk_level}</td></tr>)}
        </tbody>
      </table>
    </div>
  );
}
