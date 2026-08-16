export type WorkflowState =
  | "idle"
  | "queued"
  | "running"
  | "completed"
  | "failed";

interface WorkflowStatusProps {
  state: WorkflowState;
}

export default function WorkflowStatus({ state }: WorkflowStatusProps) {
  const labels = {
    idle: "Idle",
    queued: "Queued",
    running: "Running",
    completed: "Completed",
    failed: "Failed",
  };

  return (
    <span className={`workflow-status workflow-${state}`}>
      <span className="workflow-dot" />

      {labels[state]}
    </span>
  );
}
