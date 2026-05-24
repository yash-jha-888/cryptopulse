import { Activity, Radio } from "lucide-react";

const statusStyles = {
  connected: "bg-emerald-100 text-emerald-800",
  connecting: "bg-amber-100 text-amber-800",
  disconnected: "bg-stone-200 text-stone-800",
  error: "bg-red-100 text-red-800",
};

export default function Header({ connectionStatus }) {
  return (
    <header className="flex flex-col gap-4 border-b border-stone-200 bg-white px-5 py-4 sm:flex-row sm:items-center sm:justify-between lg:px-8">
      <div className="flex items-center gap-3">
        <div className="grid size-10 place-items-center rounded-md bg-emerald-700 text-white">
          <Activity size={22} aria-hidden="true" />
        </div>
        <div>
          <h1 className="text-xl font-semibold tracking-normal text-stone-950">CryptoPulse</h1>
          <p className="text-sm text-stone-500">Realtime anomaly intelligence</p>
        </div>
      </div>
      <div className={`flex w-fit items-center gap-2 rounded-md px-3 py-2 text-sm font-medium ${statusStyles[connectionStatus] ?? statusStyles.disconnected}`}>
        <Radio size={16} aria-hidden="true" />
        <span className="capitalize">{connectionStatus}</span>
      </div>
    </header>
  );
}
