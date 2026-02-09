import { Info } from 'lucide-react';
import type { ReactNode } from 'react';

interface Props {
  content: string;
  children: ReactNode;
  position?: 'top' | 'bottom' | 'left' | 'right';
}

export default function InsightTooltip({ content, children, position = 'top' }: Props) {
  if (!content) return <>{children}</>;

  const positionClasses = {
    top: 'bottom-full left-1/2 -translate-x-1/2 mb-3',
    bottom: 'top-full left-1/2 -translate-x-1/2 mt-3',
    left: 'right-full top-1/2 -translate-y-1/2 mr-3',
    right: 'left-full top-1/2 -translate-y-1/2 ml-3',
  };

  return (
    <div className="tooltip-wrapper inline-block">
      {children}
      <div className={`tooltip-content ${positionClasses[position]}`}>
        <div className="flex gap-2">
          <Info className="w-4 h-4 text-brand-500 flex-shrink-0 mt-0.5" />
          <div>
            <p className="text-xs font-semibold text-brand-600 dark:text-brand-400 mb-1">
              💡 Insight
            </p>
            <p className="text-xs leading-relaxed">{content}</p>
          </div>
        </div>
      </div>
    </div>
  );
}
