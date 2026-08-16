import { Routes, Route } from "react-router-dom";

import AppLayout from "../components/AppLayout";

import Dashboard from "../pages/Dashboard";
import Incidents from "../pages/Incidents";
import RCAAnalysis from "../pages/RCAAnalysis";
import Reports from "../pages/Reports";
import Productivity from "../pages/Productivity";
import Agents from "../pages/Agents";
import Settings from "../pages/Settings";

export default function AppRouter() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/dashboard" element={<Dashboard />} />

        <Route path="/incidents" element={<Incidents />} />

        <Route path="/rca" element={<RCAAnalysis />} />

        <Route path="/reports" element={<Reports />} />

        <Route path="/productivity" element={<Productivity />} />

        <Route path="/agents" element={<Agents />} />

        <Route path="/settings" element={<Settings />} />
      </Route>
    </Routes>
  );
}
