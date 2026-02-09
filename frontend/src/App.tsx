import { ThemeProvider } from './context/ThemeContext';
import { useAnalytics } from './hooks/useAnalytics';
import Layout from './components/Layout';
import URLInput from './components/URLInput';
import Dashboard from './components/Dashboard';
import LoadingState from './components/LoadingState';

function AppContent() {
  const { loading, error, analysis, history, analyze, selectFromHistory } =
    useAnalytics();

  return (
    <Layout history={history} onSelectHistory={selectFromHistory} activeId={analysis?.id}>
      {!analysis && !loading ? (
        <HeroSection onAnalyze={analyze} error={error} />
      ) : (
        <div className="space-y-6">
          <URLInput onAnalyze={analyze} loading={loading} />
          {error && (
            <div className="glass-card p-4 border-red-500/30 bg-red-50/50 dark:bg-red-900/10">
              <p className="text-red-600 dark:text-red-400 text-sm font-medium">{error}</p>
            </div>
          )}
          {loading ? <LoadingState /> : analysis ? <Dashboard data={analysis} /> : null}
        </div>
      )}
    </Layout>
  );
}

function HeroSection({
  onAnalyze,
  error,
}: {
  onAnalyze: (url: string) => void;
  error: string | null;
}) {
  return (
    <div className="flex flex-col items-center justify-center min-h-[70vh] animate-in">
      {/* Hero */}
      <div className="text-center mb-12 max-w-3xl">
        <div className="inline-flex items-center gap-2 px-4 py-1.5 rounded-full bg-brand-500/10 dark:bg-brand-400/10 text-brand-600 dark:text-brand-400 text-sm font-medium mb-6">
          <span className="w-2 h-2 rounded-full bg-green-500 animate-pulse" />
          Live Analytics Engine
        </div>
        <h1 className="text-5xl md:text-7xl font-black tracking-tight mb-6">
          <span className="gradient-text">WebLens</span>
        </h1>
        <p className="text-xl md:text-2xl text-gray-600 dark:text-gray-400 font-light leading-relaxed">
          Deep, multi-layered analytics for any public website.
          <br />
          <span className="text-gray-500 dark:text-gray-500">
            SEO · Performance · Security · Technology · Content Intelligence
          </span>
        </p>
      </div>

      {/* URL Input */}
      <div className="w-full max-w-2xl">
        <URLInput onAnalyze={onAnalyze} loading={false} hero />
      </div>

      {error && (
        <div className="mt-4 glass-card p-4 border-red-500/30 bg-red-50/50 dark:bg-red-900/10 max-w-2xl w-full">
          <p className="text-red-600 dark:text-red-400 text-sm font-medium text-center">
            {error}
          </p>
        </div>
      )}

      {/* Feature pills */}
      <div className="flex flex-wrap justify-center gap-3 mt-10">
        {[
          '14 Analysis Modules',
          'Real-time Data',
          'No Login Required',
          'SEO Intelligence',
          'Tech Stack Detection',
          'Security Audit',
        ].map((f) => (
          <span
            key={f}
            className="px-4 py-2 text-xs font-medium rounded-full bg-gray-100 dark:bg-gray-800/60 text-gray-600 dark:text-gray-400 border border-gray-200/50 dark:border-gray-700/50"
          >
            {f}
          </span>
        ))}
      </div>
    </div>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <AppContent />
    </ThemeProvider>
  );
}
