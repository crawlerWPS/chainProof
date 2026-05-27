import { useEffect, useState } from "react";
import { documentApi } from "../api/documentApi";
import { extractionApi } from "../api/extractionApi";
import ExtractionFieldTable from "../components/extraction/ExtractionFieldTable";
import ExtractionJsonViewer from "../components/extraction/ExtractionJsonViewer";
import { useAppStore } from "../store/useAppStore";
import type { DocumentRecord } from "../types/document";
import type { ExtractionResult } from "../types/extraction";

export default function ExtractionResultPage() {
  const appId = useAppStore((s) => s.selectedApplicationId);
  const [docs, setDocs] = useState<DocumentRecord[]>([]);
  const [docId, setDocId] = useState<number>();
  const [result, setResult] = useState<ExtractionResult | null>(null);
  useEffect(() => { documentApi.byApplication(appId).then((items) => { setDocs(items); setDocId(items[0]?.id); }); }, [appId]);
  useEffect(() => { if (docId) extractionApi.get(docId).then(setResult).catch(() => setResult(null)); }, [docId]);
  async function rerun() {
    if (!docId) return;
    setResult(await extractionApi.auto(docId));
  }
  return (
    <div className="grid gap-6 xl:grid-cols-[320px_1fr]">
      <div className="card p-5">
        <h3 className="font-semibold">材料列表</h3>
        <div className="mt-4 space-y-2">
          {docs.map((d) => <button key={d.id} className={`w-full rounded-md px-3 py-2 text-left text-sm ${docId === d.id ? "bg-bank text-white" : "bg-slate-50"}`} onClick={() => setDocId(d.id)}>{d.file_name}</button>)}
        </div>
        <button className="btn mt-4 w-full justify-center" onClick={rerun}>重新识别</button>
      </div>
      <div className="space-y-6">
        <div className="card p-5">
          <div className="text-sm text-slate-500">文件预览</div>
          <div className="mt-3 rounded-lg bg-slate-50 p-6 text-sm text-slate-600">原型中展示文件元数据和 Kimi 抽取结果；真实文件预览可在后续接入 PDF/image viewer。</div>
        </div>
        {result && (
          <>
            <div className="card p-5"><div className="text-sm text-slate-500">Kimi 判断材料类型</div><div className="mt-2 text-lg font-semibold">{result.document_type}</div></div>
            <ExtractionFieldTable data={result.raw_json} confidence={result.confidence} />
            <div className="grid gap-4 md:grid-cols-2">
              <div className="card p-5"><h3 className="font-semibold">缺失字段</h3><p className="mt-2 text-sm">{result.missing_fields.join("、") || "无"}</p></div>
              <div className="card p-5"><h3 className="font-semibold">不确定字段</h3><p className="mt-2 text-sm">{result.uncertain_fields.join("、") || "无"}</p></div>
            </div>
            <ExtractionJsonViewer data={result.raw_json} />
          </>
        )}
      </div>
    </div>
  );
}
