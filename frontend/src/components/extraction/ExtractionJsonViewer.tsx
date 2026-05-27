export default function ExtractionJsonViewer({ data }: { data: Record<string, unknown> }) {
  return <pre className="max-h-[460px] overflow-auto rounded-lg bg-slate-950 p-4 text-xs text-slate-100">{JSON.stringify(data, null, 2)}</pre>;
}
