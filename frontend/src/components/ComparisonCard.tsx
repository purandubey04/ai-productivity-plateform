interface ComparisonCardProps {
  manualTime: number;
  aiTime: number;
  manualCost: number;
  aiCost: number;
}

export default function ComparisonCard({
  manualTime,
  aiTime,
  manualCost,
  aiCost,
}: ComparisonCardProps) {
  return (
    <section className="comparison dashboard-card">
      <div className="section-header">
        <div>
          <h2>AI vs Manual Process</h2>

          <p>Investigation efficiency comparison</p>
        </div>
      </div>

      <div className="comparison-grid">
        <div className="manual-box">
          <span className="comparison-label">Manual Process</span>

          <strong>{Math.round(manualTime)} min</strong>

          <small>Average investigation time</small>

          <div className="comparison-metric">
            <span>Cost</span>

            <strong>${Math.round(manualCost)}</strong>
          </div>
        </div>

        <div className="ai-box">
          <span className="comparison-label">AI Process</span>

          <strong>{Number(aiTime).toFixed(1)} min</strong>

          <small>Average investigation time</small>

          <div className="comparison-metric">
            <span>Cost</span>

            <strong>${Number(aiCost).toFixed(0)}</strong>
          </div>
        </div>
      </div>
    </section>
  );
}
