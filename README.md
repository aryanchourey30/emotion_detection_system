# Real-Time Emotion Detection System

A complete end-to-end emotion detection app that captures webcam frames in React, sends them to a FastAPI backend, detects a face with MediaPipe, and predicts the dominant emotion with the FER library.

## Tech Stack

- Backend: FastAPI, MediaPipe, FER, OpenCV, Uvicorn
- Frontend: React.js, Axios, react-webcam
- Data format: multipart image upload from browser to API

## Folder Structure

```text
emotion-detection-system/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── routes/
│   │   │   └── emotion.py
│   │   ├── services/
│   │   │   ├── face_detection.py
│   │   │   └── emotion_model.py
│   │   ├── models/
│   │   │   └── blaze_face_short_range.tflite
│   │   └── utils/
│   │       └── image_processing.py
│   ├── requirements.txt
│   └── run.py
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── WebcamCapture.js
│   │   │   └── EmotionDisplay.js
│   │   ├── pages/
│   │   │   └── Dashboard.js
│   │   ├── services/
│   │   │   └── api.js
│   │   ├── App.js
│   │   ├── index.js
│   │   └── styles.css
│   ├── .env
│   └── package.json
└── README.md
```

## Folder Explanation

- `backend/app/main.py`: Creates the FastAPI app, configures CORS, and registers routes.
- `backend/app/routes/emotion.py`: Defines the `/detect-emotion` API endpoint.
- `backend/app/services/face_detection.py`: Uses MediaPipe to find the largest face in a frame.
- `backend/app/services/emotion_model.py`: Wraps FER emotion prediction logic.
- `backend/app/models/blaze_face_short_range.tflite`: MediaPipe Tasks face detector model.
- `backend/app/utils/image_processing.py`: Converts uploaded images to OpenCV arrays and crops face regions.
- `frontend/src/components`: Reusable webcam and emotion result UI components.
- `frontend/src/pages/Dashboard.js`: Main single-page application screen.
- `frontend/src/services/api.js`: Axios API client using an environment-configured base URL.

## Backend Setup

From the project root:

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

On macOS or Linux, activate the virtual environment with:

```bash
source venv/bin/activate
```

The backend runs at:

```text
http://localhost:8000
```

API docs are available at:

```text
http://localhost:8000/docs
```

## Frontend Setup

Open a second terminal from the project root:

```bash
cd frontend
npm install
npm start
```

The frontend runs at:

```text
http://localhost:3000
```

## Environment Variables

The frontend API URL is configured in `frontend/.env`:

```env
REACT_APP_API_BASE_URL=http://localhost:8000
```

Restart the React development server after changing `.env`.

## How It Works

1. The React app opens the webcam using `react-webcam`.
2. It captures a JPEG frame every 1.5 seconds.
3. The frame is sent to `POST /detect-emotion` as multipart form data.
4. FastAPI converts the upload into an OpenCV image.
5. MediaPipe detects the largest face in the image.
6. The face crop is passed to FER.
7. The frontend displays the detected emotion and confidence score.

## Sample API Request

```bash
curl -X POST "http://localhost:8000/detect-emotion" \
  -F "file=@sample-face.jpg"
```

## Sample API Response

```json
{
  "emotion": "happy",
  "confidence": 0.92
}
```

If no face is detected:

```json
{
  "emotion": null,
  "confidence": 0.0,
  "message": "No face detected."
}
```

## Future Improvements

- Draw face bounding boxes on the frontend preview.
- Add a short rolling history chart of detected emotions.
- Add authentication for protected deployments.
- Store aggregate emotion analytics in a database.
- Replace polling with a WebSocket stream for lower latency.
- Add automated tests for image validation and API responses.
