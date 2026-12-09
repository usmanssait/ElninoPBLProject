import React from 'react';
import { Layers, ShieldCheck, Target, ArrowRight } from 'lucide-react';
import { MODEL_EVALUATION_SUMMARY } from '../data/modelPredictionData';
import { ModelIntegrityInspector } from './ModelIntegrityInspector';
import { useAppTheme } from '../context/ThemeContext';

export const ModelArchitectureView: React.FC = () => {
  const { isDark } = useAppTheme();

  return (
    <div className={`space-y-4 max-w-[1720px] mx-auto pb-12 w-full overflow-hidden ${isDark ? 'text-[#E8EFEB]' : 'text-[#16221B]'}`}>
      {/* 1. Header Banner */}
      <div
        className={`border rounded-2xl p-4 sm:p-5 shadow-xs ${
          isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
        }`}
      >
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
          <div className="space-y-1">
            <div className="flex items-center gap-2 text-xs font-mono">
              <span className={`font-semibold uppercase tracking-wider ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
                Model Architecture
              </span>
              <span aria-hidden="true" className={isDark ? 'text-[#3E5146]' : 'text-[#889B8F]'}>·</span>
              <span className={isDark ? 'text-[#7A9187]' : 'text-[#526458]'}>Multi-Crop Spatiotemporal Deep Learning</span>
            </div>
            <h1 className={`text-xl sm:text-2xl font-bold tracking-tight font-serif ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
              Multi-Crop Spatiotemporal CNN-LSTM Network (PyTorch)
            </h1>
            <p className={`text-xs max-w-3xl leading-relaxed ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
              Extracts spatial crop canopy features from Sentinel-2 satellite imagery using a 2D-CNN, fuses them with IMD rainfall, rainfall departure %, NOAA ONI SST anomalies, pixel coverage, and one-hot crop identity (Rice, Soybean, Cotton, Bajra, Jowar, Tur), and models temporal sequence dynamics with a Bidirectional LSTM to predict Kharif crop failure.
            </p>
          </div>

          <div className="flex items-center gap-2 font-mono text-xs shrink-0">
            <span
              className={`px-3 py-1.5 rounded-xl border font-bold shadow-xs ${
                isDark
                  ? 'bg-[#0E241C] border-[#183B2B] text-[#22C55E]'
                  : 'bg-[#EEF1EA] border-[#CBD3C5] text-[#15803D]'
              }`}
            >
              17,449 Trainable Parameters (PyTorch Verified)
            </span>
          </div>
        </div>
      </div>

      {/* 2. Visual Pipeline Flow Diagram - Responsive Grid */}
      <div
        className={`border rounded-2xl p-4 sm:p-5 shadow-xs space-y-4 w-full overflow-hidden ${
          isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
        }`}
      >
        <div className={`flex items-center justify-between border-b pb-3 flex-wrap gap-2 ${isDark ? 'border-[#14261F]' : 'border-[#CBD3C5]'}`}>
          <h3 className={`text-sm font-bold flex items-center gap-2 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
            <Layers className={`w-4 h-4 ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`} />
            <span>Multi-Crop Spatiotemporal Tensor Transformation Pipeline</span>
          </h3>
          <span className={`text-xs font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
            Batch: B · Temporal Steps: T = 6 (Bi-weekly June 1 – August 31)
          </span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 w-full">
          {/* Stage 1 */}
          <div
            className={`p-4 rounded-xl border flex flex-col justify-between shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <div>
              <div className={`text-[10px] font-mono uppercase font-semibold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
                Stage 1: Multi-Modal Inputs
              </div>
              <h4 className={`text-sm font-bold mt-1 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                Satellite &amp; Climate + Crop
              </h4>
              <div className="mt-3 space-y-2 text-xs font-mono">
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>SENTINEL-2 SPATIAL TENSOR:</span>
                  <span className={`font-bold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>[B, 6, 8, 32, 32]</span>
                  <span className={`block text-[10px] mt-0.5 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
                    8 channels (B2-4, B8, B11-12, NDVI, NDWI)
                  </span>
                </div>
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>CLIMATE + CROP FEATURE TENSOR:</span>
                  <span className="text-[#38BDF8] font-bold">[B, 6, 10]</span>
                  <span className={`block text-[10px] mt-0.5 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
                    Rainfall, Dep %, ONI, Coverage, 6 Crop Flags
                  </span>
                </div>
              </div>
            </div>
            <div className={`mt-3 pt-2 border-t flex items-center justify-between text-[11px] font-mono ${isDark ? 'border-[#14261F] text-[#7A9187]' : 'border-[#CBD3C5] text-[#526458]'}`}>
              <span>Step 1 of 4</span>
              <ArrowRight className={`w-3.5 h-3.5 ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`} />
            </div>
          </div>

          {/* Stage 2 */}
          <div
            className={`p-4 rounded-xl border flex flex-col justify-between shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <div>
              <div className={`text-[10px] font-mono uppercase font-semibold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
                Stage 2: Spatial Encoder
              </div>
              <h4 className={`text-sm font-bold mt-1 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                2D-CNN + BN (4,728 params)
              </h4>
              <div className={`mt-3 space-y-1.5 text-[11px] font-mono ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
                <div className={`p-2 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  Conv2d(8&rarr;16, 3x3) + BN + MaxPool (1,200 params)
                </div>
                <div className={`p-2 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  Conv2d(16&rarr;24, 3x3) + BN + MaxPool (3,528 params)
                </div>
                <div className={`p-2 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  AdaptiveAvgPool2d((1, 1)) + Flatten
                </div>
                <div className={`p-2 rounded-lg border font-bold ${isDark ? 'bg-[#091410] border-[#14261F] text-[#22C55E]' : 'bg-[#EEF1EA] border-[#CBD3C5] text-[#15803D]'}`}>
                  Spatial Vector: [B, 6, 24]
                </div>
              </div>
            </div>
            <div className={`mt-3 pt-2 border-t flex items-center justify-between text-[11px] font-mono ${isDark ? 'border-[#14261F] text-[#7A9187]' : 'border-[#CBD3C5] text-[#526458]'}`}>
              <span>Step 2 of 4</span>
              <ArrowRight className={`w-3.5 h-3.5 ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`} />
            </div>
          </div>

          {/* Stage 3 */}
          <div
            className={`p-4 rounded-xl border flex flex-col justify-between shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <div>
              <div className={`text-[10px] font-mono uppercase font-semibold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
                Stage 3: Sequence Core
              </div>
              <h4 className={`text-sm font-bold mt-1 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                BiLSTM (11,520 params)
              </h4>
              <div className="mt-3 space-y-2 text-xs font-mono">
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>TIME-STEP FUSED TENSOR:</span>
                  <span className={`font-bold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>[B, 6, 34]</span>
                  <span className={`block text-[10px] mt-0.5 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
                    24 spatial + 10 climate/crop features
                  </span>
                </div>
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>1-LAYER BiLSTM HIDDEN:</span>
                  <span className={`font-bold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>[B, 48]</span>
                  <span className={`block text-[10px] mt-0.5 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
                    hidden=24 bidirectional (24x2)
                  </span>
                </div>
              </div>
            </div>
            <div className={`mt-3 pt-2 border-t flex items-center justify-between text-[11px] font-mono ${isDark ? 'border-[#14261F] text-[#7A9187]' : 'border-[#CBD3C5] text-[#526458]'}`}>
              <span>Step 3 of 4</span>
              <ArrowRight className={`w-3.5 h-3.5 ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`} />
            </div>
          </div>

          {/* Stage 4 */}
          <div
            className={`p-4 rounded-xl border flex flex-col justify-between shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'
            }`}
          >
            <div>
              <div className={`text-[10px] font-mono uppercase font-semibold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
                Stage 4: Prediction Head
              </div>
              <h4 className={`text-sm font-bold mt-1 ${isDark ? 'text-white' : 'text-[#16221B]'}`}>
                Classification Head (1,201 params)
              </h4>
              <div className="mt-3 space-y-2 text-xs font-mono">
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>DENSE PROJECTION:</span>
                  <span className={`block ${isDark ? 'text-[#A3B8AF]' : 'text-[#3E5146]'}`}>Linear(48&rarr;24) + ReLU + Dropout(0.30)</span>
                  <span className={`block ${isDark ? 'text-[#A3B8AF]' : 'text-[#3E5146]'}`}>Linear(24&rarr;1) Logits</span>
                </div>
                <div className={`p-2.5 rounded-lg border ${isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#EEF1EA] border-[#CBD3C5]'}`}>
                  <span className={`block text-[10px] font-bold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>MODEL OUTPUT:</span>
                  <span className={`font-bold text-xs ${isDark ? 'text-white' : 'text-[#16221B]'}`}>Crop-Failure Probability</span>
                  <span className={`block text-[10px] mt-0.5 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>Sigmoid P(failure) &isin; [0, 1]</span>
                </div>
              </div>
            </div>
            <div className={`mt-3 pt-2 border-t flex items-center justify-between text-[11px] font-mono font-bold ${isDark ? 'border-[#14261F] text-[#22C55E]' : 'border-[#CBD3C5] text-[#15803D]'}`}>
              <span>Final Output</span>
              <span>P &isin; [0, 1]</span>
            </div>
          </div>
        </div>
      </div>

      {/* 3. Viva Explanations: Temporal Cutoff & Loss Function */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div
          className={`p-4 sm:p-5 rounded-2xl border space-y-3 shadow-xs ${
            isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
          }`}
        >
          <div className={`flex items-center gap-2 text-xs font-mono font-semibold ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`}>
            <ShieldCheck className={`w-4 h-4 ${isDark ? 'text-[#22C55E]' : 'text-[#15803D]'}`} />
            <span>TEMPORAL CUTOFF &amp; LEAD TIME</span>
          </div>
          <h4 className={`text-base font-bold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>August 31 In-Season Horizon</h4>
          <p className={`text-xs leading-relaxed ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
            The model stops accepting data on <strong className={isDark ? 'text-white' : 'text-[#16221B]'}>August 31</strong> of each Kharif season. Harvest yields (October–November) and post-August rains are excluded during inference.
          </p>
          <div
            className={`p-3.5 rounded-xl border text-xs font-mono space-y-1.5 shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F] text-[#7A9187]' : 'bg-[#EEF1EA] border-[#CBD3C5] text-[#526458]'
            }`}
          >
            <div className="flex justify-between">
              <span>Input Observation Window:</span>
              <span className={`font-semibold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>June 1 – August 31 (6 Windows)</span>
            </div>
            <div className="flex justify-between">
              <span>Harvest Timing:</span>
              <span className={`font-semibold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>October – November</span>
            </div>
            <div className="flex justify-between">
              <span>Early Warning Notice:</span>
              <span className="text-[#22C55E] font-bold">60 to 75 Days Advance Warning</span>
            </div>
          </div>
        </div>

        <div
          className={`p-4 sm:p-5 rounded-2xl border space-y-3 shadow-xs ${
            isDark ? 'bg-[#091410] border-[#14261F]' : 'bg-[#E5EAE0] border-[#CBD3C5]'
          }`}
        >
          <div className="flex items-center gap-2 text-xs font-mono text-amber-500 font-semibold">
            <Target className="w-4 h-4 text-amber-500" />
            <span>CLASS IMBALANCE &amp; LOSS FUNCTION</span>
          </div>
          <h4 className={`text-base font-bold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>Weighted BCEWithLogitsLoss</h4>
          <p className={`text-xs leading-relaxed ${isDark ? 'text-[#7A9187]' : 'text-[#526458]'}`}>
            Crop failures are a minority class (18.8% of district-seasons in the multi-crop dataset, and 13.3% in the rice-only set). The training pipeline computes dynamic positive class weighting (negative / positive count) to penalize missed crop failures.
          </p>
          <div
            className={`p-3.5 rounded-xl border text-xs font-mono space-y-1.5 shadow-2xs ${
              isDark ? 'bg-[#060D0A] border-[#14261F] text-[#7A9187]' : 'bg-[#EEF1EA] border-[#CBD3C5] text-[#526458]'
            }`}
          >
            <div className={`font-semibold ${isDark ? 'text-white' : 'text-[#16221B]'}`}>Loss Formulation:</div>
            <div className={`font-mono font-medium ${isDark ? 'text-[#A3B8AF]' : 'text-[#3E5146]'}`}>
              BCEWithLogitsLoss(pos_weight = neg_count / pos_count)
            </div>
            <div className={`text-[10px] mt-1 ${isDark ? 'text-[#7A9187]' : 'text-[#718277]'}`}>
              Final training loss converged from {MODEL_EVALUATION_SUMMARY.lossFirstLast[0].toFixed(3)} down to {MODEL_EVALUATION_SUMMARY.lossFirstLast[1].toFixed(3)}.
            </div>
          </div>
        </div>
      </div>

      {/* 4. Model Integrity & Parameter Diagnostics */}
      <ModelIntegrityInspector />
    </div>
  );
};
