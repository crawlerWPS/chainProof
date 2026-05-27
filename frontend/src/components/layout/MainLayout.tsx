import { Outlet } from "react-router-dom";
import Header from "./Header";
import Sidebar from "./Sidebar";

export default function MainLayout() {
  return (
    <div>
      <Sidebar />
      <main className="ml-64 min-h-screen">
        <Header />
        <div className="p-8">
          <Outlet />
        </div>
      </main>
    </div>
  );
}
