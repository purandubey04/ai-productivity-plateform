export interface RCAIncident {
  incident_id: string;
  title: string;
  description: string;
  severity: string;
  service: string;
}

export interface RCAAgentOutput {
  agent: string;
  status: "SUCCESS" | "FAILED";
  started_at: string;
  finished_at: string;
  execution_time_seconds: number;
  output: Record<string, unknown>;
}

export interface RCAResult {
  incident: RCAIncident;
  status: "COMPLETED" | "FAILED";
  agent_count: number;
  execution_trace: RCAAgentOutput[];
  final_result: Record<string, unknown>;
}
