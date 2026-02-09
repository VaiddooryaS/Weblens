import { HelpCircle } from 'lucide-react';
import React, { useState, useEffect } from 'react';
import { createPortal } from 'react-dom';

interface HelpIconProps {
  title: string;
  description: string;
  ranges?: { [key: string]: string };
  lowMeans?: string;
  highMeans?: string;
  actionable?: string;
  size?: 'sm' | 'md' | 'lg';
  position?: 'top' | 'bottom' | 'left' | 'right';
}

export default function HelpIcon({
  title,
  description,
  ranges,
  lowMeans,
  highMeans,
  actionable,
  size = 'sm',
  position = 'top',
}: HelpIconProps) {
  const [isOpen, setIsOpen] = useState(false);
  const [tooltipPosition, setTooltipPosition] = useState({ top: 0, left: 0 });
  const buttonRef = React.useRef<HTMLButtonElement>(null);
  const [mounted, setMounted] = useState(false);

  useEffect(() => {
    setMounted(true);
    return () => setMounted(false);
  }, []);

  const sizeClasses = {
    sm: 'w-4 h-4',
    md: 'w-5 h-5',
    lg: 'w-6 h-6',
  };

  const handleClick = (e: React.MouseEvent) => {
    e.stopPropagation();
    
    if (!buttonRef.current) return;
    
    // Recalculate position on every click
    const rect = buttonRef.current.getBoundingClientRect();
    const tooltipWidth = 320; // 20rem
    
    let top = 0;
    let left = 0;
    
    // Horizontal positioning - center on the button
    left = rect.left + (rect.width / 2) - (tooltipWidth / 2);
    
    // Ensure tooltip doesn't go off screen horizontally
    if (left < 10) left = 10;
    if (left + tooltipWidth > window.innerWidth - 10) {
      left = window.innerWidth - tooltipWidth - 10;
    }
    
    // Vertical positioning
    const spaceBelow = window.innerHeight - rect.bottom;
    const spaceAbove = rect.top;
    
    // Prefer placement based on prop, but switch if no space
    // Simple logic: If strict top requested and space > 350, go top.
    // Otherwise prefer bottom unless bottom is also tight (< 350) and top has more space.
    
    let useBottom = true; // Default to showing below the element
    
    if (position === 'top' && spaceAbove > 350) {
      useBottom = false;
    } else if (spaceBelow < 350 && spaceAbove > spaceBelow) {
      useBottom = false;
    }
    
    if (useBottom) {
      top = rect.bottom + 10;
    } else {
      // For top positioning, we need to know height. 
      // Since we don't, we can use bottom CSS property if we weren't using fixed top/left coordinates.
      // But let's estimate or just use bottom-anchored style if we could. 
      // Actually, standard fixed positioning with 'bottom' style is better for 'top' placement
      // to avoid height calculation issues. 
      // But our state value structure is {top, left}. 
      // Let's use negative top to signal "use bottom styling"
      top = -1; 
    }
    
    setTooltipPosition({ 
      top, 
      left,
      // Pass extra data for reverse positioning 
      bottom: window.innerHeight - rect.top + 10 
    } as any);
    
    setIsOpen(!isOpen);
  };

  // Close on scroll to prevent detached tooltips
  useEffect(() => {
    if (!isOpen) return;
    const handleScroll = () => setIsOpen(false);
    window.addEventListener('scroll', handleScroll, true);
    return () => window.removeEventListener('scroll', handleScroll, true);
  }, [isOpen]);

  const tooltipContent = (
    <>
      <div
        className="fixed inset-0 z-[9998] bg-transparent"
        onClick={(e) => {
          e.stopPropagation();
          setIsOpen(false);
        }}
      />
      
      <div
        className="fixed z-[9999] w-80 max-w-sm animate-in fade-in zoom-in-95 duration-200"
        style={{
            left: `${tooltipPosition.left}px`,
            top: (tooltipPosition as any).top !== -1 ? `${tooltipPosition.top}px` : undefined,
            bottom: (tooltipPosition as any).top === -1 ? `${(tooltipPosition as any).bottom}px` : undefined,
        }}
        onClick={(e) => e.stopPropagation()}
      >
        <div className="bg-white/95 dark:bg-gray-900/95 backdrop-blur-sm p-4 shadow-2xl rounded-xl border border-gray-200 dark:border-gray-700">
          <div className="flex items-start gap-2 mb-3">
            <HelpCircle className="w-5 h-5 text-brand-500 dark:text-brand-400 flex-shrink-0 mt-0.5" />
            <h4 className="font-bold text-gray-900 dark:text-white text-sm">
              {title}
            </h4>
          </div>

          <p className="text-xs text-gray-700 dark:text-gray-300 mb-3 leading-relaxed">
            {description}
          </p>

          {ranges && Object.keys(ranges).length > 0 && (
            <div className="mb-3">
              <p className="text-xs font-semibold text-gray-600 dark:text-gray-400 mb-2">
                📊 Value Ranges:
              </p>
              <div className="space-y-1">
                {Object.entries(ranges).map(([range, meaning]) => (
                  <div
                    key={range}
                    className="text-xs flex items-start gap-2 bg-gray-50 dark:bg-gray-800/50 rounded px-2 py-1"
                  >
                    <span className="font-mono text-brand-600 dark:text-brand-400 font-semibold min-w-[60px]">
                      {range}
                    </span>
                    <span className="text-gray-700 dark:text-gray-300">
                      {meaning}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}

          {(lowMeans || highMeans) && (
            <div className="mb-3 space-y-2">
              {lowMeans && (
                <div className="text-xs">
                  <span className="font-semibold text-red-600 dark:text-red-400">
                    ⬇️ Low Values:
                  </span>
                  <p className="text-gray-700 dark:text-gray-300 mt-1">{lowMeans}</p>
                </div>
              )}
              {highMeans && (
                <div className="text-xs">
                  <span className="font-semibold text-green-600 dark:text-green-400">
                    ⬆️ High Values:
                  </span>
                  <p className="text-gray-700 dark:text-gray-300 mt-1">{highMeans}</p>
                </div>
              )}
            </div>
          )}

          {actionable && (
            <div className="border-t border-gray-200 dark:border-gray-700 pt-3">
              <p className="text-xs font-semibold text-brand-600 dark:text-brand-400 mb-1">
                💡 Actionable Tip:
              </p>
              <p className="text-xs text-gray-700 dark:text-gray-300 leading-relaxed">
                {actionable}
              </p>
            </div>
          )}
        </div>
      </div>
    </>
  );

  return (
    <div className="relative inline-block">
      <button
        ref={buttonRef}
        type="button"
        className="inline-flex items-center justify-center rounded-full hover:bg-brand-100 dark:hover:bg-brand-900/20 transition-colors p-1 group"
        onClick={handleClick}
        aria-label={`Help for ${title}`}
      >
        <HelpCircle
          className={`${sizeClasses[size]} text-gray-400 group-hover:text-brand-500 dark:group-hover:text-brand-400 transition-colors`}
        />
      </button>

      {isOpen && mounted && createPortal(tooltipContent, document.body)}
    </div>
  );
}
