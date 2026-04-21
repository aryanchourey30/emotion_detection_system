import React, { useCallback, useEffect, useRef, useState } from "react";
import Webcam from "react-webcam";

const videoConstraints = {
  width: 640,
  height: 480,
  facingMode: "user",
};

function WebcamCapture({ onFrameCapture, isLoading }) {
  const webcamRef = useRef(null);
  const [cameraError, setCameraError] = useState("");

  const captureFrame = useCallback(async () => {
    if (!webcamRef.current || isLoading) {
      return;
    }

    const imageSrc = webcamRef.current.getScreenshot();
    if (!imageSrc) {
      return;
    }

    const response = await fetch(imageSrc);
    const blob = await response.blob();
    onFrameCapture(blob);
  }, [isLoading, onFrameCapture]);

  useEffect(() => {
    const intervalId = window.setInterval(captureFrame, 1500);
    return () => window.clearInterval(intervalId);
  }, [captureFrame]);

  return (
    <section className="webcam-panel">
      <Webcam
        ref={webcamRef}
        audio={false}
        screenshotFormat="image/jpeg"
        videoConstraints={videoConstraints}
        onUserMediaError={() => setCameraError("Camera access was blocked or unavailable.")}
        className="webcam-video"
      />
      {cameraError && <p className="error-text">{cameraError}</p>}
    </section>
  );
}

export default WebcamCapture;
