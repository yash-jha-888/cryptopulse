const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

export async function fetchTickers() {
  const response = await fetch(`${API_BASE_URL}/api/tickers`);
  if (!response.ok) {
    throw new Error(`Failed to fetch tickers: ${response.status}`);
  }
  return response.json();
}

export async function fetchAnomalies() {
  const response = await fetch(`${API_BASE_URL}/api/anomalies`);
  if (!response.ok) {
    throw new Error(`Failed to fetch anomalies: ${response.status}`);
  }
  return response.json();
}

export async function explainAnomaly(anomaly) {
  const response = await fetch(`${API_BASE_URL}/api/explanations`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ anomaly }),
  });

  if (!response.ok) {
    const contentType = response.headers.get("content-type") ?? "";
    const detail = contentType.includes("application/json") ? await response.json() : await response.text();
    const message = typeof detail === "string" ? detail : detail.detail;
    throw new Error(message || `Failed to explain anomaly: ${response.status}`);
  }

  return response.json();
}

export function getWebSocketUrl() {
  const configured = import.meta.env.VITE_WS_URL;
  if (configured) {
    return configured;
  }

  const apiUrl = new URL(API_BASE_URL);
  apiUrl.protocol = apiUrl.protocol === "https:" ? "wss:" : "ws:";
  apiUrl.pathname = "/api/ws";
  return apiUrl.toString();
}
