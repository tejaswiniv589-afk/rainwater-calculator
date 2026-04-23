import { formatNumber, formatCurrency, formatLitres } from "../utils/formatters";
import RainfallChart from "./RainfallChart";

export default function ResultsDashboard({ data }) {
  const { result, location } = data;
  const { monthly_data, summary } = result;
  const { roi } = summary;

  const statCards = [
    {
      icon:  "💧",
      label: "Annual Collection",
      value: formatLitres(summary.annual_collection_litres),
      color: "#1D9E75",
      bg:    "#e8f8f2"
    },
    {
      icon:  "🪣",
      label: "Recommended Tank",
      value: formatLitres(summary.recommended_tank_litres),
      color: "#378ADD",
      bg:    "#e8f2fc"
    },
    {
      icon:  "💰",
      label: "Annual Savings",
      value: formatCurrency(summary.annual_savings_inr),
      color: "#EF9F27",
      bg:    "#fef6e8"
    },
    {
      icon:  "📈",
      label: "Payback Period",
      value: roi.payback_years ? `${roi.payback_years} yrs` : "N/A",
      color: "#7F77DD",
      bg:    "#f0effd"
    },
  ];

  return (
    <div style={{ maxWidth: "900px", margin: "0 auto" }}>

      {/* Location header */}
      <div style={{ textAlign: "center", marginBottom: "2rem" }}>
        <h2 style={{ fontSize: "24px", color: "#1a1a1a", margin: "0 0 4px" }}>
          📍 {location.city}, {location.country}
        </h2>
        <p style={{ color: "#888", margin: 0, fontSize: "14px" }}>
          Lat: {location.latitude} | Lon: {location.longitude}
        </p>
      </div>

      {/* Stat Cards */}
      <div style={{
        display:             "grid",
        gridTemplateColumns: "repeat(auto-fit, minmax(180px, 1fr))",
        gap:                 "16px",
        marginBottom:        "2rem"
      }}>
        {statCards.map(card => (
          <div key={card.label} style={{
            background:   card.bg,
            borderRadius: "14px",
            padding:      "1.2rem",
            textAlign:    "center"
          }}>
            <div style={{ fontSize: "28px", marginBottom: "8px" }}>
              {card.icon}
            </div>
            <div style={{
              fontSize:   "22px",
              fontWeight: "700",
              color:      card.color
            }}>
              {card.value}
            </div>
            <div style={{ fontSize: "13px", color: "#666", marginTop: "4px" }}>
              {card.label}
            </div>
          </div>
        ))}
      </div>

      {/* Rainfall Chart */}
      <div style={{ marginBottom: "2rem" }}>
        <RainfallChart data={monthly_data} />
      </div>

      {/* ROI Details */}
      <div style={{
        background:   "white",
        borderRadius: "16px",
        padding:      "1.5rem",
        boxShadow:    "0 2px 20px rgba(0,0,0,0.08)",
        marginBottom: "2rem"
      }}>
        <h3 style={{ margin: "0 0 1rem", fontSize: "16px" }}>
          💹 Return on Investment
        </h3>
        <div style={{
          display:             "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
          gap:                 "16px"
        }}>
          {[
            { label: "Net Annual Savings",   value: formatCurrency(roi.net_annual_savings)  },
            { label: "Total Savings (10yr)", value: formatCurrency(roi.total_savings_10yr)  },
            { label: "ROI Percentage",       value: `${roi.roi_percentage}%`                },
            { label: "Payback Period",       value: roi.payback_years
                ? `${roi.payback_years} years` : "N/A" },
          ].map(item => (
            <div key={item.label} style={{
              padding:      "12px 16px",
              background:   "#f8f9fa",
              borderRadius: "10px"
            }}>
              <div style={{ fontSize: "13px", color: "#888" }}>
                {item.label}
              </div>
              <div style={{
                fontSize:   "18px",
                fontWeight: "600",
                marginTop:  "4px"
              }}>
                {item.value}
              </div>
            </div>
          ))}
        </div>

        {roi.message && (
          <p style={{
            marginTop:    "1rem",
            padding:      "12px 16px",
            background:   "#e8f8f2",
            borderRadius: "10px",
            color:        "#1D9E75",
            fontSize:     "14px",
            margin:       "1rem 0 0"
          }}>
            ✅ {roi.message}
          </p>
        )}
      </div>

      {/* Monthly breakdown table */}
      <div style={{
        background:   "white",
        borderRadius: "16px",
        padding:      "1.5rem",
        boxShadow:    "0 2px 20px rgba(0,0,0,0.08)"
      }}>
        <h3 style={{ margin: "0 0 1rem", fontSize: "16px" }}>
          📅 Monthly Breakdown
        </h3>
        <table style={{
          width:           "100%",
          borderCollapse:  "collapse",
          fontSize:        "14px"
        }}>
          <thead>
            <tr style={{ borderBottom: "2px solid #f0f0f0" }}>
              {["Month", "Rainfall (mm)", "Collection (L)"].map(h => (
                <th key={h} style={{
                  textAlign:  "left",
                  padding:    "8px 12px",
                  color:      "#888",
                  fontWeight: "500"
                }}>
                  {h}
                </th>
              ))}
            </tr>
          </thead>
          <tbody>
            {monthly_data.map((row, i) => (
              <tr key={i} style={{
                borderBottom: "1px solid #f5f5f5",
                background:   i % 2 === 0 ? "white" : "#fafafa"
              }}>
                <td style={{ padding: "10px 12px", fontWeight: "500" }}>
                  {row.month}
                </td>
                <td style={{ padding: "10px 12px" }}>
                  {row.rainfall_mm}
                </td>
                <td style={{ padding: "10px 12px" }}>
                  {formatNumber(row.collection_litres)}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}