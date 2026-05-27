export default function ReportPreview({ report }: { report: any }) {
  if (!report) return <div className="card p-5 text-sm text-slate-500">暂无报告，请先运行核验。</div>;
  return (
    <div className="card p-6" id="report-print">
      <div className="flex items-start justify-between">
        <div>
          <h2 className="text-xl font-semibold text-navy">链证通核验报告</h2>
          <p className="mt-1 text-sm text-slate-500">{report.applicant_name} / {report.core_enterprise_name}</p>
        </div>
        <span className={`badge ${report.risk_level === "high" ? "bg-red-50 text-red-700" : "bg-emerald-50 text-emerald-700"}`}>{report.risk_level}</span>
      </div>
      <div className="mt-6 grid gap-4 md:grid-cols-2">
        <Info label="核验结论" value={report.conclusion} />
        <Info label="材料完整性" value={report.material_integrity} />
        <Info label="客户经理处理建议" value={report.manager_advice} />
        <Info label="补正清单" value={(report.supplements || []).join("；") || "无"} />
      </div>
      <div className="mt-5">
        <h3 className="font-semibold">异常提示</h3>
        <ul className="mt-2 list-disc pl-5 text-sm text-slate-700">
          {(report.exceptions || []).map((item: string) => <li key={item}>{item}</li>)}
        </ul>
      </div>
    </div>
  );
}

function Info({ label, value }: { label: string; value: string }) {
  return <div className="rounded-md bg-slate-50 p-4"><div className="text-sm text-slate-500">{label}</div><div className="mt-2 font-medium text-slate-900">{value}</div></div>;
}
