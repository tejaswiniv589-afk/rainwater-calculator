// Format number with commas  — 72250 → 72,250
export const formatNumber = (num) =>
  Math.round(num).toLocaleString("en-IN");

// Format currency — 3600 → ₹3,600
export const formatCurrency = (num) =>
  `₹${Math.round(num).toLocaleString("en-IN")}`;

// Format litres — 72250 → 72,250 L
export const formatLitres = (num) =>
  `${Math.round(num).toLocaleString("en-IN")} L`;

// Get color based on rainfall amount
export const getRainfallColor = (mm) => {
  if (mm >= 150) return "#1D9E75";
  if (mm >= 80)  return "#378ADD";
  if (mm >= 30)  return "#EF9F27";
  return "#E24B4A";
};