import { useState, useEffect } from "react";
import { getCities } from "../services/api";

export default function InputForm({ onSubmit, loading }) {
  const [cities, setCities]       = useState([]);
  const [filtered, setFiltered]   = useState([]);
  const [showDrop, setShowDrop]   = useState(false);
  const [form, setForm] = useState({
    city:         "",
    roof_area_m2: "",
    members:      "4",
    tank_cost:    "25000",
  });

  useEffect(() => {
    getCities().then(data => setCities(data.cities || []));
  }, []);

  const handleCityInput = (val) => {
    setForm({ ...form, city: val });
    setFiltered(
      cities.filter(c =>
        c.city.toLowerCase().includes(val.toLowerCase())
      )
    );
    setShowDrop(val.length > 0);
  };

  const selectCity = (cityName) => {
    setForm({ ...form, city: cityName });
    setShowDrop(false);
  };

  const handleSubmit = () => {
    if (!form.city || !form.roof_area_m2 || !form.members) {
      alert("Please fill all required fields!");
      return;
    }
    onSubmit({
      city:         form.city,
      roof_area_m2: parseFloat(form.roof_area_m2),
      members:      parseInt(form.members),
      tank_cost:    parseFloat(form.tank_cost),
    });
  };

  return (
    <div style={{
      background: "white",
      borderRadius: "16px",
      padding: "2rem",
      boxShadow: "0 2px 20px rgba(0,0,0,0.08)",
      maxWidth: "500px",
      margin: "0 auto"
    }}>
      <h2 style={{ margin: "0 0 1.5rem", fontSize: "20px", color: "#1a1a1a" }}>
        Enter Your Details
      </h2>

      {/* City Input */}
      <div style={{ marginBottom: "1.2rem", position: "relative" }}>
        <label style={labelStyle}>City / Location *</label>
        <input
          style={inputStyle}
          placeholder="e.g. Mysuru, Bengaluru, Mumbai"
          value={form.city}
          onChange={e => handleCityInput(e.target.value)}
          onFocus={() => form.city && setShowDrop(true)}
        />
        {showDrop && filtered.length > 0 && (
          <div style={dropStyle}>
            {filtered.map(c => (
              <div
                key={c.city}
                style={dropItemStyle}
                onClick={() => selectCity(c.city)}
                onMouseEnter={e => e.target.style.background = "#f0f7ff"}
                onMouseLeave={e => e.target.style.background = "white"}
              >
                📍 {c.city}
                <span style={{ color: "#888", fontSize: "12px", marginLeft: "8px" }}>
                  {c.state}
                </span>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Roof Area */}
      <div style={{ marginBottom: "1.2rem" }}>
        <label style={labelStyle}>Roof Area (m²) *</label>
        <input
          style={inputStyle}
          type="number"
          placeholder="e.g. 100"
          value={form.roof_area_m2}
          onChange={e => setForm({ ...form, roof_area_m2: e.target.value })}
        />
        <span style={hintStyle}>
          Typical house roof = 80–150 m²
        </span>
      </div>

      {/* Members */}
      <div style={{ marginBottom: "1.2rem" }}>
        <label style={labelStyle}>Household Members *</label>
        <select
          style={inputStyle}
          value={form.members}
          onChange={e => setForm({ ...form, members: e.target.value })}
        >
          {[1,2,3,4,5,6,7,8].map(n => (
            <option key={n} value={n}>{n} {n === 1 ? "person" : "people"}</option>
          ))}
        </select>
      </div>

      {/* Tank Cost */}
      <div style={{ marginBottom: "1.8rem" }}>
        <label style={labelStyle}>Tank Budget (₹)</label>
        <input
          style={inputStyle}
          type="number"
          placeholder="e.g. 25000"
          value={form.tank_cost}
          onChange={e => setForm({ ...form, tank_cost: e.target.value })}
        />
        <span style={hintStyle}>
          Default ₹25,000 — used to calculate ROI
        </span>
      </div>

      {/* Submit */}
      <button
        onClick={handleSubmit}
        disabled={loading}
        style={{
          width:         "100%",
          padding:       "14px",
          background:    loading ? "#ccc" : "#1D9E75",
          color:         "white",
          border:        "none",
          borderRadius:  "10px",
          fontSize:      "16px",
          fontWeight:    "600",
          cursor:        loading ? "not-allowed" : "pointer",
          transition:    "background 0.2s"
        }}
      >
        {loading ? "Calculating..." : "Calculate Now →"}
      </button>
    </div>
  );
}

const labelStyle = {
  display:      "block",
  marginBottom: "6px",
  fontSize:     "14px",
  fontWeight:   "500",
  color:        "#333"
};

const inputStyle = {
  width:        "100%",
  padding:      "10px 14px",
  border:       "1.5px solid #e0e0e0",
  borderRadius: "8px",
  fontSize:     "15px",
  outline:      "none",
  boxSizing:    "border-box"
};

const hintStyle = {
  fontSize:  "12px",
  color:     "#888",
  marginTop: "4px",
  display:   "block"
};

const dropStyle = {
  position:     "absolute",
  top:          "100%",
  left:         0,
  right:        0,
  background:   "white",
  border:       "1px solid #e0e0e0",
  borderRadius: "8px",
  zIndex:       100,
  boxShadow:    "0 4px 12px rgba(0,0,0,0.1)"
};

const dropItemStyle = {
  padding:    "10px 14px",
  cursor:     "pointer",
  fontSize:   "14px",
  background: "white"
};