import React, { useCallback, useState } from "react";

import EmotionDisplay from "../components/EmotionDisplay";
import WebcamCapture from "../components/WebcamCapture";
import { detectEmotion } from "../services/api";

function Dashboard() {
  const [emotionResult, setEmotionResult] = useState({
    emotion: "",
    confidence: 0,
    message: "Waiting for camera input...",
  });
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleFrameCapture = useCallback(async (imageBlob) => {
    setIsLoading(true);
    setError("");

    try {
      const result = await detectEmotion(imageBlob);
      setEmotionResult({
        emotion: result.emotion || "",
        confidence: result.confidence || 0,
        message: result.message || "",
      });
    } catch (apiError) {
      setError(apiError.message || "Unable to detect emotion right now.");
    } finally {
      setIsLoading(false);
    }
  }, []);

  return (
    <main className="dashboard">
      <header className="dashboard-header">
        <h1>Real-Time Emotion Detection</h1>
        <p>Webcam frames are analyzed every few seconds by the FastAPI backend.</p>
      </header>

      <div className="dashboard-grid">
        <WebcamCapture onFrameCapture={handleFrameCapture} isLoading={isLoading} />
        <EmotionDisplay
          emotion={emotionResult.emotion}
          confidence={emotionResult.confidence}
          isLoading={isLoading}
          error={error}
          message={emotionResult.message}
        />
      </div>
    </main>
  );
}

export default Dashboard;
