import { useState, type FormEvent } from 'react';
import { Search, Loader2, ArrowRight } from 'lucide-react';

interface Props {
  onAnalyze: (url: string) => void;
  loading: boolean;
  hero?: boolean;
}

export default function URLInput({ onAnalyze, loading, hero }: Props) {
  const [url, setUrl] = useState('');

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    if (url.trim() && !loading) {
      onAnalyze(url.trim());
    }
  };

  if (hero) {
    return (
      <form onSubmit={handleSubmit} className="w-full">
        <div className="relative group">
          <div className="absolute -inset-1 bg-gradient-to-r from-brand-500 via-purple-500 to-pink-500 rounded-2xl opacity-20 group-hover:opacity-40 blur-lg transition-opacity duration-500" />
          <div className="relative flex items-center bg-white dark:bg-gray-900 rounded-2xl border border-gray-200 dark:border-gray-700 shadow-2xl shadow-brand-500/5 overflow-hidden">
            <div className="pl-5">
              <Globe className="w-5 h-5 text-gray-400" />
            </div>
            <input
              type="text"
              value={url}
              onChange={(e) => setUrl(e.target.value)}
              placeholder="Enter any website URL — e.g. github.com"
              className="flex-1 px-4 py-5 bg-transparent text-lg outline-none text-gray-800 dark:text-gray-100 placeholder-gray-400 dark:placeholder-gray-600"
              disabled={loading}
            />
            <button
              type="submit"
              disabled={!url.trim() || loading}
              className="m-2 px-6 py-3 rounded-xl bg-gradient-to-r from-brand-500 to-purple-600 text-white font-semibold text-sm flex items-center gap-2 hover:shadow-lg hover:shadow-brand-500/30 transition-all duration-200 disabled:opacity-40 disabled:cursor-not-allowed"
            >
              {loading ? (
                <Loader2 className="w-4 h-4 animate-spin" />
              ) : (
                <>
                  Analyze <ArrowRight className="w-4 h-4" />
                </>
              )}
            </button>
          </div>
        </div>
      </form>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="glass-card p-2">
      <div className="flex items-center gap-2">
        <div className="pl-3">
          <Search className="w-4 h-4 text-gray-400" />
        </div>
        <input
          type="text"
          value={url}
          onChange={(e) => setUrl(e.target.value)}
          placeholder="Analyze another website..."
          className="flex-1 px-2 py-3 bg-transparent text-sm outline-none text-gray-800 dark:text-gray-100 placeholder-gray-400 dark:placeholder-gray-600"
          disabled={loading}
        />
        <button
          type="submit"
          disabled={!url.trim() || loading}
          className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-brand-500 to-purple-600 text-white font-medium text-sm flex items-center gap-2 hover:shadow-lg hover:shadow-brand-500/30 transition-all disabled:opacity-40"
        >
          {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : 'Analyze'}
        </button>
      </div>
    </form>
  );
}

function Globe({ className }: { className?: string }) {
  return (
    <svg className={className} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round">
      <circle cx="12" cy="12" r="10" />
      <line x1="2" y1="12" x2="22" y2="12" />
      <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z" />
    </svg>
  );
}
