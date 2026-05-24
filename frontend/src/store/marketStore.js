import { create } from "zustand";

const MAX_PRICE_POINTS = 80;

export const useMarketStore = create((set) => ({
  tickers: {},
  anomalies: [],
  selectedAnomaly: null,
  priceHistory: {},
  connectionStatus: "connecting",
  setConnectionStatus: (connectionStatus) => set({ connectionStatus }),
  setSnapshot: ({ tickers, anomalies }) =>
    set(() => ({
      tickers: Object.fromEntries(tickers.map((ticker) => [ticker.symbol, ticker])),
      anomalies,
      selectedAnomaly: anomalies[0] ?? null,
    })),
  upsertTicker: (ticker) =>
    set((state) => {
      const existingHistory = state.priceHistory[ticker.symbol] ?? [];
      const nextHistory = [
        ...existingHistory,
        {
          time: new Date(ticker.event_time).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" }),
          price: ticker.price,
        },
      ].slice(-MAX_PRICE_POINTS);

      return {
        tickers: { ...state.tickers, [ticker.symbol]: ticker },
        priceHistory: { ...state.priceHistory, [ticker.symbol]: nextHistory },
      };
    }),
  addAnomaly: (anomaly) =>
    set((state) => ({
      anomalies: [anomaly, ...state.anomalies].slice(0, 100),
      selectedAnomaly: anomaly,
    })),
  selectAnomaly: (selectedAnomaly) => set({ selectedAnomaly }),
}));
