from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .schemas import DocumentSummary, Source
from .storage import read_document_text


TOKEN_RE = re.compile(r"[\w\u4e00-\u9fff]+", re.UNICODE)


@dataclass
class Chunk:
    document_id: str
    title: str
    text: str
    vector: Counter[str]


class KnowledgeBase:
    def __init__(self, document_dir: Path) -> None:
        self.document_dir = document_dir
        self.chunks: list[Chunk] = []
        self.documents: dict[str, DocumentSummary] = {}

    def rebuild(self) -> None:
        self.chunks.clear()
        self.documents.clear()
        for path in sorted(self.document_dir.iterdir()):
            if path.name.startswith(".") or not path.is_file():
                continue
            self.add_path(path)

    def add_path(self, path: Path) -> DocumentSummary:
        text = normalize_text(read_document_text(path))
        pieces = split_text(text)
        document_id = path.name
        summary = DocumentSummary(
            document_id=document_id,
            title=path.stem,
            chunks=len(pieces),
            characters=len(text),
        )
        self.documents[document_id] = summary

        self.chunks = [chunk for chunk in self.chunks if chunk.document_id != document_id]
        for piece in pieces:
            self.chunks.append(
                Chunk(
                    document_id=document_id,
                    title=path.stem,
                    text=piece,
                    vector=vectorize(piece),
                )
            )
        return summary

    def list_documents(self) -> list[DocumentSummary]:
        return sorted(self.documents.values(), key=lambda item: item.title)

    def search(self, question: str, limit: int = 4) -> list[Source]:
        query_vector = vectorize(question)
        scored = []
        for chunk in self.chunks:
            score = cosine_similarity(query_vector, chunk.vector)
            if score > 0:
                scored.append((score, chunk))

        scored.sort(key=lambda item: item[0], reverse=True)
        return [
            Source(
                document_id=chunk.document_id,
                title=chunk.title,
                snippet=chunk.text[:360],
                score=round(score, 4),
            )
            for score, chunk in scored[:limit]
        ]


def normalize_text(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def split_text(text: str, chunk_size: int = 420, overlap: int = 80) -> list[str]:
    if not text:
        return []
    chunks = []
    start = 0
    while start < len(text):
        end = min(start + chunk_size, len(text))
        chunks.append(text[start:end].strip())
        if end == len(text):
            break
        start = max(end - overlap, start + 1)
    return [chunk for chunk in chunks if chunk]


def vectorize(text: str) -> Counter[str]:
    tokens = TOKEN_RE.findall(text.lower())
    vector: Counter[str] = Counter(tokens)

    # Character n-grams make Chinese campus documents searchable without extra tokenizer setup.
    compact = re.sub(r"\s+", "", text.lower())
    for size in (2, 3):
        for index in range(max(len(compact) - size + 1, 0)):
            vector[compact[index : index + size]] += 1
    return vector


def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    if not left or not right:
        return 0.0
    common = set(left) & set(right)
    dot = sum(left[key] * right[key] for key in common)
    left_norm = math.sqrt(sum(value * value for value in left.values()))
    right_norm = math.sqrt(sum(value * value for value in right.values()))
    return dot / (left_norm * right_norm) if left_norm and right_norm else 0.0


def build_grounded_answer(question: str, sources: list[Source]) -> str:
    if not sources:
        return "知识库里暂时没有找到足够相关的内容。你可以换一种问法，或先上传课程资料、校园制度、办事指南等文档。"

    compact = pick_relevant_sentences(question, sources)
    return (
        f"根据当前知识库，和“{question}”最相关的信息是：{compact} "
        "建议继续查看下方引用来源，确认具体制度、课程或流程细节。"
    )


def pick_relevant_sentences(question: str, sources: list[Source]) -> str:
    question_vector = vectorize(question)
    sentences: list[tuple[float, str]] = []
    for source in sources[:2]:
        for sentence in re.split(r"(?<=[。！？!?])\s*", source.snippet):
            sentence = sentence.strip().lstrip("#").strip()
            if len(sentence) < 8:
                continue
            sentences.append((cosine_similarity(question_vector, vectorize(sentence)), sentence))

    sentences.sort(key=lambda item: item[0], reverse=True)
    best_score = sentences[0][0] if sentences else 0
    selected = [
        sentence
        for score, sentence in sentences[:3]
        if best_score > 0 and score >= best_score * 0.35
    ]
    if not selected:
        selected = [sources[0].snippet[:220]]
    return " ".join(selected)[:420]
