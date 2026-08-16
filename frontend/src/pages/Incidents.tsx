import { useEffect, useState } from "react";

import { getProductivityData } from "../services/api";

import type { IncidentResult } from "../types/productivity";

export default function Incidents() {
  const [incidents, setIncidents] = useState<IncidentResult[]>([]);

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getProductivityData()
      .then((data) => {
        setIncidents(data.incidents);
      })
      .catch(console.error)
      .finally(() => {
        setLoading(false);
      });
  }, []);

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>Incidents</h1>

          <p>Production incidents analyzed by the AI productivity platform.</p>
        </div>
      </div>

      <section className="panel">
        <div className="panel-header">
          <div>
            <h2>All Incidents</h2>

            <p>Synthetic production incident portfolio</p>
          </div>

          <span className="count-badge">{incidents.length} Incidents</span>
        </div>

        {loading ? (
          <div className="loading-inline">Loading incidents...</div>
        ) : (
          <div className="incident-list">
            {incidents.map((incident) => (
              <div className="incident-row" key={incident.incident_number}>
                <div>
                  <strong>{incident.incident_number}</strong>

                  <span>RCA Analysis</span>
                </div>

                <div>
                  <strong>
                    {incident.time.manual_time_minutes.toFixed(0)} min
                  </strong>

                  <span>Manual</span>
                </div>

                <div className="ai-value">
                  <strong>
                    {incident.time.ai_time_minutes.toFixed(1)} min
                  </strong>

                  <span>AI</span>
                </div>

                <div className="saved-value">
                  <strong>
                    {incident.time.time_saved_percent.toFixed(0)}%
                  </strong>

                  <span>Time Saved</span>
                </div>

                <div className="saved-value">
                  <strong>${incident.cost.cost_saved.toFixed(0)}</strong>

                  <span>Cost Saved</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </section>
    </div>
  );
}
