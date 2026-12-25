# Risk Register (PA2, Component C)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
**Cost Basis Note:** Monetary impacts are modeled as equivalent engineering rework/delay cost in USD using a synthetic academic planning rate of **$25/hour** (source: *Internal Capstone Planning Assumption, SE2401, 2026* — clearly marked as a non-market estimate; replace with an official departmental/billing rate if required by your supervisor).

## Risk Register Table

| ID | Risk | Cause | Consequence | Prob. (p) | Impact (h) | Cost Impact ($) | Financial Estimate (`p * $`) | Owner |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| R-1 | INT8 quantization accuracy drop on stairs/doors | Calibration set lacks low-light or stair angles | Missed hazards (`mAP@0.5 < 0.70`) or rework | 0.40 | 16 | $400 | **$160.00** | Nargiz Mnaidarova |
| R-2 | OCR latency exceeds real-time budget | Running PP-OCRv3 outside strict ROI gating | Frame drops, `NFR-1` (`< 300 ms`) violation | 0.35 | 12 | $300 | **$105.00** | Yerassyl Dildabek |
| R-3 | Corridor lighting & motion blur degrade detections | Dim hallways and walking shake (`< 1/30 s`) | High false-alarm rate or missed obstacles | 0.45 | 14 | $350 | **$157.50** | Nargiz Mnaidarova |
| R-4 | Insufficient labeled indoor dataset for `stairs`/`sign` | Limited access to annotated corridor images | Class imbalance, weak generalization | 0.30 | 18 | $450 | **$135.00** | Yerassyl Dildabek |
| R-5 | Audio alert fatigue from duplicate warnings | Missing cooldown or priority queue tuning | User ignores critical hazard prompts | 0.25 | 8 | $200 | **$50.00** | Nargiz Mnaidarova |
| R-6 | Unreproducible edge runtime / dependency drift | Unpinned Python/TFLite/ONNX versions | PoC fails to run during design review | 0.20 | 10 | $250 | **$50.00** | Yerassyl Dildabek |
| R-7 | Accidental disk/network leakage of camera frames | Debug logging left enabled in pipeline | Privacy violation (`NFR-5` fail) | 0.15 | 12 | $300 | **$45.00** | Yerassyl Dildabek |
| R-8 | Team schedule slip due to two-person load | Underestimated quantization & annotation effort | Missed `Must` MVP items before MTR/defense | 0.30 | 12 | $300 | **$90.00** | Nargiz Mnaidarova |

## Detailed Response Plans (Top 3 Most Serious Risks)

### R-1: INT8 Quantization Accuracy Drop on Stairs/Doors (Owner: Nargiz Mnaidarova)
* **Trigger:** Post-quantization validation shows `mAP@0.5` drops by `> 0.05` vs. FP32 or falls below `0.70` on `stairs`/`door`.
* **Action:** Expand calibration subset with representative indoor lighting/angles, apply QAT/selective layer fallback (keep sensitive head layers in FP16), and re-run `TC-FR-08`.

### R-3: Corridor Lighting & Motion Blur Degradation (Owner: Nargiz Mnaidarova)
* **Trigger:** False-alarm rate spikes or frame sharpness drops below Variance-of-Laplacian threshold in dim test clips.
* **Action:** Enable deterministic preprocessing gating (`FR-11`), tune confidence thresholds per lighting regime, and report degraded frames honestly in evaluation logs.

### R-4: Insufficient Labeled Indoor Dataset for `stairs`/`sign` (Owner: Yerassyl Dildabek)
* **Trigger:** Fewer than target annotated samples per class by sprint checkpoint, causing `mAP@0.5 < 0.70`.
* **Action:** Combine approved public indoor subsets with targeted augmentation (brightness, crop, mild blur) and narrow MVP class scope if needed (`G` scope-reduction rule).
