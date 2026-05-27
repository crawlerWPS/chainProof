import { UploadCloud } from "lucide-react";
import { useCallback, useState } from "react";
import { useDropzone } from "react-dropzone";
import { documentApi } from "../../api/documentApi";
import type { DocumentRecord } from "../../types/document";

const docTypes = ["unknown", "contract", "invoice", "order", "logistics", "acceptance", "payment_confirmation", "business_license", "bank_statement", "other"];

export default function DocumentUploader({ applicationId, onUploaded }: { applicationId: number; onUploaded: (docs: DocumentRecord[]) => void }) {
  const [files, setFiles] = useState<File[]>([]);
  const [documentType, setDocumentType] = useState("unknown");
  const [loading, setLoading] = useState(false);
  const onDrop = useCallback((accepted: File[]) => setFiles((prev) => [...prev, ...accepted]), []);
  const { getRootProps, getInputProps, isDragActive } = useDropzone({ onDrop });

  async function submit() {
    if (!files.length) return;
    setLoading(true);
    const docs = await documentApi.upload(applicationId, files, documentType);
    setLoading(false);
    setFiles([]);
    onUploaded(docs);
  }

  return (
    <div className="card p-5">
      <div {...getRootProps()} className={`flex cursor-pointer flex-col items-center rounded-lg border border-dashed p-8 ${isDragActive ? "border-bank bg-blue-50" : "border-slate-300 bg-slate-50"}`}>
        <input {...getInputProps()} />
        <UploadCloud className="text-bank" />
        <div className="mt-3 text-sm font-medium">拖拽或点击上传多个材料文件</div>
      </div>
      <div className="mt-4 flex flex-wrap items-center gap-3">
        <select className="input" value={documentType} onChange={(e) => setDocumentType(e.target.value)}>
          {docTypes.map((type) => <option key={type}>{type}</option>)}
        </select>
        <button className="btn" onClick={submit} disabled={loading || !files.length}>{loading ? "上传中" : "上传材料"}</button>
        <span className="text-sm text-slate-500">已选择 {files.length} 个文件</span>
      </div>
    </div>
  );
}
