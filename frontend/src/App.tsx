import { useState } from "react";

import Sidebar from "./components/Sidebar";
import Dashboard from "./pages/Dashboard";

import "./app.css";

type Page =
  | "dashboard"
  | "incidents"
  | "rca"
  | "reports"
  | "productivity"
  | "agents"
  | "settings";

export default function App() {
  const [activePage, setActivePage] = useState<Page>("dashboard");

  return (
    <div className="app">
      <div className="app-layout">
        <Sidebar activePage={activePage} onNavigate={setActivePage} />

        <main className="main-content">
          {activePage === "dashboard" && <Dashboard />}

          {activePage === "incidents" && (
            <PlaceholderPage
              title="Incidents"
              subtitle="Production incident portfolio and investigation history."
            />
          )}

          {activePage === "rca" && (
            <PlaceholderPage
              title="RCA Analysis"
              subtitle="AI-powered root cause analysis and investigation workflow."
            />
          )}

          {activePage === "reports" && (
            <PlaceholderPage
              title="Reports"
              subtitle="Executive productivity and ROI reports."
            />
          )}

          {activePage === "productivity" && (
            <PlaceholderPage
              title="Productivity"
              subtitle="AI versus manual productivity measurement."
            />
          )}

          {activePage === "agents" && (
            <PlaceholderPage
              title="Agents"
              subtitle="AI agent execution and orchestration."
            />
          )}

          {activePage === "settings" && (
            <PlaceholderPage
              title="Settings"
              subtitle="Platform configuration and preferences."
            />
          )}
        </main>
      </div>
    </div>
  );
}

interface PlaceholderPageProps {
  title: string;
  subtitle: string;
}

function PlaceholderPage({ title, subtitle }: PlaceholderPageProps) {
  return (
    <section className="placeholder-page">
      <div className="page-heading">
        <h1>{title}</h1>
        <p>{subtitle}</p>
      </div>

      <div className="placeholder-card">
        <div className="placeholder-icon">✦</div>

        <h2>{title}</h2>

        <p>
          This module is connected to the platform navigation. The detailed
          workflow will be displayed here.
        </p>

        <span className="module-status">Module Ready</span>
      </div>
    </section>
  );
}
