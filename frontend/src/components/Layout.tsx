import { Sun, Moon, Search, Clock, Globe } from 'lucide-react';
import { useTheme } from '../context/ThemeContext';
import type { AnalysisResponse } from '../types/analytics';
import type { ReactNode } from 'react';

interface LayoutProps {
  children: ReactNode;
  history: AnalysisResponse[];
  onSelectHistory: (item: AnalysisResponse) => void;
  activeId?: string;
}

export default function Layout({ children, history, onSelectHistory, activeId }: LayoutProps) {
  const { dark, toggle } = useTheme();

  return (
    <div className="min-h-screen bg-gray-50 dark:bg-gray-950 transition-colors duration-300">
      {/* Header */}
      <header className="sticky top-0 z-50 backdrop-blur-xl bg-white/70 dark:bg-gray-950/70 border-b border-gray-200/50 dark:border-gray-800/50">
        <div className="max-w-[1600px] mx-auto px-4 md:px-8 h-16 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-9 h-9 rounded-xl bg-gradient-to-br from-brand-500 to-purple-600 flex items-center justify-center shadow-lg shadow-brand-500/25">
              <Search className="w-5 h-5 text-white" />
            </div>
            <span className="text-xl font-bold tracking-tight">
              <span className="gradient-text">WebLens</span>
            </span>
            <span className="hidden sm:inline-flex items-center px-2.5 py-0.5 rounded-full text-[10px] font-bold bg-brand-500/10 text-brand-600 dark:text-brand-400 uppercase tracking-wider">
              v1.0
            </span>
          </div>

          <div className="flex items-center gap-3">
            {history.length > 0 && (
              <div className="hidden md:flex items-center gap-1 text-xs text-gray-500 dark:text-gray-500">
                <Clock className="w-3.5 h-3.5" />
                {history.length} analysis{history.length !== 1 ? 'es' : ''}
              </div>
            )}
            <button
              onClick={toggle}
              className="p-2.5 rounded-xl hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors"
              title={dark ? 'Switch to Light Mode' : 'Switch to Dark Mode'}
            >
              {dark ? (
                <Sun className="w-5 h-5 text-yellow-500" />
              ) : (
                <Moon className="w-5 h-5 text-gray-600" />
              )}
            </button>
          </div>
        </div>
      </header>

      {/* Main content with optional sidebar */}
      <div className="flex">
        {/* History sidebar */}
        {history.length > 0 && (
          <aside className="hidden lg:block w-72 min-h-[calc(100vh-4rem)] border-r border-gray-200/50 dark:border-gray-800/50 p-4 space-y-2 bg-white/50 dark:bg-gray-950/50">
            <h3 className="text-xs font-semibold text-gray-400 dark:text-gray-600 uppercase tracking-wider px-2 mb-3">
              Recent Analyses
            </h3>
            {history.map((item) => (
              <button
                key={item.id}
                onClick={() => onSelectHistory(item)}
                className={`w-full text-left p-3 rounded-xl transition-all duration-200 group
                  ${item.id === activeId
                    ? 'bg-brand-50 dark:bg-brand-500/10 border border-brand-200 dark:border-brand-500/30'
                    : 'hover:bg-gray-100 dark:hover:bg-gray-800/50 border border-transparent'
                  }`}
              >
                <div className="flex items-center gap-2 mb-1">
                  <Globe className="w-3.5 h-3.5 text-gray-400 dark:text-gray-600 flex-shrink-0" />
                  <span className="text-sm font-medium truncate text-gray-800 dark:text-gray-200">
                    {item.domain}
                  </span>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-[10px] text-gray-400 dark:text-gray-600">
                    {new Date(item.analyzed_at).toLocaleTimeString()}
                  </span>
                  <span
                    className={`text-xs font-bold px-1.5 py-0.5 rounded
                      ${item.overall_score >= 70
                        ? 'text-green-600 bg-green-50 dark:bg-green-500/10 dark:text-green-400'
                        : item.overall_score >= 40
                        ? 'text-yellow-600 bg-yellow-50 dark:bg-yellow-500/10 dark:text-yellow-400'
                        : 'text-red-600 bg-red-50 dark:bg-red-500/10 dark:text-red-400'
                      }`}
                  >
                    {item.grade}
                  </span>
                </div>
              </button>
            ))}
          </aside>
        )}

        {/* Main content */}
        <main className="flex-1 max-w-[1400px] mx-auto px-4 md:px-8 py-8">
          {children}
        </main>
      </div>
    </div>
  );
}
