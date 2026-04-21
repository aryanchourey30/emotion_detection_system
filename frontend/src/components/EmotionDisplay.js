import React from "react";

function EmotionDisplay({ emotion, confidence, isLoading, error, message }) {
  const confidencePercent = Math.round((confidence || 0) * 100);

  return (
    <section className="emotion-panel">
      <p className="panel-label">Detected Emotion</p>
      <h2>{emotion || "No emotion detected"}</h2>

      <div className="confidence-row">
        <span>Confidence</span>
        <strong>{confidencePercent}%</strong>
      </div>

      <div className="confidence-bar" aria-label={`Confidence ${confidencePercent}%`}>
        <div style={{ width: `${confidencePercent}%` }} />
      </div>

      {isLoading && <p className="status-text">Analyzing frame...</p>}
      {message && !error && <p className="status-text">{message}</p>}
      {error && <p className="error-text">{error}</p>}
    </section>
  );
}

export default EmotionDisplay;
