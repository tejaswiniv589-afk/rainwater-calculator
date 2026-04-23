import axios from "axios";

const BASE = "http://127.0.0.1:5000";

// Get all supported cities
export const getCities = () =>
  axios.get(`${BASE}/api/cities`).then(r => r.data);

// Run full calculation
export const getCalculation = (payload) =>
  axios.post(`${BASE}/api/calculate`, payload).then(r => r.data);

// Get ML prediction for a city
export const getPrediction = (city) =>
  axios.get(`${BASE}/api/predict/${city}`).then(r => r.data);

// Get harvesting recommendation
export const getRecommendation = (payload) =>
  axios.post(`${BASE}/api/recommend`, payload).then(r => r.data);