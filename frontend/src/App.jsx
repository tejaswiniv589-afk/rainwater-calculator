import Home from "./pages/Home";

export default function App() {
  return (
    <div style={{
      minHeight:  "100vh",
      fontFamily: "Inter, system-ui, sans-serif",
      background: "#ffffff"
    }}>
      {/* Navbar */}
      <nav style={{
        background:     "white",
        borderBottom:   "1px solid #e8e8e8",
        padding:        "0 2rem",
        height:         "60px",
        display:        "flex",
        alignItems:     "center",
        justifyContent: "space-between",
        position:       "sticky",
        top:            0,
        zIndex:         99
      }}>
        <div style={{ fontWeight: "700", fontSize: "18px", color: "#1D9E75" }}>
          🌧 RainCalc
        </div>
        <div style={{ fontSize: "13px", color: "#888" }}>
          AI-Powered Rainwater Harvesting
        </div>
      </nav>

      {/* Main content */}
      <Home />

      {/* Footer */}
      <footer style={{
        textAlign:  "center",
        padding:    "2rem",
        background: "#1a1a1a",
        color:      "#888",
        fontSize:   "13px"
      }}>
        Built with React + Flask + Scikit-learn · Data from Open-Meteo
      </footer>
    </div>
  );
}