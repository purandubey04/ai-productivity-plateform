import { useEffect, useState } from "react";

import { getProductivityData } from "../services/api";

export default function Reports() {
  const [data, setData] = useState<any>(null);

  useEffect(() => {
    getProductivityData().then(setData).catch(console.error);
  }, []);

  if (!data) {
    return <div className="loading-inline">Preparing report...</div>;
  }

  const summary = data.summary;

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Reports</h1>

          <p>Enterprise AI productivity impact report.</p>
        </div>

        <button className="primary-button" onClick={() => window.print()}>
          Export Report
        </button>
      </div>

      <section className="panel report">
        <h2>Executive Productivity Report</h2>

        <p>
          The AI-powered RCA process demonstrates measurable improvement against
          the manual investigation baseline.
        </p>

        <div className="metric-grid">
          <Metric title="Incidents" value={summary.incidents_analyzed} />

          <Metric
            title="Time Improvement"
            value={`${summary.average_time_saved_percent.toFixed(0)}%`}
          />

          <Metric
            title="Cost Saved"
            value={`$${summary.average_cost_saved.toFixed(0)}`}
          />

          <Metric
            title="ROI"
            value={`${summary.annual_roi.roi_percent.toFixed(0)}%`}
          />
        </div>
      </section>
    </div>
  );
}

function Metric({ title, value }: { title: string; value: string | number }) {
  return (
    <div className="metric-card">
      <span>{title}</span>

      <strong>{value}</strong>
    </div>
  );
}
