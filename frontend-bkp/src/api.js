const API_BASE_URL = 'http://localhost:8000/api';

export async function fetchTradeSignal(symbol) {
  const response = await fetch(`${API_BASE_URL}/generate-signal/${symbol}/`);
  if (!response.ok) {
    throw new Error('Failed to fetch trade signals');
  }
  return response.json();
}

