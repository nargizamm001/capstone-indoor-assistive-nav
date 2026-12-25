# Architecture Decision Records (PA2, Component E)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  

## ADR-01: Offline On-Device Inference vs. Cloud Offloading
* **Context:** Requirements `FR-6`–`FR-8`, `NFR-1`, `NFR-2`, and `NFR-5` require low-latency navigation in indoor dead zones (stairwells, elevators) without external frame transmission.
* **Options Considered:**
  1. *Cloud-offloaded inference* (stream frames to remote GPU server).
  2. *100% offline on-device inference* (quantized edge runtime).
* **Decision:** Choose **Option 2 (100% offline on-device inference)**.
* **Justification:** Eliminates Wi-Fi/cellular dropouts in dead zones, keeps camera frames in volatile memory (`NFR-5`), and supports predictable latency budgets (`NFR-1`).
* **Consequences / Limitations:** Constrains model size and throughput; requires quantization tuning and cannot use large server-grade backbones.

## ADR-02: Quantized Single-Stage Detector (YOLOv8n INT8) as Primary Backbone
* **Context:** Requirements `FR-2`–`FR-8`, `NFR-1`, `NFR-3`, and `NFR-4` demand real-time multi-class obstacle/sign detection on constrained hardware.
* **Options Considered:**
  1. *Unquantized FP32 YOLOv8n* (baseline accuracy, heavier memory/latency).
  2. *Post-training INT8 YOLOv8n* (compact footprint, faster CPU/NPU execution).
  3. *Two-stage detector (e.g., Faster R-CNN)* (high accuracy, too slow for real-time edge).
* **Decision:** Choose **Option 2 (INT8 YOLOv8n)** while keeping FP32 as the benchmark baseline (`FR-6`).
* **Justification:** Directly targets memory reduction (`NFR-3`) and frame-rate goals (`NFR-4`) without custom hardware.
* **Consequences / Limitations:** Risk of accuracy degradation on small or low-contrast hazards (`R-1`), requiring a calibrated dataset and regression tests.

## ADR-03: ROI-Triggered Asynchronous OCR vs. Full-Frame Continuous OCR
* **Context:** Requirements `FR-9`, `FR-10`, `NFR-1`, and `NFR-4` require reading room/directional signs without starving obstacle detection.
* **Options Considered:**
  1. *Continuous full-frame OCR* on every camera frame.
  2. *ROI-triggered OCR* invoked only when `sign` (`conf >= 0.50`) is detected.
  3. *Disable OCR completely* in MVP.
* **Decision:** Choose **Option 2 (ROI-triggered OCR)** as a `Should` capability after `Must` MVP stability.
* **Justification:** Prevents per-frame OCR latency spikes from breaking `NFR-4` while preserving a path to `FR-10`.
* **Consequences / Limitations:** Missed sign detections skip OCR; motion blur on small plaques still lowers character accuracy.
