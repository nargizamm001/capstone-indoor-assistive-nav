# Software Requirements Specification (SRS) — Day 1 Draft (PA2, Component A)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
**Date:** December 25, 2026  

## 1. Functional Requirements (FR)

| ID | Type | Requirement | Priority | Acceptance Criterion (Pass/Fail) | Test ID |
| :--- | :--- | :--- | :--- | :--- | :--- |
| FR-1 | Functional | Capture live RGB frames from camera | Must | Buffer returns non-empty `640x480` RGB frame in `<= 50 ms` | TC-FR-01 |
| FR-2 | Functional | Detect indoor obstacles (`obstacle`) | Must | Bounding box + label returned with `mAP@0.5 >= 0.70` on validation set | TC-FR-02 |
| FR-3 | Functional | Detect doors (`door`) | Must | Bounding box + label returned with `mAP@0.5 >= 0.70` on validation set | TC-FR-03 |
| FR-4 | Functional | Detect stairs (`stairs`) | Must | Bounding box + label returned with `mAP@0.5 >= 0.70` on validation set | TC-FR-04 |
| FR-5 | Functional | Detect room and directional signs (`sign`) | Must | Bounding box + label returned with `mAP@0.5 >= 0.70` on validation set | TC-FR-05 |
| FR-6 | Functional | Run FP32 baseline inference | Must | Baseline YOLOv8n runs on test clip and logs latency (`ms`) per frame | TC-FR-06 |
| FR-7 | Functional | Export and run FP16 quantized model | Must | FP16 model loads and outputs valid detections (`0` NaN/Inf values) | TC-FR-07 |
| FR-8 | Functional | Export and run INT8 quantized model | Must | INT8 model loads and outputs valid detections (`0` NaN/Inf values) | TC-FR-08 |
| FR-9 | Functional | Trigger OCR only on detected sign ROI | Should | OCR executes `0` times on frames without `sign` (`conf >= 0.50`) | TC-FR-09 |
| FR-10 | Functional | Recognize text on cropped sign ROI | Should | Character accuracy `>= 0.75` on clear indoor signage crops | TC-FR-10 |
| FR-11 | Functional | Filter severely blurred frames | Should | Variance-of-Laplacian check skips frames below configured threshold | TC-FR-11 |
| FR-12 | Functional | Prioritize closest/most critical hazard | Must | `stairs` or largest-area box ranks ahead of distant non-hazard objects | TC-FR-12 |
| FR-13 | Functional | Suppress duplicate alerts | Must | Identical alert label is suppressed for cooldown window (`>= 2.0 s`) | TC-FR-13 |
| FR-14 | Functional | Generate offline TTS audio alert | Must | Non-empty audio prompt triggers with network interfaces disabled | TC-FR-14 |
| FR-15 | Functional | Generate haptic vibration alert | Could | Haptic trigger fires `>= 200 ms` pulse when critical hazard detected | TC-FR-15 |
| FR-16 | Functional | Log per-stage latency metrics | Should | CSV/JSON log records `capture_ms`, `det_ms`, `ocr_ms`, and `total_ms` | TC-FR-16 |

## 2. Non-Functional Requirements (NFR)

| ID | Type | Requirement | Priority | Verifiable Criterion (Pass/Fail) | Test ID |
| :--- | :--- | :--- | :--- | :--- | :--- |
| NFR-1 | Non-Functional | End-to-end alert latency | Must | Median camera-to-alert latency `< 300 ms` on target hardware | TC-NFR-01 |
| NFR-2 | Non-Functional | Offline operation | Must | Pipeline completes full run with `0` outbound network requests | TC-NFR-02 |
| NFR-3 | Non-Functional | Model size reduction (INT8) | Should | INT8 model file size `<= 50%` of FP32 baseline file size | TC-NFR-03 |
| NFR-4 | Non-Functional | Sustained detector throughput | Must | Average detector throughput `>= 15 FPS` on test sequence | TC-NFR-04 |
| NFR-5 | Non-Functional | Privacy / zero frame persistence | Must | `0` raw camera frames saved to disk or transmitted externally | TC-NFR-05 |
| NFR-6 | Non-Functional | Reproducible automated execution | Must | Test suite exits with code `0` using the documented README command | TC-NFR-06 |
