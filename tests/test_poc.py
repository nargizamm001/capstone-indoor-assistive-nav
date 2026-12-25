from src.poc_pipeline import Detection, HazardRanker, TriggeredOCR


def test_hazard_priority_stairs_first():
    ranker = HazardRanker(cooldown_ms=2000.0)
    detections = [
        Detection(label="door", confidence=0.90, area=5000.0),
        Detection(label="stairs", confidence=0.82, area=2500.0),
        Detection(label="obstacle", confidence=0.88, area=4000.0),
    ]
    event = ranker.select_alert(detections, timestamp_ms=1000.0)
    assert event is not None
    assert event.label == "stairs"
    assert event.suppressed is False


def test_alert_cooldown_suppression():
    ranker = HazardRanker(cooldown_ms=2000.0)
    det = [Detection(label="obstacle", confidence=0.91, area=3000.0)]

    first = ranker.select_alert(det, timestamp_ms=1000.0)
    second = ranker.select_alert(det, timestamp_ms=2200.0)
    third = ranker.select_alert(det, timestamp_ms=3500.0)

    assert first is not None and first.suppressed is False
    assert second is not None and second.suppressed is True
    assert third is not None and third.suppressed is False


def test_ocr_trigger_gating():
    ocr = TriggeredOCR()
    low_conf_sign = Detection(label="sign", confidence=0.35, area=900.0)
    valid_sign = Detection(label="sign", confidence=0.78, area=900.0)
    door = Detection(label="door", confidence=0.95, area=4000.0)

    assert ocr.should_run(low_conf_sign) is False
    assert ocr.should_run(door) is False
    assert ocr.should_run(valid_sign) is True
    assert ocr.read_sign_roi(valid_sign, fallback_text="ROOM 304") == "ROOM 304"
