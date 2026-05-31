import React from "react";
import { createRoot } from "react-dom/client";
import { Sidebar } from "./components/Sidebar";
import { Workspace } from "./components/Workspace";
import { useDocuments } from "./hooks/useDocuments";
import { useChat } from "./hooks/useChat";
import "./styles.css";

function App() {
  const { documents, stats, uploadState, uploadDocument } = useDocuments();
  const { messages, question, isAsking, setQuestion, askQuestion } = useChat();

  return (
    <main className="shell">
      <Sidebar
        documents={documents}
        stats={stats}
        uploadState={uploadState}
        onUpload={uploadDocument}
      />
      <Workspace
        messages={messages}
        question={question}
        isAsking={isAsking}
        onQuestionChange={setQuestion}
        onAsk={askQuestion}
      />
    </main>
  );
}

createRoot(document.getElementById("root")).render(<App />);
