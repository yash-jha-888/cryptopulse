import { AlertTriangle } from "lucide-react";

function formatSymbol(symbol) {
  return symbol.replace("usdt", "/USDT").toUpperCase();
}

export default function AnomalyFeed({ anomalies, selectedAnomaly, onSelect }) {
  return (
    <section className="rounded-lg border border-stone-200 bg-white shadow-sm">
      <div className="flex items-center justify-between border-b border-stone-200 p-4">
        <h2 className="text-sm font-semibold uppercase tracking-normal text-stone-500">Anomaly Feed</h2>
        <span className="text-sm text-stone-500">{anomalies.length}</span>
      </div>
      <div className="max-h-96 overflow-y-auto">
        {anomalies.map((anomaly) => {
          const selected = selectedAnomaly?.id === anomaly.id;
          return (
            <button
              key={anomaly.id}
              type="button"
              onClick={() => onSelect(anomaly)}
              className={`flex w-full items-start gap-3 border-b border-stone-100 p-4 text-left transition hover:bg-emerald-50 ${selected ? "bg-emerald-50" : "bg-white"}`}
            >
              <AlertTriangle className="mt-1 shrink-0 text-amber-600" size={18} aria-hidden="true" />
              <div className="min-w-0 flex-1">
                <div className="flex items-center justify-between gap-3">
                  <span className="font-semibold text-stone-900">{formatSymbol(anomaly.symbol)}</span>
                  <span className="text-xs text-stone-500">{new Date(anomaly.event_time).toLocaleTimeString()}</span>
                </div>
                <div className="mt-1 text-sm text-stone-600">
                  Score {Number(anomaly.score).toFixed(4)} at ${Number(anomaly.price).toLocaleString(undefined, { maximumFractionDigits: 4 })}
                </div>
              </div>
            </button>
          );
        })}
        {!anomalies.length && <div className="p-6 text-sm text-stone-500">No anomalies detected yet.</div>}
      </div>
    </section>
  );
}
