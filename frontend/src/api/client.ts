import axios from 'axios';
import type { AnalysisResponse } from '../types/analytics';

const API_BASE = '/api';

const api = axios.create({
  baseURL: API_BASE,
  timeout: 120000, // 2 min for complex analyses
  headers: { 'Content-Type': 'application/json' },
});

export async function analyzeUrl(
  url: string,
  sessionId: string
): Promise<AnalysisResponse> {
  const { data } = await api.post<AnalysisResponse>('/analyze', {
    url,
    session_id: sessionId,
  });
  return data;
}

export async function getSessionHistory(
  sessionId: string
): Promise<{ analyses: AnalysisResponse[]; total_count: number }> {
  const { data } = await api.get(`/history/${sessionId}`);
  return data;
}

export async function getAnalysis(id: string): Promise<AnalysisResponse> {
  const { data } = await api.get<AnalysisResponse>(`/analysis/${id}`);
  return data;
}

export async function checkHealth(): Promise<{ status: string }> {
  const { data } = await api.get('/health');
  return data;
}
