import React from "react";
import { MessageSquareText } from "lucide-react";

export function ChatMessage({ message }) {
  return (
    <article className={`message ${message.role}`}>
      <div className="avatar">
        {message.role === "assistant" ? (
          <MessageSquareText size={18} aria-hidden="true" />
        ) : (
          "你"
        )}
      </div>
      <div className="bubble">
        <p>{message.content}</p>
        {message.sources?.length > 0 && (
          <div className="sources">
            {message.sources.map((source, index) => (
              <div key={`${source.document_id}-${index}`} className="source">
                <span>{source.title}</span>
                <small>相关度 {Math.round(source.score * 100)}%</small>
                <p>{source.snippet}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </article>
  );
}
