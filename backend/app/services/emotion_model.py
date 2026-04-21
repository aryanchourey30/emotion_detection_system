from typing import Optional, TypedDict

import numpy as np

try:
    from fer import FER
except ImportError:
    from fer.fer import FER


class EmotionPrediction(TypedDict):
    emotion: str
    confidence: float


class EmotionRecognizer:
    def __init__(self):
        self._detector = FER(mtcnn=False)

    def predict(self, face_image: np.ndarray) -> Optional[EmotionPrediction]:
        if face_image.size == 0:
            return None

        emotion, confidence = self._detector.top_emotion(face_image)

        if emotion is None or confidence is None:
            return None

        return {
            "emotion": emotion,
            "confidence": round(float(confidence), 4),
        }
