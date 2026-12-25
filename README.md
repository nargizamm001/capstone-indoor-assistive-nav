# Offline Indoor Assistive Navigation (`capstone-indoor-assistive-nav`)

Real-time assistive object and obstacle detection system for indoor navigation, designed for offline execution with a target end-to-end latency under 300 ms.

**Authors:** Nargiz Mnaidarova, Yerassyl Dildabek  
**Group:** SE2401  
**Department:** School of Software Engineering

---

## Repository Structure

```text
capstone-indoor-assistive-nav/
├── docs/
│   └── pa2/
│       ├── SRS.md                          # Component A: Software Requirements Specification
│       ├── backlog.md                      # Component B: Prioritized Product Backlog (MoSCoW)
│       ├── risks.md                        # Component C: Risk Register & Top-3 Response Plans
│       ├── architecture.md                 # Component D: C4 / UML Diagrams (Mermaid)
│       ├── adr.md                          # Component E: Architecture Decision Records
│       ├── traceability_matrix.md          # Component G: Requirements Traceability Matrix
│       └── presentation_and_declaration.md # Component I: 9-Slide Outline & Declaration
├── src/
│   ├── __init__.py
│   └── poc_pipeline.py                     # Component F: PoC logic (priority, cooldown, OCR gate)
├── tests/
│   └── test_poc.py                         # Component F: Automated pytest unit tests
├── .gitignore
└── README.md
