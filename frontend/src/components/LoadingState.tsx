export default function LoadingState() {
  const modules = [
    'Fetching page content...',
    'Analyzing content intelligence...',
    'Running sentiment analysis...',
    'Extracting topics...',
    'Evaluating structure...',
    'Measuring engagement...',
    'Discovering backend exposure...',
    'Detecting technologies...',
    'Auditing SEO...',
    'Checking performance...',
    'Scanning security...',
    'Assessing accessibility...',
  ];

  return (
    <div className="flex flex-col items-center justify-center py-20 animate-in">
      {/* Spinner */}
      <div className="relative mb-8">
        <div className="w-20 h-20 rounded-full border-4 border-gray-200 dark:border-gray-800" />
        <div className="absolute inset-0 w-20 h-20 rounded-full border-4 border-transparent border-t-brand-500 animate-spin" />
        <div className="absolute inset-2 w-16 h-16 rounded-full border-4 border-transparent border-b-purple-500 animate-spin" style={{ animationDirection: 'reverse', animationDuration: '1.5s' }} />
      </div>

      <h3 className="text-xl font-bold text-gray-800 dark:text-gray-200 mb-2">
        Analyzing Website
      </h3>
      <p className="text-sm text-gray-500 dark:text-gray-500 mb-8">
        Running 14 analysis modules in parallel...
      </p>

      {/* Module progress */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-2 max-w-3xl w-full">
        {modules.map((mod, i) => (
          <div
            key={mod}
            className="flex items-center gap-2 px-4 py-2.5 rounded-xl bg-white dark:bg-gray-900/50 border border-gray-200/50 dark:border-gray-800/50"
            style={{ animationDelay: `${i * 0.1}s` }}
          >
            <div className="w-1.5 h-1.5 rounded-full bg-brand-500 animate-pulse" />
            <span className="text-xs text-gray-600 dark:text-gray-400">{mod}</span>
          </div>
        ))}
      </div>
    </div>
  );
}
