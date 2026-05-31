import { useState } from "react";

const API_BASE = "http://127.0.0.1:8000";

const INITIAL_MESSAGE = {
  role: "assistant",
  content: "你好，我可以基于已上传的校园制度、课程说明和办事指南回答问题，并给出引用来源。",
  sources: [],
};

export function useChat() {
  const [messages, setMessages] = useState([INITIAL_MESSAGE]);
  const [question, setQuestion] = useState("");
  const [isAsking, setIsAsking] = useState(false);

  async function askQuestion(nextQuestion = question) {
    const trimmed = nextQuestion.trim();
    if (!trimmed || isAsking) return;

    setIsAsking(true);
    setMessages((items) => [...items, { role: "user", content: trimmed }]);
    setQuestion("");

    try {
      const response = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: trimmed }),
      });
      const data = await response.json();
      setMessages((items) => [
        ...items,
        { role: "assistant", content: data.answer, sources: data.sources },
      ]);
    } catch {
      setMessages((items) => [
        ...items,
        {
          role: "assistant",
          content: "后端服务暂时不可用，请确认 FastAPI 已经启动。",
          sources: [],
        },
      ]);
    } finally {
      setIsAsking(false);
    }
  }

  return { messages, question, isAsking, setQuestion, askQuestion };
}
