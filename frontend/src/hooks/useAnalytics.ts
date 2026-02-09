import { useState, useCallback, useRef } from 'react';
import type { AnalysisResponse } from '../types/analytics';
import { analyzeUrl } from '../api/client';

// Generate stable session ID
function getSessionId(): string {
  let id = sessionStorage.getItem('weblens-session');
  if (!id) {
    id = crypto.randomUUID();
    sessionStorage.setItem('weblens-session', id);
  }
  return id;
}

export function useAnalytics() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [analysis, setAnalysis] = useState<AnalysisResponse | null>(null);
  const [history, setHistory] = useState<AnalysisResponse[]>([]);
  const sessionId = useRef(getSessionId());

  const analyze = useCallback(async (url: string) => {
    setLoading(true);
    setError(null);
    try {
      const result = await analyzeUrl(url, sessionId.current);
      setAnalysis(result);
      setHistory((prev) => [result, ...prev.filter((a) => a.id !== result.id)]);
    } catch (err: any) {
      const message =
        err?.response?.data?.detail ||
        err?.message ||
        'Analysis failed. Please try again.';
      setError(message);
    } finally {
      setLoading(false);
    }
  }, []);

  const selectFromHistory = useCallback((item: AnalysisResponse) => {
    setAnalysis(item);
    setError(null);
  }, []);

  return {
    loading,
    error,
    analysis,
    history,
    analyze,
    selectFromHistory,
    sessionId: sessionId.current,
  };
}
