import { BarChart3, FileSearch, Home, Network, ScrollText, UploadCloud, WalletCards } from "lucide-react";
import { NavLink } from "react-router-dom";

const items = [
  { to: "/", label: "首页", icon: Home },
  { to: "/graph", label: "供应链图谱", icon: Network },
  { to: "/applications", label: "融资申请", icon: WalletCards },
  { to: "/upload", label: "材料上传", icon: UploadCloud },
  { to: "/extraction", label: "Kimi识别结果", icon: FileSearch },
  { to: "/report", label: "核验报告", icon: ScrollText },
  { to: "/enterprises", label: "企业库", icon: BarChart3 }
];

export default function Sidebar() {
  return (
    <aside className="fixed inset-y-0 left-0 z-20 w-64 bg-navy text-white">
      <div className="border-b border-white/10 px-6 py-5">
        <div className="text-lg font-semibold">链证通</div>
        <div className="mt-1 text-xs text-slate-300">供应链全景与材料智能核验平台</div>
      </div>
      <nav className="space-y-1 px-3 py-4">
        {items.map((item) => {
          const Icon = item.icon;
          return (
            <NavLink
              key={item.to}
              to={item.to}
              className={({ isActive }) =>
                `flex items-center gap-3 rounded-md px-3 py-2 text-sm ${isActive ? "bg-white text-navy" : "text-slate-200 hover:bg-white/10"}`
              }
            >
              <Icon size={18} />
              {item.label}
            </NavLink>
          );
        })}
      </nav>
    </aside>
  );
}
