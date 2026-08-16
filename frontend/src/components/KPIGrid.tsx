interface KPIGridProps {
  timeSaved: number;
  costSaved: number;
  capacity: number;
  roi: number;
}

export default function KPIGrid({
  timeSaved,
  costSaved,
  capacity,
  roi,
}: KPIGridProps) {
  return (
    <section className="kpi-grid">
      <div className="kpi-card cyan-card">
        <span>Time Saved</span>

        <strong>{Math.round(timeSaved)}%</strong>

        <small>Average improvement</small>
      </div>

      <div className="kpi-card pink-card">
        <span>Cost Saved</span>

        <strong>${Math.round(costSaved)}</strong>

        <small>Per incident</small>
      </div>

      <div className="kpi-card yellow-card">
        <span>Capacity Released</span>

        <strong>{Math.round(capacity)}h</strong>

        <small>Engineering capacity</small>
      </div>

      <div className="kpi-card green-card">
        <span>Annual ROI</span>

        <strong>{Math.round(roi)}%</strong>

        <small>Projected platform ROI</small>
      </div>
    </section>
  );
}
