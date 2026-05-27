import { Printer } from "lucide-react";
import { useEffect, useState } from "react";
import { applicationApi } from "../api/applicationApi";
import ReportPreview from "../components/verification/ReportPreview";
import VerificationResultTable from "../components/verification/VerificationResultTable";
import { useAppStore } from "../store/useAppStore";

export default function ReportPage() {
  const appId = useAppStore((s) => s.selectedApplicationId);
  const [report, setReport] = useState<any>();
  const load = () => applicationApi.report(appId).then(setReport);
  useEffect(() => { load(); }, [appId]);
  async function verify() {
    await applicationApi.verify(appId);
    await load();
  }
  return (
    <div className="space-y-6">
      <div className="flex gap-3">
        <button className="btn" onClick={verify}>开始核验</button>
        <button className="btn-secondary" onClick={() => window.print()}><Printer size={16} />打印/导出 HTML</button>
      </div>
      <ReportPreview report={report} />
      <VerificationResultTable results={report?.results || []} />
    </div>
  );
}
