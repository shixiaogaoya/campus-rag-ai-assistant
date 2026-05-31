import { useState, useEffect, useMemo } from "react";

const API_BASE = "http://127.0.0.1:8000";

export function useDocuments() {
  const [documents, setDocuments] = useState([]);
  const [uploadState, setUploadState] = useState("等待上传");

  const stats = useMemo(() => {
    const chunks = documents.reduce((sum, item) => sum + item.chunks, 0);
    const characters = documents.reduce((sum, item) => sum + item.characters, 0);
    return { chunks, characters };
  }, [documents]);

  useEffect(() => {
    refreshDocuments();
  }, []);

  async function refreshDocuments() {
    try {
      const response = await fetch(`${API_BASE}/documents`);
      setDocuments(await response.json());
    } catch (error) {
      console.error("Failed to fetch documents:", error);
    }
  }

  async function uploadDocument(event) {
    const file = event.target.files?.[0];
    if (!file) return;

    setUploadState("上传中...");
    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch(`${API_BASE}/documents/upload`, {
        method: "POST",
        body: formData,
      });
      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "上传失败");
      }
      await refreshDocuments();
      setUploadState("已加入知识库");
    } catch (error) {
      setUploadState(error.message);
    } finally {
      event.target.value = "";
    }
  }

  return { documents, stats, uploadState, uploadDocument };
}
