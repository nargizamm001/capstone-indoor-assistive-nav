# Product Backlog (PA2, Component B)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
**Prioritization Method:** MoSCoW (`Must` = MVP, `Should` = post-MVP core, `Could` = nice-to-have, `Won't` = out of scope)

## Ordered Backlog

| Order | Backlog ID | Req. ID | Task / User Story | Priority | Estimate (h) | Owner |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | BL-01 | FR-1 | Implement live RGB camera frame capture (`640x480`, `<= 50 ms`) | Must | 6 | Nargiz Mnaidarova |
| 2 | BL-02 | FR-2 | Prepare indoor `obstacle` dataset split and integrate detection | Must | 10 | Yerassyl Dildabek |
| 3 | BL-03 | FR-3 | Add `door` class labels and validate `mAP@0.5 >= 0.70` | Must | 6 | Yerassyl Dildabek |
| 4 | BL-04 | FR-4 | Add `stairs` class labels and validate `mAP@0.5 >= 0.70` | Must | 8 | Yerassyl Dildabek |
| 5 | BL-05 | FR-5 | Add `sign` class labels and validate `mAP@0.5 >= 0.70` | Must | 6 | Yerassyl Dildabek |
| 6 | BL-06 | FR-6 | Run FP32 YOLOv8n baseline inference and log per-frame latency | Must | 6 | Nargiz Mnaidarova |
| 7 | BL-07 | FR-7 | Export and validate FP16 quantized model (`0` NaN/Inf) | Must | 6 | Nargiz Mnaidarova |
| 8 | BL-08 | FR-8 | Export and validate INT8 quantized model (`0` NaN/Inf) | Must | 10 | Nargiz Mnaidarova |
| 9 | BL-09 | FR-12 | Implement hazard priority ranking (`stairs` / closest box first) | Must | 4 | Nargiz Mnaidarova |
| 10 | BL-10 | FR-13 | Implement alert deduplication cooldown (`>= 2.0 s`) | Must | 4 | Nargiz Mnaidarova |
| 11 | BL-11 | FR-14 | Integrate offline TTS audio alert module | Must | 6 | Nargiz Mnaidarova |
| 12 | BL-12 | NFR-1 | End-to-end latency profiling & optimization (`< 300 ms` median) | Must | 8 | Nargiz Mnaidarova |
| 13 | BL-13 | NFR-2 | Offline execution check (`0` outbound network calls) | Must | 3 | Yerassyl Dildabek |
| 14 | BL-14 | NFR-4 | Detector throughput verification (`>= 15 FPS`) | Must | 4 | Nargiz Mnaidarova |
| 15 | BL-15 | NFR-5 | Privacy audit (`0` raw frames saved to disk or sent externally) | Must | 3 | Yerassyl Dildabek |
| 16 | BL-16 | NFR-6 | Automated test runner & README reproducibility verification | Must | 5 | Yerassyl Dildabek |
| 17 | BL-17 | FR-9 | Implement ROI-only OCR trigger (`sign`, `conf >= 0.50`) | Should | 6 | Yerassyl Dildabek |
| 18 | BL-18 | FR-10 | Integrate offline PP-OCRv3 on cropped sign ROIs | Should | 10 | Yerassyl Dildabek |
| 19 | BL-19 | FR-11 | Add Variance-of-Laplacian blur frame filter | Should | 4 | Nargiz Mnaidarova |
| 20 | BL-20 | FR-16 | Implement per-stage CSV/JSON latency logger | Should | 4 | Nargiz Mnaidarova |
| 21 | BL-21 | NFR-3 | Verify INT8 model size reduction (`<= 50%` of FP32) | Should | 3 | Nargiz Mnaidarova |
| 22 | BL-22 | FR-15 | Add haptic vibration pulse (`>= 200 ms`) for critical hazards | Could | 5 | Nargiz Mnaidarova |

## Out of Scope (`Won't` for MVP)

| Req. / Item | Description | Reason |
| :--- | :--- | :--- |
| W-1 | Full indoor floor-plan mapping and turn-by-turn routing | Outside PA1/PA2 MVP scope |
| W-2 | Custom wearable smart-glasses hardware fabrication | Target is consumer mobile/edge hardware |

## Summary

| Priority | Item Count | Total Hours |
| :--- | :---: | :---: |
| **Must (MVP)** | 16 | 95 h |
| **Should** | 5 | 27 h |
| **Could** | 1 | 5 h |
| **Total** | **22** | **127 h** |
