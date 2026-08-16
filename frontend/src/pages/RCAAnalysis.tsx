import { useEffect, useState } from "react";

import {
  analyzeRCA,
  getProductivityData,
  type RCAResponse,
} from "../services/api";

import type { IncidentResult } from "../types/productivity";

import WorkflowStatus, {
  type WorkflowState,
} from "../components/WorkflowStatus";

export default function RCAAnalysis() {
  const [incidents, setIncidents] = useState<IncidentResult[]>([]);

  const [selected, setSelected] = useState<IncidentResult | null>(null);

  const [state, setState] = useState<WorkflowState>("idle");

  const [result, setResult] = useState<RCAResponse | null>(null);

  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    getProductivityData()
      .then((data) => {
        setIncidents(data.incidents);

        if (data.incidents.length > 0) {
          setSelected(data.incidents[0]);
        }
      })
      .catch((err) => {
        setError(err.message);
      });
  }, []);

  async function runRCA() {
    if (!selected) {
      return;
    }

    setState("running");
    setError(null);
    setResult(null);

    try {
      const response = await analyzeRCA({
        incident_id: selected.incident_number,

        title: `Production incident ${selected.incident_number}`,

        description:
          "Synthetic production incident requiring root cause analysis.",

        severity: "P2",

        service: "Production Platform",
      });

      setResult(response);

      setState(response.status === "FAILED" ? "failed" : "completed");
    } catch (err) {
      setState("failed");

      setError(err instanceof Error ? err.message : "RCA execution failed");
    }
  }

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>RCA Analysis</h1>

          <p>AI-powered production root cause investigation.</p>
        </div>

        <WorkflowStatus state={state} />
      </div>

      <section className="panel">
        <div className="form-field">
          <label>Select Incident</label>

          <select
            value={selected?.incident_number ?? ""}
            onChange={(event) => {
              const incident = incidents.find(
                (item) => item.incident_number === event.target.value,
              );

              setSelected(incident ?? null);

              setResult(null);
              setError(null);
              setState("idle");
            }}
          >
            {incidents.map((incident) => (
              <option
                key={incident.incident_number}
                value={incident.incident_number}
              >
                {incident.incident_number}
              </option>
            ))}
          </select>
        </div>

        <button
          className="primary-button"
          disabled={!selected || state === "running"}
          onClick={runRCA}
        >
          {state === "running" ? "RCA Running..." : "Run RCA Analysis"}
        </button>
      </section>

      {error && (
        <section className="panel error-panel">
          <h3>RCA Execution Failed</h3>

          <pre>{error}</pre>
        </section>
      )}

      {result && (
        <section className="panel">
          <div className="panel-header">
            <div>
              <h2>Execution Result</h2>

              <p>Agent execution trace</p>
            </div>

            <WorkflowStatus state={state} />
          </div>

          <div className="trace-list">
            {result.execution_trace?.map((trace, index) => (
              <div className="trace-row" key={`${trace.agent}-${index}`}>
                <div>
                  <strong>{trace.agent}</strong>

                  <span>AI Agent</span>
                </div>

                <WorkflowStatus
                  state={
                    trace.status.toLowerCase() === "completed"
                      ? "completed"
                      : trace.status.toLowerCase() === "failed"
                        ? "failed"
                        : "running"
                  }
                />

                <span>
                  {trace.execution_time_seconds
                    ? `${trace.execution_time_seconds.toFixed(2)}s`
                    : "-"}
                </span>
              </div>
            ))}
          </div>

          {result.final_result && (
            <div className="result-box">
              <h3>Final RCA Result</h3>

              <pre>{JSON.stringify(result.final_result, null, 2)}</pre>
            </div>
          )}
        </section>
      )}
    </div>
  );
}
