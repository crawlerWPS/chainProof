import { ShieldCheck } from "lucide-react";

export default function Header() {
  return (
    <header className="sticky top-0 z-10 border-b border-slate-200 bg-white/95 px-8 py-4 backdrop-blur">
      <div className="flex items-center justify-between">
        <div>
          <div className="text-sm text-slate-500">银行供应链金融业务原型系统</div>
          <h1 className="text-xl font-semibold text-slate-900">供应链关系识别与融资材料智能预审</h1>
        </div>
        <div className="flex items-center gap-2 rounded-md bg-emerald-50 px-3 py-2 text-sm text-emerald-700">
          <ShieldCheck size={18} />
          后端托管 Kimi API Key
        </div>
      </div>
    </header>
  );
}
