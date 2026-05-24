import { TrendingDown, TrendingUp } from "lucide-react";

function formatSymbol(symbol) {
  return symbol.replace("usdt", "/USDT").toUpperCase();
}

export default function TickerPanel({ tickers }) {
  const tickerList = Object.values(tickers).sort((a, b) => a.symbol.localeCompare(b.symbol));

  return (
    <section className="space-y-3">
      <div className="flex items-center justify-between">
        <h2 className="text-sm font-semibold uppercase tracking-normal text-stone-500">Live Prices</h2>
        <span className="text-sm text-stone-500">{tickerList.length} streams</span>
      </div>
      <div className="grid gap-3 sm:grid-cols-3">
        {tickerList.map((ticker) => (
          <article key={ticker.symbol} className="rounded-lg border border-stone-200 bg-white p-4 shadow-sm">
            <div className="flex items-center justify-between">
              <span className="font-semibold text-stone-800">{formatSymbol(ticker.symbol)}</span>
              {ticker.trade_count > 0 ? <TrendingUp className="text-emerald-700" size={18} /> : <TrendingDown className="text-stone-400" size={18} />}
            </div>
            <div className="mt-4 text-2xl font-semibold text-stone-950">${Number(ticker.price).toLocaleString(undefined, { maximumFractionDigits: 4 })}</div>
            <div className="mt-2 flex justify-between text-sm text-stone-500">
              <span>Vol {Number(ticker.volume).toLocaleString(undefined, { maximumFractionDigits: 0 })}</span>
              <span>{ticker.trade_count.toLocaleString()} trades</span>
            </div>
          </article>
        ))}
        {!tickerList.length && (
          <div className="rounded-lg border border-dashed border-stone-300 bg-white p-6 text-sm text-stone-500 sm:col-span-3">
            Waiting for Binance stream data.
          </div>
        )}
      </div>
    </section>
  );
}
