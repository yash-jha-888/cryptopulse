import { useEffect } from "react";
import { getWebSocketUrl } from "../services/api.js";
import { useMarketStore } from "../store/marketStore.js";

export function useMarketSocket() {
  const setSnapshot = useMarketStore((state) => state.setSnapshot);
  const upsertTicker = useMarketStore((state) => state.upsertTicker);
  const addAnomaly = useMarketStore((state) => state.addAnomaly);
  const setConnectionStatus = useMarketStore((state) => state.setConnectionStatus);

  useEffect(() => {
    let socket;
    let retryTimer;
    let closedByEffect = false;

    const connect = () => {
      setConnectionStatus("connecting");
      socket = new WebSocket(getWebSocketUrl());

      socket.onopen = () => setConnectionStatus("connected");
      socket.onclose = () => {
        setConnectionStatus("disconnected");
        if (!closedByEffect) {
          retryTimer = window.setTimeout(connect, 2000);
        }
      };
      socket.onerror = () => setConnectionStatus("error");
      socket.onmessage = (event) => {
        const message = JSON.parse(event.data);
        if (message.type === "snapshot") {
          setSnapshot(message.data);
        }
        if (message.type === "ticker") {
          upsertTicker(message.data);
        }
        if (message.type === "anomaly") {
          addAnomaly(message.data);
        }
      };
    };

    connect();

    return () => {
      closedByEffect = true;
      window.clearTimeout(retryTimer);
      socket?.close();
    };
  }, [addAnomaly, setConnectionStatus, setSnapshot, upsertTicker]);
}
