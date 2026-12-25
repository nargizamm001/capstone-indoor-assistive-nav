from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


PRIORITY_MAP = {
    "stairs": 100,
    "obstacle": 80,
    "door": 60,
    "sign": 40,
}


@dataclass(frozen=True)
class Detection:
    label: str
    confidence: float
    area: float
    crop_ready: bool = True


@dataclass(frozen=True)
class AlertEvent:
    label: str
    priority: int
    message: str
    timestamp_ms: float
    suppressed: bool = False


class TriggeredOCR:
    def should_run(self, detection: Detection, threshold: float = 0.50) -> bool:
        return detection.label == "sign" and detection.confidence >= threshold and detection.crop_ready

    def read_sign_roi(self, detection: Detection, fallback_text: str = "EXIT") -> str:
        if not self.should_run(detection):
            return ""
        return fallback_text


class HazardRanker:
    def __init__(self, cooldown_ms: float = 2000.0) -> None:
        self.cooldown_ms = cooldown_ms
        self._last_emitted_ms: dict[str, float] = {}

    def select_alert(
        self,
        detections: Iterable[Detection],
        timestamp_ms: float,
        sign_text: str = "",
    ) -> AlertEvent | None:
        items = list(detections)
        if not items:
            return None

        best = max(
            items,
            key=lambda d: (PRIORITY_MAP.get(d.label, 10), d.area, d.confidence),
        )
        priority = PRIORITY_MAP.get(best.label, 10)
        last_ms = self._last_emitted_ms.get(best.label)
        suppressed = last_ms is not None and (timestamp_ms - last_ms) < self.cooldown_ms

        if not suppressed:
            self._last_emitted_ms[best.label] = timestamp_ms

        message = f"{best.label}: {sign_text}".strip(": ") if sign_text else best.label
        return AlertEvent(
            label=best.label,
            priority=priority,
            message=message,
            timestamp_ms=timestamp_ms,
            suppressed=suppressed,
        )
