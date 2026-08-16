import { useEffect, useState } from "react";

import { getProductivityData } from "../services/api";

import type { ProductivityData } from "../types/productivity";

export default function Productivity() {
  const [data, setData] = useState<ProductivityData | null>(null);

  useEffect(() => {
    getProductivityData().then(setData).catch(console.error);
  }, []);

  if (!data) {
    return (
      <div className="loading-inline">Loading productivity metrics...</div>
    );
  }

  const summary = data.summary;

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Productivity</h1>

          <p>AI versus manual investigation productivity measurement.</p>
        </div>
      </div>

      <div className="metric-grid">
        <Metric
          title="Time Saved"
          value={`${summary.average_time_saved_percent.toFixed(0)}%`}
          subtitle="Average investigation improvement"
        />

        <Metric
          title="Cost Saved"
          value={`$${summary.average_cost_saved.toFixed(0)}`}
          subtitle="Average saving per incident"
        />

        <Metric
          title="Capacity Released"
          value={`${summary.capacity_released_hours.toFixed(0)}h`}
          subtitle="Engineering capacity"
        />

        <Metric
          title="Annual ROI"
          value={`${summary.annual_roi.roi_percent.toFixed(0)}%`}
          subtitle="Projected platform ROI"
        />
      </div>

      <section className="panel">
        <h2>AI vs Manual Process</h2>

        <div className="comparison-large">
          <div>
            <span>Manual Investigation</span>
            <strong>
              {summary.average_manual_time_minutes.toFixed(1)} min
            </strong>
          </div>

          <div>
            <span>AI Investigation</span>
            <strong className="ai-value">
              {summary.average_ai_time_minutes.toFixed(1)} min
            </strong>
          </div>
        </div>
      </section>
    </div>
  );
}

function Metric({
  title,
  value,
  subtitle,
}: {
  title: string;
  value: string;
  subtitle: string;
}) {
  return (
    <div className="metric-card">
      <span>{title}</span>

      <strong>{value}</strong>

      <small>{subtitle}</small>
    </div>
  );
}
