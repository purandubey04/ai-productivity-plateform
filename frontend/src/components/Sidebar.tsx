type Page =
  | "dashboard"
  | "incidents"
  | "rca"
  | "reports"
  | "productivity"
  | "agents"
  | "settings";

interface SidebarProps {
  activePage: Page;
  onNavigate: (page: Page) => void;
}

interface MenuItem {
  id: Page;
  label: string;
  icon: string;
}

const menuItems: MenuItem[] = [
  {
    id: "dashboard",
    label: "Dashboard",
    icon: "⌂",
  },
  {
    id: "incidents",
    label: "Incidents",
    icon: "◇",
  },
  {
    id: "rca",
    label: "RCA Analysis",
    icon: "◉",
  },
  {
    id: "reports",
    label: "Reports",
    icon: "▣",
  },
  {
    id: "productivity",
    label: "Productivity",
    icon: "▤",
  },
  {
    id: "agents",
    label: "Agents",
    icon: "♙",
  },
  {
    id: "settings",
    label: "Settings",
    icon: "⚙",
  },
];

export default function Sidebar({ activePage, onNavigate }: SidebarProps) {
  return (
    <aside className="sidebar">
      <div className="sidebar-top">
        <div className="brand">
          <div className="brand-logo">✦</div>

          <div className="brand-text">
            <strong>AI Productivity</strong>
            <span>Platform</span>
          </div>
        </div>

        <nav className="sidebar-nav">
          {menuItems.map((item) => {
            const active = activePage === item.id;

            return (
              <button
                key={item.id}
                type="button"
                className={`nav-item ${active ? "active" : ""}`}
                onClick={() => onNavigate(item.id)}
              >
                <span className="nav-icon">{item.icon}</span>

                <span className="nav-label">{item.label}</span>
              </button>
            );
          })}
        </nav>
      </div>

      <div className="system-status">
        <div className="status-dot" />

        <div>
          <span>System Status</span>
          <strong>All Systems Operational</strong>
        </div>
      </div>
    </aside>
  );
}
