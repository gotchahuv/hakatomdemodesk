from .base import Detector, DetectorNotConnectedError


class RealModelDetector(Detector):
    IDENTIFIER = "real-stub"

    @property
    def identifier(self):
        return self.IDENTIFIER

    def predict(self, image_path, confidence_threshold):
        raise DetectorNotConnectedError("Модель ещё не подключена. Реализуйте RealModelDetector.predict (см. MODEL_INTEGRATION.md).")
