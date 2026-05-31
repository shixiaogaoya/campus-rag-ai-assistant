import React from "react";
import { BrainCircuit, FileUp, Library, BookOpen, ShieldCheck } from "lucide-react";

export function Sidebar({ documents, stats, uploadState, onUpload }) {
  return (
    <aside className="sidebar" aria-label="知识库概览">
      <div className="brand">
        <div className="brand-mark">
          <BrainCircuit size={24} aria-hidden="true" />
        </div>
        <div>
          <p className="eyebrow">Campus RAG</p>
          <h1>校园知识库 AI 助手</h1>
        </div>
      </div>

      <section className="panel upload-panel">
        <div className="panel-title">
          <FileUp size={18} aria-hidden="true" />
          <span>知识库上传</span>
        </div>
        <p>支持 Markdown、TXT、PDF、Word，上传后立即参与检索。</p>
        <label className="upload-button">
          选择文档
          <input type="file" accept=".md,.txt,.pdf,.docx" onChange={onUpload} />
        </label>
        <span className="status-line">{uploadState}</span>
      </section>

      <section className="metrics" aria-label="知识库统计">
        <Metric icon={<Library />} label="文档数" value={documents.length} />
        <Metric icon={<BookOpen />} label="切片数" value={stats.chunks} />
        <Metric icon={<ShieldCheck />} label="字符数" value={stats.characters} />
      </section>

      <section className="document-list" aria-label="已索引文档">
        <div className="section-heading">已索引文档</div>
        {documents.length === 0 ? (
          <p className="empty">先上传 sample_docs 里的示例文档。</p>
        ) : (
          documents.map((doc) => (
            <article key={doc.document_id} className="document-item">
              <strong>{doc.title}</strong>
              <span>
                {doc.chunks} 个切片 · {doc.characters} 字符
              </span>
            </article>
          ))
        )}
      </section>
    </aside>
  );
}

function Metric({ icon, label, value }) {
  return (
    <article className="metric">
      <span>{React.cloneElement(icon, { size: 18, "aria-hidden": "true" })}</span>
      <div>
        <strong>{value}</strong>
        <small>{label}</small>
      </div>
    </article>
  );
}
