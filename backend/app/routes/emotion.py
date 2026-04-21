from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.emotion_model import EmotionRecognizer
from app.services.face_detection import FaceDetector
from app.utils.image_processing import crop_region, upload_file_to_cv2_image


router = APIRouter()
face_detector = FaceDetector()
emotion_recognizer = EmotionRecognizer()


@router.post("/detect-emotion")
async def detect_emotion(file: UploadFile = File(...)):
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Uploaded file must be an image.")

    image = await upload_file_to_cv2_image(file)
    face_box = face_detector.detect_largest_face(image)

    if face_box is None:
        return {
            "emotion": None,
            "confidence": 0.0,
            "message": "No face detected.",
        }

    face_image = crop_region(image, face_box)
    prediction = emotion_recognizer.predict(face_image)

    if prediction is None:
        return {
            "emotion": None,
            "confidence": 0.0,
            "message": "Face detected, but emotion could not be recognized.",
        }

    return {
        "emotion": prediction["emotion"],
        "confidence": prediction["confidence"],
    }
