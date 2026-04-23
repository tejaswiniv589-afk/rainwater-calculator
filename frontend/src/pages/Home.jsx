import { useState } from "react";
import InputForm        from "../components/InputForm";
import ResultsDashboard from "../components/ResultsDashboard";
import { getCalculation } from "../services/api";

export default function Home() {
  const [loading, setLoading] = useState(false);
  const [result,  setResult]  = useState(null);
  const [error,   setError]   = useState(null);

  const handleSubmit = async (formData) => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const data = await getCalculation(formData);
      if (data.success) {
        setResult(data);
        setTimeout(() => {
          document.getElementById("results")
            ?.scrollIntoView({ behavior: "smooth" });
        }, 100);
      } else {
        setError(data.error);
      }
    } catch {
      setError("Could not connect to server. Make sure Flask is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      {/* Hero Section */}
      <div style={{
        background:  "linear-gradient(135deg, #1D9E75 0%, #0F6E56 100%)",
        padding:     "4rem 2rem",
        textAlign:   "center",
        color:       "white"
      }}>
        <h1 style={{ fontSize: "36px", margin: "0 0 12px", fontWeight: "700" }}>
          🌧 Rainwater Harvesting Calculator
        </h1>
        <p style={{ fontSize: "18px", margin: "0 0 2rem", opacity: 0.9 }}>
          Calculate how much rainwater you can collect,
          save money, and help the environment
        </p>

        {/* Quick stats banner */}
        <div style={{
          display:        "flex",
          justifyContent: "center",
          gap:            "2rem",
          flexWrap:       "wrap"
        }}>
          {[
            { value: "10+",  label: "Indian Cities"    },
            { value: "Free", label: "No Cost"          },
            { value: "AI",   label: "ML Predictions"   },
            { value: "Real", label: "Live Rainfall Data" },
          ].map(stat => (
            <div key={stat.label} style={{ textAlign: "center" }}>
              <div style={{ fontSize: "24px", fontWeight: "700" }}>
                {stat.value}
              </div>
              <div style={{ fontSize: "13px", opacity: 0.8 }}>
                {stat.label}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Form Section */}
      <div style={{ padding: "3rem 2rem", background: "#f8f9fa" }}>
        <InputForm onSubmit={handleSubmit} loading={loading} />

        {/* Error Message */}
        {error && (
          <div style={{
            maxWidth:     "500px",
            margin:       "1rem auto 0",
            padding:      "12px 16px",
            background:   "#fff0f0",
            border:       "1px solid #ffcccc",
            borderRadius: "10px",
            color:        "#cc0000",
            fontSize:     "14px"
          }}>
            ❌ {error}
          </div>
        )}
      </div>

      {/* Results Section */}
      {result && (
        <div id="results" style={{
          padding:    "3rem 2rem",
          background: "#f0f4f8"
        }}>
          <ResultsDashboard data={result} />
        </div>
      )}

      {/* How it works */}
      {!result && (
        <div style={{ padding: "3rem 2rem", textAlign: "center" }}>
          <h2 style={{ fontSize: "22px", marginBottom: "2rem", color: "#1a1a1a" }}>
            How it works
          </h2>
          <div style={{
            display:             "grid",
            gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))",
            gap:                 "1.5rem",
            maxWidth:            "800px",
            margin:              "0 auto"
          }}>
            {[
              { step: "1", icon: "📍", title: "Enter your city",  desc: "We fetch real rainfall data automatically"  },
              { step: "2", icon: "🏠", title: "Add roof details", desc: "Roof area and household size"               },
              { step: "3", icon: "🤖", title: "AI calculates",    desc: "ML model predicts and optimises"            },
              { step: "4", icon: "📊", title: "Get your results", desc: "Collection, tank size, savings & ROI"       },
            ].map(item => (
              <div key={item.step} style={{
                background:   "white",
                borderRadius: "14px",
                padding:      "1.5rem",
                boxShadow:    "0 2px 12px rgba(0,0,0,0.06)"
              }}>
                <div style={{ fontSize: "32px", marginBottom: "8px" }}>
                  {item.icon}
                </div>
                <div style={{
                  fontSize:     "12px",
                  fontWeight:   "600",
                  color:        "#1D9E75",
                  marginBottom: "4px"
                }}>
                  STEP {item.step}
                </div>
                <div style={{ fontWeight: "600", marginBottom: "6px" }}>
                  {item.title}
                </div>
                <div style={{ fontSize: "13px", color: "#888" }}>
                  {item.desc}
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}