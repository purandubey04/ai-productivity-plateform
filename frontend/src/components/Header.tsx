export default function Header() {
  return (
    <header className="dashboard-header">
      <div>
        <h1>Dashboard</h1>

        <p>Real-time overview of AI-powered productivity and RCA analytics</p>
      </div>

      <div className="header-actions">
        <button type="button" className="header-button">
          ▣<span>May 12 - Jun 12, 2026</span>
          <span>⌄</span>
        </button>

        <button type="button" className="header-button">
          ⇩<span>Export Report</span>
        </button>
      </div>
    </header>
  );
}
