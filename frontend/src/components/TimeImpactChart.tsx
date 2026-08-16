interface Props {
  manual: number;
  ai: number;
}

export default function TimeImpactChart({ manual, ai }: Props) {
  const saved = Math.max(0, manual - ai);

  return (
    <section className="dashboard-card impact-card">
      <div className="card-header">
        <div>
          <h2>Time Saved (Hours)</h2>

          <p>AI vs manual process</p>
        </div>
      </div>

      <div className="impact-content">
        <div className="donut">
          <div className="donut-inner">
            <strong>{Math.round(saved)}</strong>

            <span>Saved</span>
          </div>
        </div>

        <div className="impact-values">
          <div className="impact-number">
            <strong>{Math.round(saved)}</strong>

            <span>Saved</span>
          </div>

          <div className="impact-number">
            <strong>{Math.round(manual)}</strong>

            <span>Manual</span>
          </div>

          <p>
            AI automation reduces investigation effort and releases engineering
            capacity.
          </p>
        </div>
      </div>
    </section>
  );
}
