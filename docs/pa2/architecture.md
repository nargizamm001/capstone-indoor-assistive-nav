# Architecture Diagrams (PA2, Component D)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
**Department:** School of Software Engineering  
**Notation:** C4 Model / UML (Mermaid)

---

## 1. Context Diagram (C4 Level 1)
*Legend: Solid arrows = data/control flow; dashed arrows = feedback/context; offline execution (`NFR-2`, `NFR-5`).*

```mermaid
flowchart LR
    User(["Visually Impaired User"])
    System["PerceptionPipeline<br/>(Offline Edge System)"]
    CameraCapture(["CameraCapture<br/>(RGB Sensor)"])
    AlertDispatcher(["AlertDispatcher<br/>(TTS / Haptics)"])

    User -.->|"walks with device"| CameraCapture
    CameraCapture -->|"RGB frame (640x480)"| System
    System -->|"AlertEvent"| AlertDispatcher
    AlertDispatcher -->|"audio / vibration cue"| User
```

## 2. Container Diagram (C4 Level 2)
*Legend: All containers run locally on the device without external network calls.*

```mermaid
flowchart TB
    subgraph EdgeRuntime ["Local Edge Runtime"]
        CameraCapture["CameraCapture"]
        PerceptionPipeline["PerceptionPipeline"]
        AlertDispatcher["AlertDispatcher"]
        LocalStore[("LocalStore<br/>(Weights + CSV/JSON Logs)")]
    end

    CameraCapture -->|"RGB frame"| PerceptionPipeline
    PerceptionPipeline -->|"AlertEvent"| AlertDispatcher
    PerceptionPipeline -.->|"loads model weights"| LocalStore
    PerceptionPipeline -.->|"appends latency log"| LocalStore
```

## 3. Component Diagram (C4 Level 3)
*Legend: Names match Python modules/classes in `src/poc_pipeline.py`.*

```mermaid
flowchart LR
    CameraCapture -->|"raw frame"| FramePreprocessor
    FramePreprocessor -->|"tensor (416x416)"| ObjectDetector
    ObjectDetector -->|"detections[]"| HazardRanker
    ObjectDetector -->|"sign ROI (conf >= 0.50)"| TriggeredOCR
    TriggeredOCR -->|"sign_text"| HazardRanker
    HazardRanker -->|"prioritized AlertEvent"| AlertDispatcher
    HazardRanker -.->|"metrics"| LatencyLogger
```

## 4. Sequence Diagram (Core User Scenario — UML)
*Legend: Synchronous call chain from frame capture to offline alert.*

```mermaid
sequenceDiagram
    actor User
    participant CameraCapture
    participant FramePreprocessor
    participant ObjectDetector
    participant TriggeredOCR
    participant HazardRanker
    participant AlertDispatcher

    User->>CameraCapture: request_frame()
    CameraCapture-->>FramePreprocessor: RGB frame (640x480)
    FramePreprocessor->>ObjectDetector: run_inference(tensor)
    ObjectDetector-->>HazardRanker: detections[]
    alt sign detected with conf >= 0.50
        ObjectDetector->>TriggeredOCR: read_sign_roi(crop)
        TriggeredOCR-->>HazardRanker: sign_text
    end
    HazardRanker->>HazardRanker: rank_and_cooldown(>= 2.0s)
    HazardRanker->>AlertDispatcher: emit(AlertEvent)
    AlertDispatcher-->>User: TTS audio / haptic pulse
```

## 5. Data Model (UML Class / ER)
*Legend: Core entities produced during one perception cycle.*

```mermaid
erDiagram
    FRAME ||--o{ DETECTION : contains
    DETECTION ||--o| OCR_RESULT : triggers
    DETECTION ||--o| ALERT_EVENT : produces
    FRAME ||--|| LATENCY_LOG : measures

    FRAME {
        int frame_id
        float timestamp_ms
        int width
        int height
        float blur_score
    }
    DETECTION {
        string label
        float confidence
        int x1
        int y1
        int x2
        int y2
    }
    OCR_RESULT {
        string text
        float confidence
        float ocr_ms
    }
    ALERT_EVENT {
        string label
        int priority
        bool suppressed
        float emitted_at_ms
    }
    LATENCY_LOG {
        float capture_ms
        float det_ms
        float ocr_ms
        float total_ms
    }
```
