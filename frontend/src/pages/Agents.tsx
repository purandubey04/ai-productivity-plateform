import { useState } from "react";

import WorkflowStatus, {
  type WorkflowState,
} from "../components/WorkflowStatus";

const agents = [
  "Incident Detection Agent",
  "Log Collection Agent",
  "Dependency Analysis Agent",
  "Change Correlation Agent",
  "Pattern Analysis Agent",
  "Root Cause Agent",
  "RCA Validation Agent",
  "Report Generation Agent",
];

export default function Agents() {
  const [running, setRunning] = useState(false);

  const [statuses, setStatuses] = useState<Record<string, WorkflowState>>({});

  async function runAgents() {
    if (running) {
      return;
    }

    setRunning(true);

    for (const agent of agents) {
      setStatuses((previous) => ({
        ...previous,
        [agent]: "running",
      }));

      await delay(700);

      setStatuses((previous) => ({
        ...previous,
        [agent]: "completed",
      }));
    }

    setRunning(false);
  }

  return (
    <div className="page">
      <div className="page-header">
        <div>
          <h1>AI Agents</h1>

          <p>Multi-agent production RCA execution pipeline.</p>
        </div>

        <button
          className="primary-button"
          disabled={running}
          onClick={runAgents}
        >
          {running ? "Agents Running..." : "Run Agent Pipeline"}
        </button>
      </div>

      <section className="panel">
        <div className="agent-list">
          {agents.map((agent, index) => (
            <div className="agent-row" key={agent}>
              <div className="agent-number">{index + 1}</div>

              <div className="agent-info">
                <strong>{agent}</strong>

                <span>Production RCA workflow</span>
              </div>

              <WorkflowStatus state={statuses[agent] ?? "idle"} />
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}

function delay(ms: number) {
  return new Promise<void>((resolve) => {
    setTimeout(resolve, ms);
  });
}
