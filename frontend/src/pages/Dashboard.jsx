import AnomalyFeed from "../components/AnomalyFeed.jsx";
import ExplanationCard from "../components/ExplanationCard.jsx";
import Header from "../components/Header.jsx";
import PriceChart from "../components/PriceChart.jsx";
import TickerPanel from "../components/TickerPanel.jsx";
import { useMarketSocket } from "../hooks/useMarketSocket.js";
import { useMarketStore } from "../store/marketStore.js";

export default function Dashboard() {
  useMarketSocket();

  const tickers = useMarketStore((state) => state.tickers);
  const anomalies = useMarketStore((state) => state.anomalies);
  const selectedAnomaly = useMarketStore((state) => state.selectedAnomaly);
  const selectAnomaly = useMarketStore((state) => state.selectAnomaly);
  const priceHistory = useMarketStore((state) => state.priceHistory);
  const connectionStatus = useMarketStore((state) => state.connectionStatus);

  return (
    <div className="min-h-screen bg-stone-100">
      <Header connectionStatus={connectionStatus} />
      <main className="mx-auto grid max-w-7xl gap-5 px-5 py-5 lg:grid-cols-[1fr_380px] lg:px-8">
        <div className="space-y-5">
          <TickerPanel tickers={tickers} />
          <PriceChart history={priceHistory} />
        </div>
        <div className="space-y-5">
          <AnomalyFeed anomalies={anomalies} selectedAnomaly={selectedAnomaly} onSelect={selectAnomaly} />
          <ExplanationCard anomaly={selectedAnomaly} />
        </div>
      </main>
    </div>
  );
}
