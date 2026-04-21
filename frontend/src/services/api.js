import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_BASE_URL || "http://localhost:8000";

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

export async function detectEmotion(imageBlob) {
  const formData = new FormData();
  formData.append("file", imageBlob, "webcam-frame.jpg");

  const response = await apiClient.post("/detect-emotion", formData, {
    headers: {
      "Content-Type": "multipart/form-data",
    },
  });

  return response.data;
}
