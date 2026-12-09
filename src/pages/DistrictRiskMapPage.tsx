import React, { useState } from 'react';
import { DistrictChoropleth } from '../components/map/DistrictChoropleth';
import { YearSelect } from '../components/common/YearSelect';
import { DistrictDetailPanel } from '../components/panels/DistrictDetailPanel';
import { useDashboard } from '../context/DashboardContext';
import { useAppTheme } from '../context/ThemeContext';
import { CloudRain, Sprout, ShieldAlert } from 'lucide-react';

export const DistrictRiskMapPage: React.FC = () => {
  const { cropYearStr } = useDashboard();
  const { isDark } = useAppTheme();
  const [mapLayer, setMapLayer] = useState<'historical' | 'rainfall' | 'yield'>('historical');

  return (
    <div className={`space-y-4 max-w-[1720px] mx-auto ${isDark ? 'text-[#E8EFEB]' : 'text-[#16221B]'}`}>
      {/* Page Header */}
      <div
        className={`flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b ${
          isDark ? 'border-[#14261F]' : 'border-[#CBD3C5]'
        }`}
      >
        <div>
          <h1
            className={`text-xl sm:text-2xl font-bold tracking-tight font-serif ${
              isDark ? 'text-white' : 'text-[#16221B]'
            }`}
          >
            District Risk Map
          </h1>
          <p className={`text-xs mt-0.5 font-medium ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
            Maharashtra district choropleth map across Kharif seasons with layers for crop failure events, IMD rainfall, and harvest yield
          </p>
        </div>

        <div className="flex items-center gap-3 flex-wrap">
          {/* Layer Switcher */}
          <div
            className={`flex items-center p-1 rounded-xl shadow-xs border ${
              isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <button
              onClick={() => setMapLayer('historical')}
              className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono font-medium rounded-lg transition-all cursor-pointer ${
                mapLayer === 'historical'
                  ? isDark
                    ? 'bg-[#0E241C] text-[#22C55E] border border-[#22C55E]/40 font-bold shadow-xs'
                    : 'bg-[#D6EEDD] text-[#15803D] border border-[#7BC496] font-bold shadow-xs'
                  : isDark
                  ? 'text-[#7A9187] hover:text-white'
                  : 'text-[#526458] hover:text-[#16221B]'
              }`}
            >
              <ShieldAlert className="w-3.5 h-3.5" />
              <span>Failure Events</span>
            </button>
            <button
              onClick={() => setMapLayer('rainfall')}
              className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono font-medium rounded-lg transition-all cursor-pointer ${
                mapLayer === 'rainfall'
                  ? isDark
                    ? 'bg-[#0E241C] text-[#22C55E] border border-[#22C55E]/40 font-bold shadow-xs'
                    : 'bg-[#D6EEDD] text-[#15803D] border border-[#7BC496] font-bold shadow-xs'
                  : isDark
                  ? 'text-[#7A9187] hover:text-white'
                  : 'text-[#526458] hover:text-[#16221B]'
              }`}
            >
              <CloudRain className="w-3.5 h-3.5" />
              <span>IMD Rainfall</span>
            </button>
            <button
              onClick={() => setMapLayer('yield')}
              className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-mono font-medium rounded-lg transition-all cursor-pointer ${
                mapLayer === 'yield'
                  ? isDark
                    ? 'bg-[#0E241C] text-[#22C55E] border border-[#22C55E]/40 font-bold shadow-xs'
                    : 'bg-[#D6EEDD] text-[#15803D] border border-[#7BC496] font-bold shadow-xs'
                  : isDark
                  ? 'text-[#7A9187] hover:text-white'
                  : 'text-[#526458] hover:text-[#16221B]'
              }`}
            >
              <Sprout className="w-3.5 h-3.5" />
              <span>DES Yield</span>
            </button>
          </div>

          <YearSelect />
        </div>
      </div>

      {/* Main Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
        <div className="lg:col-span-8 space-y-4">
          <DistrictChoropleth
            mode={mapLayer}
            title={
              mapLayer === 'historical'
                ? `Observed Crop Failure Events — Kharif ${cropYearStr}`
                : mapLayer === 'rainfall'
                ? `IMD Kharif Monsoon Rainfall Distribution — ${cropYearStr}`
                : `DES Rice Yield Distribution (t/ha) — ${cropYearStr}`
            }
            heightClass="min-h-[520px] sm:min-h-[580px]"
          />
        </div>

        <div className="lg:col-span-4 space-y-4">
          <DistrictDetailPanel />
        </div>
      </div>
    </div>
  );
};
