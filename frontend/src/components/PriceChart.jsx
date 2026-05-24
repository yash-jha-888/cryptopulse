import { Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function PriceChart({ history }) {
  const symbols = Object.keys(history);
  const selectedSymbol = symbols[0];
  const data = selectedSymbol ? history[selectedSymbol] : [];

  return (
    <section className="min-h-80 rounded-lg border border-stone-200 bg-white p-4 shadow-sm">
      <div className="mb-4 flex items-center justify-between">
        <h2 className="text-sm font-semibold uppercase tracking-normal text-stone-500">Price Trace</h2>
        <span className="text-sm font-medium text-stone-700">{selectedSymbol ? selectedSymbol.toUpperCase() : "No stream"}</span>
      </div>
      <div className="h-64">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <XAxis dataKey="time" minTickGap={28} tick={{ fontSize: 12 }} />
            <YAxis domain={["auto", "auto"]} tick={{ fontSize: 12 }} width={72} />
            <Tooltip formatter={(value) => [`$${Number(value).toLocaleString()}`, "Price"]} />
            <Line type="monotone" dataKey="price" stroke="#047857" dot={false} strokeWidth={2} isAnimationActive={false} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </section>
  );
}
