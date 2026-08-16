import { NavLink, Outlet } from "react-router-dom";

const navigation = [
  {
    label: "Dashboard",
    path: "/dashboard",
    icon: "⌂",
  },
  {
    label: "Incidents",
    path: "/incidents",
    icon: "◇",
  },
  {
    label: "RCA Analysis",
    path: "/rca",
    icon: "◎",
  },
  {
    label: "Reports",
    path: "/reports",
    icon: "▣",
  },
  {
    label: "Productivity",
    path: "/productivity",
    icon: "▤",
  },
  {
    label: "Agents",
    path: "/agents",
    icon: "♙",
  },
  {
    label: "Settings",
    path: "/settings",
    icon: "⚙",
  },
];

export default function AppLayout() {
  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-logo">✦</div>

          <div>
            <strong>AI Productivity</strong>
            <span>Platform</span>
          </div>
        </div>

        <nav className="sidebar-nav">
          {navigation.map((item) => (
            <NavLink
              key={item.path}
              to={item.path}
              className={({ isActive }) =>
                `nav-item ${isActive ? "active" : ""}`
              }
            >
              <span className="nav-icon">{item.icon}</span>

              <span>{item.label}</span>
            </NavLink>
          ))}
        </nav>

        <div className="system-status">
          <div className="status-dot" />

          <div>
            <span>System Status</span>
            <strong>All Systems Operational</strong>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <Outlet />
      </main>
    </div>
  );
}
