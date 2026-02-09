import { Info } from 'lucide-react';
import { useState } from 'react';
import HelpIcon from './HelpIcon';
import { getSectionHelp } from '../data/MetricDefinitions';

interface SectionHeaderProps {
  title: string;
  icon?: string;
  sectionKey?: string;
}

export default function SectionHeader({ title, icon, sectionKey }: SectionHeaderProps) {
  const [showHelp, setShowHelp] = useState(false);
  const sectionHelp = sectionKey ? getSectionHelp(sectionKey) : null;

  return (
    <div className="mb-6">
      <div className="flex items-center gap-2 mb-3">
        {icon && <span className="text-xl">{icon}</span>}
        <h3 className="text-lg font-bold text-gray-900 dark:text-white">{title}</h3>
        {sectionHelp && (
          <button
            type="button"
            onClick={() => setShowHelp(!showHelp)}
            className="inline-flex items-center justify-center rounded-full hover:bg-brand-100 dark:hover:bg-brand-900/20 transition-colors p-1"
            aria-label={`Toggle help for ${title}`}
          >
            <Info className="w-5 h-5 text-brand-500 dark:text-brand-400" />
          </button>
        )}
      </div>

      {showHelp && sectionHelp && (
        <div className="glass-card p-4 border-l-4 border-brand-500 mb-4 animate-in fade-in duration-200">
          <p className="text-sm text-gray-700 dark:text-gray-300 mb-3">
            {sectionHelp.description}
          </p>
          <div>
            <p className="text-xs font-semibold text-brand-600 dark:text-brand-400 mb-2">
              🔍 What to Look For:
            </p>
            <ul className="space-y-1">
              {sectionHelp.what_to_look_for.map((item, index) => (
                <li
                  key={index}
                  className="text-xs text-gray-700 dark:text-gray-300 flex items-start gap-2"
                >
                  <span className="text-brand-500 mt-0.5">•</span>
                  <span>{item}</span>
                </li>
              ))}
            </ul>
          </div>
        </div>
      )}
    </div>
  );
}
