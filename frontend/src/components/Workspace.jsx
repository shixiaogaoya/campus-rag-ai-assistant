import React from "react";
import { Search, MessageSquareText, SendHorizontal } from "lucide-react";
import { ChatMessage } from "./ChatMessage";

const starterQuestions = [
  "校园卡丢失后怎么办？",
  "RAG 项目评分重点有哪些？",
  "图书馆考试周开放到几点？",
];

export function Workspace({ messages, question, isAsking, onQuestionChange, onAsk }) {
  return (
    <section className="workspace">
      <header className="topbar">
        <div>
          <p className="eyebrow">Grounded answer workspace</p>
          <h2>基于校园资料回答，而不是凭空编答案</h2>
        </div>
        <div className="search-pill">
          <Search size={16} aria-hidden="true" />
          <span>本地检索 · 引用溯源 · 可替换大模型</span>
        </div>
      </header>

      <div className="suggestions" aria-label="推荐问题">
        {starterQuestions.map((item) => (
          <button key={item} type="button" onClick={() => onAsk(item)}>
            {item}
          </button>
        ))}
      </div>

      <section className="chat-panel" aria-label="问答记录">
        {messages.map((message, index) => (
          <ChatMessage key={`${message.role}-${index}`} message={message} />
        ))}
        {isAsking && (
          <div className="message assistant">
            <div className="avatar">
              <MessageSquareText size={18} aria-hidden="true" />
            </div>
            <div className="bubble loading">正在检索知识库...</div>
          </div>
        )}
      </section>

      <form
        className="composer"
        onSubmit={(event) => {
          event.preventDefault();
          onAsk();
        }}
      >
        <label htmlFor="question">输入问题</label>
        <textarea
          id="question"
          value={question}
          onChange={(event) => onQuestionChange(event.target.value)}
          placeholder="例如：宿舍网络故障怎么报修？"
          rows={2}
        />
        <button type="submit" disabled={isAsking}>
          <SendHorizontal size={18} aria-hidden="true" />
          发送
        </button>
      </form>
    </section>
  );
}
