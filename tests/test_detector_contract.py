import pytest
from fruit_app.models import Detection, DetectionResult, validate_result
from fruit_app.detector import create_detector, DetectorNotConnectedError


@pytest.mark.parametrize("change", [
    {"class_id": 0}, {"class_name": "pear"}, {"confidence": float("nan")},
    {"confidence": 1.1}, {"bbox_xyxy": (-1, 0, 10, 10)},
    {"bbox_xyxy": (0, 0, float("inf"), 10)}, {"bbox_xyxy": (10, 0, 5, 10)}])
def test_rejects_bad_model_output(change):
    d = dict(class_id=1, class_name="apple", confidence=.8, bbox_xyxy=(0, 0, 10, 10))
    d.update(change)
    with pytest.raises(ValueError):
        validate_result(DetectionResult(100, 100, [Detection(**d)], 0, "test", False))


def test_real_model_never_falls_back_to_demo(photo):
    with pytest.raises(DetectorNotConnectedError):
        create_detector("real").predict(str(photo), .25)
