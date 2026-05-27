import { Wand2 } from "lucide-react";
import { extractionApi } from "../../api/extractionApi";
import type { DocumentRecord } from "../../types/document";

export default function UploadedFileList({ documents, onRefresh }: { documents: DocumentRecord[]; onRefresh: () => void }) {
  async function autoExtract(id: number) {
    await extractionApi.auto(id);
    onRefresh();
  }
  return (
    <div className="card overflow-hidden">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-slate-500">
          <tr>
            {["文件名", "材料类型", "上传状态", "Kimi识别状态", "抽取方式", "预审状态", "操作"].map((h) => <th key={h} className="px-4 py-3">{h}</th>)}
          </tr>
        </thead>
        <tbody className="divide-y divide-slate-100">
          {documents.map((doc) => (
            <tr key={doc.id}>
              <td className="px-4 py-3 font-medium text-slate-800">{doc.file_name}</td>
              <td className="px-4 py-3">{doc.document_type}</td>
              <td className="px-4 py-3">{doc.upload_status}</td>
              <td className="px-4 py-3">{doc.kimi_extract_status}</td>
              <td className="px-4 py-3">{doc.extraction_method}</td>
              <td className="px-4 py-3">{doc.review_status}</td>
              <td className="px-4 py-3"><button className="btn-secondary" onClick={() => autoExtract(doc.id)}><Wand2 size={16} />Kimi 自动识别</button></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
