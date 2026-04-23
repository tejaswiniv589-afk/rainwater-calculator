import { getRainfallColor } from "../utils/formatters";

export default function RainfallChart({ data }) {
  const maxRainfall = Math.max(...data.map(d => d.rainfall_mm));

  return (
    <div style={{
      background:   "white",
      borderRadius: "16px",
      padding:      "1.5rem",
      boxShadow:    "0 2px 20px rgba(0,0,0,0.08)"
    }}>
      <h3 style={{ margin: "0 0 1.5rem", fontSize: "16px", color: "#1a1a1a" }}>
        Monthly Rainfall & Collection
      </h3>

      {/* Bar Chart */}
      <div style={{
        display:     "flex",
        alignItems:  "flex-end",
        gap:         "8px",
        height:      "200px",
        padding:     "0 8px"
      }}>
        {data.map((item, i) => {
          const heightPct = maxRainfall > 0
            ? (item.rainfall_mm / maxRainfall) * 100
            : 0;

          return (
            <div key={i} style={{
              flex:           1,
              display:        "flex",
              flexDirection:  "column",
              alignItems:     "center",
              gap:            "4px",
              height:         "100%",
              justifyContent: "flex-end"
            }}>
              {/* Value on top */}
              <span style={{ fontSize: "10px", color: "#888" }}>
                {Math.round(item.rainfall_mm)}
              </span>

              {/* Bar */}
              <div style={{
                width:        "100%",
                height:       `${heightPct}%`,
                background:   getRainfallColor(item.rainfall_mm),
                borderRadius: "4px 4px 0 0",
                minHeight:    "4px",
                transition:   "height 0.3s ease"
              }} />

              {/* Month label */}
              <span style={{ fontSize: "11px", color: "#666", marginTop: "4px" }}>
                {item.month}
              </span>
            </div>
          );
        })}
      </div>

      {/* X axis line */}
      <div style={{
        borderTop:  "2px solid #f0f0f0",
        marginTop:  "4px"
      }} />

      {/* Legend */}
      <div style={{
        display:   "flex",
        gap:       "16px",
        marginTop: "16px",
        flexWrap:  "wrap"
      }}>
        {[
          { color: "#1D9E75", label: "Heavy (150+ mm)"      },
          { color: "#378ADD", label: "Moderate (80–150 mm)" },
          { color: "#EF9F27", label: "Light (30–80 mm)"     },
          { color: "#E24B4A", label: "Low (0–30 mm)"        },
        ].map(item => (
          <div key={item.label} style={{
            display:    "flex",
            alignItems: "center",
            gap:        "6px"
          }}>
            <div style={{
              width:        "12px",
              height:       "12px",
              borderRadius: "3px",
              background:   item.color
            }} />
            <span style={{ fontSize: "12px", color: "#666" }}>
              {item.label}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}