import type { IncidentResult } from "../types/productivity";

interface Props {
  incidents: IncidentResult[];
}

function formatTime(minutes: number) {
  const hours = Math.floor(minutes / 60);

  const mins = Math.round(minutes % 60);

  return `${hours}h ${mins}m`;
}

export default function IncidentTable({ incidents }: Props) {
  return (
    <div className="table-wrapper">
      <table>
        <thead>
          <tr>
            <th>Incident ID</th>
            <th>Time</th>
            <th>Manual Time</th>
            <th>AI Time</th>
            <th>Time Saved</th>
            <th>Cost Saved</th>
            <th>Productivity</th>
          </tr>
        </thead>

        <tbody>
          {incidents.map((incident) => (
            <tr key={incident.incident_number}>
              <td>
                <strong>{incident.incident_number}</strong>
              </td>

              <td>RCA Analysis</td>

              <td>{formatTime(incident.time.manual_time_minutes)}</td>

              <td className="ai-value">
                {formatTime(incident.time.ai_time_minutes)}
              </td>

              <td className="success-value">
                {Math.round(incident.time.time_saved_percent)}%
              </td>

              <td className="success-value">
                ${Math.round(incident.cost.cost_saved)}
              </td>

              <td>
                <span className="productivity-badge">
                  {Math.round(incident.productivity_gain_percent)}%
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
