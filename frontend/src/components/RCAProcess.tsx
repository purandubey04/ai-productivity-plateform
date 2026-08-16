import { useState } from "react";

import { runRCA } from "../services/api";

import type { RCAIncident, RCAResult } from "../types/productivity";

const defaultIncident: RCAIncident = {
  incident_id: "INC-DEMO-001",

  title: "Production API latency and database connection failures",

  description:
    "Production API requests are experiencing increased latency. " +
    "Database connection timeout errors are occurring frequently " +
    "and the application connection pool appears exhausted.",

  severity: "P2",

  service: "payment-api",
};

const steps = [
  "Incident Detection",
  "Log Collection",
  "Dependency Analysis",
  "Change Correlation",
  "Pattern Analysis",
  "Root Cause Identification",
  "RCA Validation",
  "Report Generation",
];

export default function RCAProcess() {
  const [incident, setIncident] = useState<RCAIncident>(defaultIncident);

  const [result, setResult] = useState<RCAResult | null>(null);

  const [loading, setLoading] = useState(false);

  const [error, setError] = useState<string | null>(null);

  async function handleRunRCA() {
    setLoading(true);

    setError(null);

    setResult(null);

    try {
      const response = await runRCA(incident);

      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to execute RCA.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="process-section">
      <div className="rca-header">
        <div>
          <h2>AI Production Incident RCA</h2>

          <p>
            Execute the multi-agent RCA workflow against a production incident.
          </p>
        </div>

        <div className="rca-status">
          {loading ? "RCA Running..." : result ? result.status : "Ready"}
        </div>
      </div>

      <div className="incident-form">
        <div className="form-row">
          <div className="form-field">
            <label>Incident ID</label>

            <input
              value={incident.incident_id}
              onChange={(event) =>
                setIncident({
                  ...incident,
                  incident_id: event.target.value,
                })
              }
            />
          </div>

          <div className="form-field">
            <label>Severity</label>

            <select
              value={incident.severity}
              onChange={(event) =>
                setIncident({
                  ...incident,
                  severity: event.target.value,
                })
              }
            >
              <option value="P1">P1</option>

              <option value="P2">P2</option>

              <option value="P3">P3</option>

              <option value="P4">P4</option>
            </select>
          </div>

          <div className="form-field">
            <label>Service</label>

            <input
              value={incident.service}
              onChange={(event) =>
                setIncident({
                  ...incident,
                  service: event.target.value,
                })
              }
            />
          </div>
        </div>

        <div className="form-field">
          <label>Incident Title</label>

          <input
            value={incident.title}
            onChange={(event) =>
              setIncident({
                ...incident,
                title: event.target.value,
              })
            }
          />
        </div>

        <div className="form-field">
          <label>Incident Description</label>

          <textarea
            rows={5}
            value={incident.description}
            onChange={(event) =>
              setIncident({
                ...incident,
                description: event.target.value,
              })
            }
          />
        </div>

        <button
          className="run-rca-button"
          onClick={handleRunRCA}
          disabled={loading}
        >
          {loading ? "Running AI RCA..." : "Run AI RCA"}
        </button>
      </div>

      <div className="process">
        {steps.map((step, index) => (
          <div className="process-step" key={step}>
            <span>{index + 1}</span>

            <p>{step}</p>
          </div>
        ))}
      </div>

      {error && (
        <div className="rca-error">
          <strong>RCA Execution Failed</strong>

          <p>{error}</p>
        </div>
      )}

      {result && (
        <div className="rca-result">
          <div className="result-header">
            <h3>RCA Execution Result</h3>

            <span>{result.status}</span>
          </div>

          <div className="result-summary">
            <div>
              <strong>Agents Executed</strong>

              <span>{result.agent_count}</span>
            </div>

            <div>
              <strong>Execution Status</strong>

              <span>{result.status}</span>
            </div>
          </div>

          <div className="execution-trace">
            <h3>Agent Execution Trace</h3>

            {result.execution_trace.map((trace, index) => (
              <div className="trace-row" key={`${trace.agent}-${index}`}>
                <div className="trace-agent">
                  <span>{index + 1}</span>

                  <strong>{trace.agent}</strong>
                </div>

                <div className="trace-status">{trace.status}</div>

                <div className="trace-time">
                  {trace.execution_time_seconds !== undefined
                    ? `${trace.execution_time_seconds}s`
                    : "-"}
                </div>
              </div>
            ))}
          </div>

          {Object.keys(result.final_result || {}).length > 0 && (
            <div className="final-result">
              <h3>Final RCA Result</h3>

              <pre>{JSON.stringify(result.final_result, null, 2)}</pre>
            </div>
          )}
        </div>
      )}
    </section>
  );
}
