import React, { useEffect, useState } from 'react';
import { fetchTradeSignal } from '../api';

export default function TradeSignalDisplay({ symbol }) {
  const [signalData, setSignalData] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    fetchTradeSignal(symbol)
      .then(data => setSignalData(data))
      .catch(err => setError(err.message));
  }, [symbol]);

  if (error) {
    return <div>Error: {error}</div>;
  }

  if (!signalData) {
    return <div>Loading...</div>;
  }

  return (
    <div>
      <h3>Trade Signal for {signalData.symbol}</h3>
      <p>Signal: {signalData.signal}</p>
      <p>Price: ₹{signalData.price.toFixed(2)}</p>
      <p>Timestamp: {new Date(signalData.timestamp).toLocaleString()}</p>
    </div>
  );
}

