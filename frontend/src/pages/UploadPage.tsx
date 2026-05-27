import { useEffect, useState } from "react";
import { applicationApi } from "../api/applicationApi";
import { documentApi } from "../api/documentApi";
import DocumentUploader from "../components/upload/DocumentUploader";
import UploadedFileList from "../components/upload/UploadedFileList";
import { useAppStore } from "../store/useAppStore";
import type { FinancingApplication } from "../types/application";
import type { DocumentRecord } from "../types/document";

export default function UploadPage() {
  const { selectedApplicationId, setSelectedApplicationId } = useAppStore();
  const [apps, setApps] = useState<FinancingApplication[]>([]);
  const [docs, setDocs] = useState<DocumentRecord[]>([]);
  const loadDocs = () => documentApi.byApplication(selectedApplicationId).then(setDocs);
  useEffect(() => { applicationApi.list().then(setApps); }, []);
  useEffect(() => { loadDocs(); }, [selectedApplicationId]);
  return (
    <div className="space-y-6">
      <div className="card p-5">
        <label className="text-sm text-slate-500">选择融资申请</label>
        <select className="input mt-2 block w-full max-w-xl" value={selectedApplicationId} onChange={(e) => setSelectedApplicationId(Number(e.target.value))}>
          {apps.map((app) => <option key={app.id} value={app.id}>{app.application_no} / {app.applicant_name}</option>)}
        </select>
      </div>
      <DocumentUploader applicationId={selectedApplicationId} onUploaded={loadDocs} />
      <UploadedFileList documents={docs} onRefresh={loadDocs} />
    </div>
  );
}
