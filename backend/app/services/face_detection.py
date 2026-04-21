from typing import Optional, Tuple

import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import numpy as np
from pathlib import Path


BoundingBox = Tuple[int, int, int, int]
MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "blaze_face_short_range.tflite"


class FaceDetector:
    def __init__(self, min_detection_confidence: float = 0.5):
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"MediaPipe face detector model not found at {MODEL_PATH}. "
                "Download blaze_face_short_range.tflite into backend/app/models."
            )

        options = vision.FaceDetectorOptions(
            base_options=python.BaseOptions(model_asset_path=str(MODEL_PATH)),
            running_mode=vision.RunningMode.IMAGE,
            min_detection_confidence=min_detection_confidence,
        )
        self._face_detector = vision.FaceDetector.create_from_options(options)

    def detect_largest_face(self, image: np.ndarray) -> Optional[BoundingBox]:
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)
        results = self._face_detector.detect(mp_image)

        if not results.detections:
            return None

        image_height, image_width = image.shape[:2]
        boxes = [
            self._box_to_pixels(detection.bounding_box, image_width, image_height)
            for detection in results.detections
        ]

        return max(boxes, key=lambda box: box[2] * box[3])

    @staticmethod
    def _box_to_pixels(box, image_width: int, image_height: int) -> BoundingBox:
        x = int(box.origin_x)
        y = int(box.origin_y)
        width = int(box.width)
        height = int(box.height)

        x = max(0, x)
        y = max(0, y)
        width = min(width, image_width - x)
        height = min(height, image_height - y)

        return x, y, width, height
