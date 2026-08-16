export interface IncidentTime {
  manual_time_minutes: number;
  ai_time_minutes: number;
  time_saved_minutes: number;
  time_saved_percent: number;
}

export interface IncidentCost {
  manual_cost: number;
  ai_cost: number;
  cost_saved: number;
  cost_saved_percent: number;
}

export interface IncidentResource {
  manual_headcount: number;
  ai_headcount: number;
  headcount_reduction: number;
  headcount_reduction_percent: number;
}

export interface IncidentQuality {
  manual_false_leads: number;
  ai_false_leads: number;
  false_leads_reduced: number;

  manual_confidence: number;
  ai_confidence: number;
  confidence_improvement: number;
}

export interface IncidentResult {
  incident_number: string;

  time: IncidentTime;

  cost: IncidentCost;

  resource: IncidentResource;

  quality: IncidentQuality;

  manual_steps: number;
  ai_steps: number;

  capacity_released_hours: number;

  productivity_gain_percent: number;
}

export interface AnnualROI {
  annual_manual_cost: number;
  annual_ai_operational_cost: number;
  annual_platform_cost: number;
  implementation_cost: number;
  total_ai_cost: number;
  annual_savings: number;
  roi_percent: number;
}

export interface ProductivitySummary {
  incidents_analyzed: number;

  average_manual_time_minutes: number;
  average_ai_time_minutes: number;

  average_time_saved_minutes: number;
  average_time_saved_percent: number;

  average_manual_cost: number;
  average_ai_cost: number;

  average_cost_saved: number;
  average_cost_saved_percent: number;

  capacity_released_hours: number;

  annual_roi: AnnualROI;
}

export interface ProductivityData {
  incidents: IncidentResult[];
  summary: ProductivitySummary;
}
