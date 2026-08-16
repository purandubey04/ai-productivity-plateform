import { useEffect, useMemo, useState } from "react";

import Header from "../components/Header";
import KPIGrid from "../components/KPIGrid";
import ComparisonCard from "../components/ComparisonCard";
import TimeImpactChart from "../components/TimeImpactChart";
import CostImpactChart from "../components/CostImpactChart";
import IncidentTable from "../components/IncidentTable";

import { getProductivityData } from "../services/api";

import type { ProductivityData } from "../types/productivity";

export default function Dashboard() {
  const [data, setData] = useState<ProductivityData | null>(null);

  const [loading, setLoading] = useState(true);

  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;

    getProductivityData()
      .then((result) => {
        if (mounted) {
          setData(result);
        }
      })
      .catch((err: Error) => {
        if (mounted) {
          setError(err.message || "Failed to load productivity data");
        }
      })
      .finally(() => {
        if (mounted) {
          setLoading(false);
        }
      });

    return () => {
      mounted = false;
    };
  }, []);

  const incidentCount = data?.incidents?.length ?? 0;

  const trendData = useMemo(() => {
    if (!data) {
      return [];
    }

    return data.incidents.slice(0, 8).map((incident, index) => ({
      name: `INC ${index + 1}`,
      manual: incident.time.manual_time_minutes,
      ai: incident.time.ai_time_minutes,
    }));
  }, [data]);

  if (loading) {
    return (
      <div className="page-state">
        <div className="loading-spinner" />

        <p>Loading productivity data...</p>
      </div>
    );
  }

  if (error || !data) {
    return (
      <div className="page-state error-state">
        <div className="error-icon">!</div>

        <h2>Unable to load dashboard data</h2>

        <p>{error || "Productivity data is unavailable."}</p>

        <button
          className="retry-button"
          type="button"
          onClick={() => window.location.reload()}
        >
          Retry
        </button>
      </div>
    );
  }

  const summary = data.summary;

  return (
    <section className="dashboard-page">
      <Header />

      {/* =====================================================
          TOP ANALYTICS
      ====================================================== */}

      <div className="top-analytics">
        <section className="dashboard-card trend-card">
          <div className="card-header">
            <div>
              <h2>Productivity Trend</h2>

              <p>Manual vs AI investigation time</p>
            </div>

            <div className="chart-legend">
              <span>
                <i className="legend-dot manual" />
                Manual Process
              </span>

              <span>
                <i className="legend-dot ai" />
                AI Process
              </span>
            </div>
          </div>

          <div className="trend-chart">
            {trendData.length === 0 ? (
              <div className="empty-chart">No trend data available</div>
            ) : (
              <div className="simple-trend">
                {trendData.map((item) => (
                  <div className="trend-column" key={item.name}>
                    <div className="trend-bars">
                      <div
                        className="trend-bar manual-bar"
                        style={{
                          height: `${Math.min(
                            95,
                            Math.max(10, item.manual / 7),
                          )}%`,
                        }}
                      />

                      <div
                        className="trend-bar ai-bar"
                        style={{
                          height: `${Math.min(95, Math.max(4, item.ai * 8))}%`,
                        }}
                      />
                    </div>

                    <span>{item.name}</span>
                  </div>
                ))}
              </div>
            )}
          </div>
        </section>

        <section className="dashboard-card calendar-card">
          <div className="card-header">
            <div>
              <h2>Calendar</h2>

              <p>Investigation activity</p>
            </div>
          </div>

          <div className="calendar">
            <div className="calendar-week">
              <span className="sunday">Su</span>
              <span>Mo</span>
              <span>Tu</span>
              <span>We</span>
              <span>Th</span>
              <span>Fr</span>
              <span>Sa</span>
            </div>

            <div className="calendar-days">
              {[
                "",
                "",
                "",
                "01",
                "02",
                "03",
                "04",
                "05",
                "06",
                "07",
                "08",
                "09",
                "10",
                "11",
                "12",
                "13",
                "14",
                "15",
                "16",
                "17",
                "18",
                "19",
                "20",
                "21",
                "22",
                "23",
                "24",
                "25",
                "26",
                "27",
                "28",
                "29",
                "30",
                "31",
              ].map((day, index) => {
                const highlighted = ["13", "14", "15", "16", "17"].includes(
                  day,
                );

                return (
                  <span
                    key={`${day}-${index}`}
                    className={highlighted ? "calendar-active" : ""}
                  >
                    {day}
                  </span>
                );
              })}
            </div>
          </div>
        </section>

        <section className="dashboard-card performance-card">
          <div className="card-header">
            <div>
              <h2>Performance Overview</h2>

              <p>Monthly productivity impact</p>
            </div>
          </div>

          <div className="performance-list">
            {[
              {
                label: "$5,000",
                value: 72,
                className: "cyan",
              },
              {
                label: "$4,000",
                value: 80,
                className: "pink",
              },
              {
                label: "$3,000",
                value: 76,
                className: "yellow",
              },
              {
                label: "$2,000",
                value: 88,
                className: "cyan",
              },
              {
                label: "$1,000",
                value: 94,
                className: "green",
              },
            ].map((item) => (
              <div className="performance-row" key={item.label}>
                <span>{item.label}</span>

                <div className="performance-track">
                  <div
                    className={`performance-progress ${item.className}`}
                    style={{
                      width: `${item.value}%`,
                    }}
                  />
                </div>
              </div>
            ))}
          </div>

          <div className="months">
            <span>JAN</span>
            <span>FEB</span>
            <span>MAR</span>
            <span>APR</span>
            <span>MAY</span>
            <span>JUN</span>
          </div>
        </section>
      </div>

      {/* =====================================================
          KPI
      ====================================================== */}

      <KPIGrid
        timeSaved={summary.average_time_saved_percent}
        costSaved={summary.average_cost_saved}
        capacity={summary.capacity_released_hours}
        roi={summary.annual_roi.roi_percent}
      />

      {/* =====================================================
          IMPACT
      ====================================================== */}

      <div className="impact-grid">
        <TimeImpactChart
          manual={summary.average_manual_time_minutes}
          ai={summary.average_ai_time_minutes}
        />

        <CostImpactChart
          manual={summary.average_manual_cost}
          ai={summary.average_ai_cost}
        />

        <section className="dashboard-card global-map-card">
          <div className="card-header">
            <div>
              <h2>Global Incident Map</h2>

              <p>Incident distribution</p>
            </div>

            <div className="severity-legend">
              <span>
                <i className="severity high" />
                High Severity
              </span>

              <span>
                <i className="severity medium" />
                Medium Severity
              </span>

              <span>
                <i className="severity low" />
                Low Severity
              </span>
            </div>
          </div>

          <div className="world-map">
            <div className="map-shape map-one">
              <span />
            </div>

            <div className="map-shape map-two">
              <span />
            </div>

            <div className="map-shape map-three">
              <span />
            </div>

            <div className="map-shape map-four">
              <span />
            </div>
          </div>
        </section>
      </div>

      {/* =====================================================
          COMPARISON
      ====================================================== */}

      <ComparisonCard
        manualTime={summary.average_manual_time_minutes}
        aiTime={summary.average_ai_time_minutes}
        manualCost={summary.average_manual_cost}
        aiCost={summary.average_ai_cost}
      />

      {/* =====================================================
          INCIDENTS
      ====================================================== */}

      <section className="dashboard-card incident-section">
        <div className="section-header">
          <div>
            <h2>Recent Incidents</h2>

            <p>Latest production RCA investigations</p>
          </div>

          <span className="incident-count">{incidentCount} incidents</span>
        </div>

        <IncidentTable incidents={data.incidents} />
      </section>
    </section>
  );
}
