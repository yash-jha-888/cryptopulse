import { Brain, Loader2 } from "lucide-react";
import { useEffect, useState } from "react";
import { explainAnomaly } from "../services/api.js";

export default function ExplanationCard({ anomaly }) {
  const [explanation, setExplanation] = useState("");
  const [model, setModel] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  useEffect(() => {
    setExplanation("");
    setModel("");
    setError("");
  }, [anomaly?.id]);

  const requestExplanation = async () => {
    if (!anomaly) {
      return;
    }

    setLoading(true);
    setError("");
    try {
      const result = await explainAnomaly(anomaly);
      setExplanation(result.explanation);
      setModel(result.model);
    } catch (requestError) {
      setError(requestError.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="rounded-lg border border-stone-200 bg-white p-4 shadow-sm">
      <div className="flex items-center justify-between gap-3">
        <div className="flex items-center gap-2">
          <Brain className="text-emerald-700" size={20} aria-hidden="true" />
          <h2 className="text-sm font-semibold uppercase tracking-normal text-stone-500">AI Explanation</h2>
        </div>
        <button
          type="button"
          disabled={!anomaly || loading}
          onClick={requestExplanation}
          className="inline-flex min-h-10 items-center gap-2 rounded-md bg-emerald-700 px-3 py-2 text-sm font-medium text-white transition hover:bg-emerald-800 disabled:cursor-not-allowed disabled:bg-stone-300"
        >
          {loading && <Loader2 className="animate-spin" size={16} aria-hidden="true" />}
          Explain
        </button>
      </div>

      <div className="mt-4 min-h-36 rounded-md bg-stone-50 p-4 text-sm leading-6 text-stone-700">
        {explanation || (anomaly ? "Select Explain to ask local Ollama for context." : "Select an anomaly to generate an explanation.")}
      </div>
      {model && <div className="mt-3 text-xs text-stone-500">Model: {model}</div>}
      {error && <div className="mt-3 rounded-md bg-red-50 p-3 text-sm text-red-700">{error}</div>}
    </section>
  );
}
