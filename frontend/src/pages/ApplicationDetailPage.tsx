import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { applicationApi } from "../api/applicationApi";
import { documentApi } from "../api/documentApi";
import FieldComparisonTable from "../components/verification/FieldComparisonTable";
import ReportPreview from "../components/verification/ReportPreview";
import VerificationResultTable from "../components/verification/VerificationResultTable";
import type { DocumentRecord } from "../types/document";

export default function ApplicationDetailPage() {
  const id = Number(useParams().id);
  const [app, setApp] = useState<any>();
  const [docs, setDocs] = useState<DocumentRecord[]>([]);
  const [report, setReport] = useState<any>();
  useEffect(() => {
    applicationApi.get(id).then(setApp);
    documentApi.byApplication(id).then(setDocs);
    applicationApi.report(id).then(setReport).catch(() => null);
  }, [id]);
  if (!app) return null;
  return (
    <div className="space-y-6">
      <div className="card p-5">
        <h2 className="text-lg font-semibold text-navy">{app.application_no}</h2>
        <div className="mt-4 grid gap-4 md:grid-cols-4 text-sm">
          <Info label="申请企业" value={app.applicant_name} />
          <Info label="核心企业" value={app.core_enterprise_name} />
          <Info label="融资类型" value={app.financing_type} />
          <Info label="申请金额" value={app.amount.toLocaleString()} />
        </div>
      </div>
      <div className="card p-5">
        <h3 className="font-semibold">已上传材料</h3>
        <div className="mt-3 flex flex-wrap gap-2">{docs.map((d) => <span className="badge bg-slate-100 text-slate-700" key={d.id}>{d.document_type} / {d.file_name}</span>)}</div>
      </div>
      <FieldComparisonTable />
      <VerificationResultTable results={report?.results || []} />
      <ReportPreview report={report} />
    </div>
  );
}

function Info({ label, value }: { label: string; value: string }) {
  return <div><div className="text-slate-500">{label}</div><div className="mt-1 font-medium text-slate-900">{value}</div></div>;
}
