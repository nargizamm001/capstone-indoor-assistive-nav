# Requirements Traceability Matrix (PA2, Component G)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  

| Req. ID | Backlog ID | Component / Module | Verification / Test ID | Owner | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| FR-1 | BL-01 | `CameraCapture` | `TC-FR-01` | Nargiz Mnaidarova | Planned |
| FR-2 | BL-02 | `ObjectDetector` (`obstacle`) | `TC-FR-02` | Yerassyl Dildabek | Planned |
| FR-3 | BL-03 | `ObjectDetector` (`door`) | `TC-FR-03` | Yerassyl Dildabek | Planned |
| FR-4 | BL-04 | `ObjectDetector` (`stairs`) | `TC-FR-04` | Yerassyl Dildabek | Planned |
| FR-5 | BL-05 | `ObjectDetector` (`sign`) | `TC-FR-05` | Yerassyl Dildabek | Planned |
| FR-6 | BL-06 | `ObjectDetector` (FP32 baseline) | `TC-FR-06` | Nargiz Mnaidarova | Planned |
| FR-7 | BL-07 | `ObjectDetector` (FP16) | `TC-FR-07` | Nargiz Mnaidarova | Planned |
| FR-8 | BL-08 | `ObjectDetector` (INT8) | `TC-FR-08` | Nargiz Mnaidarova | Planned |
| FR-9 | BL-17 | `TriggeredOCR` (`src/poc_pipeline.py`) | `TC-FR-09`, `test_ocr_trigger_gating` | Yerassyl Dildabek | PoC Ready |
| FR-10 | BL-18 | `TriggeredOCR` (PP-OCRv3 ROI) | `TC-FR-10` | Yerassyl Dildabek | Planned |
| FR-11 | BL-19 | `FramePreprocessor` (blur gate) | `TC-FR-11` | Nargiz Mnaidarova | Planned |
| FR-12 | BL-09 | `HazardRanker` (`src/poc_pipeline.py`) | `TC-FR-12`, `test_hazard_priority_stairs_first` | Nargiz Mnaidarova | PoC Ready |
| FR-13 | BL-10 | `HazardRanker` (`src/poc_pipeline.py`) | `TC-FR-13`, `test_alert_cooldown_suppression` | Nargiz Mnaidarova | PoC Ready |
| FR-14 | BL-11 | `AlertDispatcher` (offline TTS) | `TC-FR-14` | Nargiz Mnaidarova | Planned |
| FR-15 | BL-22 | `AlertDispatcher` (haptic pulse) | `TC-FR-15` | Nargiz Mnaidarova | Backlog (Could) |
| FR-16 | BL-20 | `LatencyLogger` | `TC-FR-16` | Nargiz Mnaidarova | Planned |
| NFR-1..NFR-6 | BL-12..BL-16, BL-21 | Pipeline & `pytest` suite | `TC-NFR-01..06` | Nargiz Mnaidarova, Yerassyl Dildabek | Partial / Planned |
