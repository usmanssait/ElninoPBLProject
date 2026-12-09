import React from 'react';
import { DistrictChoropleth } from '../components/map/DistrictChoropleth';
import { YearSelect } from '../components/common/YearSelect';
import { CropSelect } from '../components/common/CropSelect';
import { useDashboard } from '../context/DashboardContext';
import { useAppTheme } from '../context/ThemeContext';
import { SUPPORTED_MODEL_YEARS, isModelSupportedYear } from '../data/modelPredictionData';
import { ShieldAlert, CheckCircle2, Layers } from 'lucide-react';

export const ModelPredictionsPage: React.FC = () => {
  const {
    selectedYear,
    setSelectedYear,
    selectedCrop,
    cropYearStr,
    inSeasonModelPredictions,
    selectedDistrictId,
    setSelectedDistrictId,
    monitoredDistrictsForCrop,
  } = useDashboard();
  const { isDark } = useAppTheme();

  // Auto-switch to supported date if currently on an unavailable year
  React.useEffect(() => {
    if (!SUPPORTED_MODEL_YEARS.includes(selectedYear)) {
      setSelectedYear(2020);
    }
  }, [selectedYear, setSelectedYear]);

  const isSupported = isModelSupportedYear(selectedYear);

  const readyDistricts = monitoredDistrictsForCrop.filter(
    d => inSeasonModelPredictions[d.id]?.predictionStatus === 'READY'
  );
  const failureCount = readyDistricts.filter(
    d => inSeasonModelPredictions[d.id]?.isFailure === true
  ).length;
  const resilientCount = readyDistricts.length - failureCount;

  return (
    <div className={`space-y-4 max-w-[1720px] mx-auto ${isDark ? 'text-[#E8EFEB]' : 'text-[#16221B]'}`}>
      {/* Header */}
      <div
        className={`flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b ${
          isDark ? 'border-[#14261F]' : 'border-[#CBD3C5]'
        }`}
      >
        <div>
          <div className="flex items-center gap-2 flex-wrap">
            <h1
              className={`text-xl sm:text-2xl font-bold tracking-tight font-serif ${
                isDark ? 'text-white' : 'text-[#16221B]'
              }`}
            >
              CNN-LSTM Spatiotemporal In-Season Predictions
            </h1>
            <span
              className={`px-2 py-0.5 rounded text-[10px] font-mono font-bold border ${
                isDark
                  ? 'bg-[#0E241C] text-[#22C55E] border-[#183B2B]'
                  : 'bg-[#D6EEDD] text-[#15803D] border-[#CBD3C5]'
              }`}
            >
              All-Kharif Multi-Crop Model (17,449 params)
            </span>
          </div>
          <p className={`text-xs mt-0.5 font-medium ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
            Trained PyTorch compact CNN-BiLSTM network evaluated across all Kharif crops (Rice, Soybean, Cotton, Bajra, Jowar, Tur) and Sentinel-2 monitored districts
          </p>
        </div>

        {/* Filters: Crop Selector + Year Selector (2019–2022) */}
        <div className="flex items-center gap-2 flex-wrap">
          <CropSelect />
          <YearSelect years={SUPPORTED_MODEL_YEARS} />
        </div>
      </div>

      {/* Active Model Inference Bar */}
      <div
        className={`px-4 py-2.5 rounded-xl border flex items-center justify-between gap-3 text-xs font-mono shadow-2xs ${
          isDark
            ? 'bg-[#091410] border-[#14261F] text-[#A3B8AF]'
            : 'bg-[#EEF1EA] border-[#CBD3C5] text-[#16221B]'
        }`}
      >
        <div className="flex items-center gap-2.5">
          <span className="w-2.5 h-2.5 rounded-full bg-[#22C55E] shrink-0 animate-pulse" />
          <span>
            <strong className={isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}>
              Model Predictions (Kharif {cropYearStr} — {selectedCrop === 'ALL' ? 'All Kharif Crops Composite' : selectedCrop}):
            </strong>{' '}
            Generated from the trained PyTorch checkpoint (<code className={`font-bold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>crop_failure_model.pt</code>). Uses 6 bi-weekly 8-band Sentinel-2 patches (<code className="font-mono">[B, 6, 8, 32, 32]</code>) and a 10-dimensional temporal vector (IMD rainfall, departure %, ONI anomaly, coverage, and crop one-hot encoding).
          </span>
        </div>
      </div>

      {/* 3 Metric Pills */}
      {isSupported && (
        <div className="grid grid-cols-1 sm:grid-cols-3 gap-3">
          <div
            className={`p-3.5 rounded-xl border flex items-center justify-between shadow-xs ${
              isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
            }`}
          >
            <div>
              <span className={`text-[11px] font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
                Monitored In-Season ({selectedCrop})
              </span>
              <div className={`text-xl font-bold font-mono mt-0.5 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                {readyDistricts.length} Districts
              </div>
            </div>
            <Layers className="w-5 h-5 text-[#38BDF8]" />
          </div>

          <div
            className={`p-3.5 rounded-xl border flex items-center justify-between shadow-xs ${
              isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
            }`}
          >
            <div>
              <span className={`text-[11px] font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
                Model Predicted Failure
              </span>
              <div className={`text-xl font-bold font-mono mt-0.5 ${isDark ? 'text-[#F87171]' : 'text-[#DC2626]'}`}>
                {failureCount} Districts
              </div>
            </div>
            <ShieldAlert className="w-5 h-5 text-[#DC2626]" />
          </div>

          <div
            className={`p-3.5 rounded-xl border flex items-center justify-between shadow-xs ${
              isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
            }`}
          >
            <div>
              <span className={`text-[11px] font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
                Model Predicted Resilient
              </span>
              <div className={`text-xl font-bold font-mono mt-0.5 ${isDark ? 'text-[#4ADE80]' : 'text-[#16A34A]'}`}>
                {resilientCount} Districts
              </div>
            </div>
            <CheckCircle2 className="w-5 h-5 text-[#16A34A]" />
          </div>
        </div>
      )}

      {/* Grid: Map + District Predictions Table */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
        <div className="lg:col-span-7">
          <DistrictChoropleth
            mode="model_pred"
            title={`CNN-LSTM In-Season Risk Map — Kharif ${cropYearStr} (${selectedCrop})`}
            heightClass="min-h-[480px] sm:min-h-[520px]"
          />
        </div>

        {/* Prediction Data Ledger */}
        <div
          className={`lg:col-span-5 rounded-2xl border p-4 sm:p-5 shadow-xs space-y-3 ${
            isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
          }`}
        >
          <div className={`flex items-center justify-between pb-2 border-b ${isDark ? 'border-[#14261F]' : 'border-[#CBD3C5]'}`}>
            <h3 className={`text-sm font-bold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>Neural Output Ledger</h3>
            <span className={`text-[10px] font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
              {readyDistricts.length} Monitored &middot; {selectedCrop}
            </span>
          </div>

          <div
            className={`overflow-x-auto max-h-[460px] rounded-xl border ${
              isDark ? 'bg-[#060D0A] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <table className="w-full text-left text-xs font-mono">
              <thead
                className={`sticky top-0 border-b ${
                  isDark
                    ? 'bg-[#060D0A] text-[#7A9187] border-[#14261F]'
                    : 'bg-[#EEF1EA] text-[#526458] border-[#CBD3C5]'
                }`}
              >
                <tr>
                  <th className="py-2 px-2.5 font-sans font-semibold">District</th>
                  <th className="py-2 px-2 text-right">Risk Score</th>
                  <th className="py-2 px-2 text-right">Category</th>
                  <th className="py-2 px-2 text-right">Patches</th>
                </tr>
              </thead>
              <tbody className={`divide-y ${isDark ? 'divide-[#14261F]' : 'divide-[#CBD3C5]'}`}>
                {monitoredDistrictsForCrop.map(d => {
                  const pred = inSeasonModelPredictions[d.id];
                  const isSelected = selectedDistrictId === d.id;
                  const isReady = pred && pred.predictionStatus === 'READY';

                  return (
                    <tr
                      key={d.id}
                      onClick={() => setSelectedDistrictId(d.id)}
                      className={`cursor-pointer transition-colors ${
                        isSelected
                          ? isDark
                            ? 'bg-[#0E241C] font-semibold text-[#22C55E]'
                            : 'bg-[#D6EEDD] font-semibold text-[#15803D]'
                          : isDark
                          ? 'hover:bg-[#0E241C]/40 text-[#E8EFEB]'
                          : 'hover:bg-[#E4E9DF] text-[#16221B]'
                      }`}
                    >
                      <td className={`py-2 px-2.5 font-sans font-medium ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                        {d.name}
                      </td>
                      <td
                        className={`py-2 px-2 text-right tabular-nums ${
                          isDark ? 'text-[#E8EFEB]' : 'text-[#16221B]'
                        }`}
                      >
                        {isReady && pred.failureProbability !== null
                          ? pred.failureProbability.toFixed(3)
                          : '—'}
                      </td>
                      <td className="py-2 px-2 text-right">
                        <span
                          className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                            !isReady
                              ? isDark
                                ? 'bg-[#091410] text-[#7A9187] border border-[#14261F]'
                                : 'bg-[#EEF1EA] text-[#718277] border border-[#CBD3C5]'
                              : pred.riskCategory === 'High'
                              ? isDark
                                ? 'bg-[#351214] text-[#F87171] border border-[#602022]'
                                : 'bg-[#FEE2E2] text-[#DC2626] border border-[#FECACA]'
                              : pred.riskCategory === 'Moderate'
                              ? isDark
                                ? 'bg-[#352A12] text-amber-300 border border-[#604D20]'
                                : 'bg-[#FEF3C7] text-amber-800 border border-[#FDE68A]'
                              : isDark
                              ? 'bg-[#0E2E1E] text-[#4ADE80] border border-[#1A4C32]'
                              : 'bg-[#DCFCE7] text-[#16A34A] border border-[#BBF7D0]'
                          }`}
                        >
                          {isReady ? pred.riskCategory : 'Unmonitored'}
                        </span>
                      </td>
                      <td className={`py-2 px-2 text-right tabular-nums ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
                        {pred?.provenance?.sampledLocations ?? '—'}
                      </td>
                    </tr>
                  );
                })}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  );
};
