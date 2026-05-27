import { Route, Routes } from "react-router-dom";
import MainLayout from "./components/layout/MainLayout";
import ApplicationDetailPage from "./pages/ApplicationDetailPage";
import ApplicationListPage from "./pages/ApplicationListPage";
import Dashboard from "./pages/Dashboard";
import EnterpriseListPage from "./pages/EnterpriseListPage";
import ExtractionResultPage from "./pages/ExtractionResultPage";
import GraphPage from "./pages/GraphPage";
import ReportPage from "./pages/ReportPage";
import UploadPage from "./pages/UploadPage";

export default function App() {
  return (
    <Routes>
      <Route element={<MainLayout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/graph" element={<GraphPage />} />
        <Route path="/applications" element={<ApplicationListPage />} />
        <Route path="/applications/:id" element={<ApplicationDetailPage />} />
        <Route path="/upload" element={<UploadPage />} />
        <Route path="/extraction" element={<ExtractionResultPage />} />
        <Route path="/report" element={<ReportPage />} />
        <Route path="/enterprises" element={<EnterpriseListPage />} />
      </Route>
    </Routes>
  );
}
