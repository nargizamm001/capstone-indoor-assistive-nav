# Architecture Diagrams (PA2, Component D)

**Project:** Real-Time Assistive Object and Obstacle Detection System for Indoor Navigation  
**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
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
