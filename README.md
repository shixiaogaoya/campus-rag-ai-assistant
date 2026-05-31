# 🎓 最简单的校园知识库 RAG AI 助手

<div align="center">

[![FastAPI](https://img.shields.io/badge/FastAPI-0.116.1-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-19.1.0-61DAFB?logo=react)](https://react.dev/)
[![Python](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

一个基于 RAG（检索增强生成）的校园知识库问答系统，支持多格式文档上传、语义检索、引用溯源和大模型集成。

[功能特性](#-功能特性) • [快速开始](#-快速开始) • [技术架构](#-技术架构) • [部署指南](#-部署指南) • [开发文档](#-开发文档)

</div>

---

## 📋 项目简介

本项目面向校园制度、课程资料、办事指南等高频问答场景，提供基于 RAG 的知识库问答能力。系统支持上传 Markdown、TXT、PDF、Word 文档，通过轻量向量检索召回相关片段，并可选接入大模型生成 grounded answer。

**适用场景**：
- 校园新生入学指南问答
- 课程资料智能检索
- 行政办事流程查询
- 校规制度快速查阅

**项目亮点**：
- ✅ 无需外部向量数据库，开箱即用
- ✅ 支持中英文混合检索（字符 n-gram + 分词）
- ✅ 引用溯源，每个回答都标注来源文档和相关度
- ✅ 可选接入 DeepSeek/OpenAI-compatible 大模型
- ✅ 响应式前端，支持移动端访问

---

## ✨ 功能特性

### 核心功能

| 功能模块 | 说明 |
|---------|------|
| **文档上传** | 支持 `.md`、`.txt`、`.pdf`、`.docx` 格式，自动解析和切分 |
| **语义检索** | 基于 TF-IDF + 字符 n-gram 的轻量向量检索 |
| **引用溯源** | 展示答案来源文档、相关度评分和原文片段 |
| **大模型集成** | 可选接入 DeepSeek/OpenAI API，生成基于上下文的回答 |
| **知识库管理** | 实时查看已索引文档、切片数、字符数统计 |
| **响应式 UI** | 适配桌面端和移动端，支持无障碍访问 |

### 技术特性

- **零依赖向量库**：无需 FAISS/Chroma，使用 Python 标准库实现检索
- **增量索引**：上传文档后立即参与检索，无需重建索引
- **中文优化**：字符 n-gram 确保中文文档检索效果
- **API 优先**：RESTful 接口设计，易于集成到其他系统

---

## 🚀 快速开始

### 环境要求

- **Python**: 3.12+ （推荐 3.12，避免依赖编译问题）
- **Node.js**: 18+ （用于前端构建）
- **操作系统**: Windows / macOS / Linux

### 安装步骤

#### 1. 克隆项目

```bash
git clone https://github.com/shixiaogaoya/campus-rag-ai-assistant.git
cd campus-rag-ai-assistant
```

#### 2. 启动后端

```bash
cd backend

# 创建虚拟环境（Windows）
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1

# 创建虚拟环境（macOS/Linux）
python3.12 -m venv .venv
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

后端服务将运行在 `http://127.0.0.1:8000`

#### 3. 启动前端

打开新终端：

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将运行在 `http://127.0.0.1:5173`

#### 4. 上传测试文档

访问 `http://127.0.0.1:5173`，上传 `sample_docs` 目录下的示例文档，然后尝试提问：

- 校园卡丢失后怎么办？
- RAG 项目评分重点有哪些？
- 图书馆考试周开放到几点？

---

## 🏗️ 技术架构

### 技术栈

**后端**：
- FastAPI 0.116.1 - 高性能异步 Web 框架
- Pydantic 2.11.7 - 数据验证和序列化
- pypdf 5.8.0 - PDF 文档解析
- python-docx 1.2.0 - Word 文档解析
- httpx 0.28.1 - 异步 HTTP 客户端（大模型调用）

**前端**：
- React 19.1.0 - UI 框架
- Vite 7.0.6 - 构建工具
- Lucide React - 图标库

### 项目结构

```
campus-rag-ai-assistant/
├── backend/                    # FastAPI 后端
│   ├── app/
│   │   ├── main.py            # 接口入口（上传、列表、问答）
│   │   ├── rag.py             # RAG 核心逻辑（切分、向量化、检索）
│   │   ├── llm.py             # 大模型调用（可选）
│   │   ├── storage.py         # 文档解析（PDF/Word/Markdown/TXT）
│   │   └── schemas.py         # Pydantic 数据模型
│   ├── data/documents/        # 上传文档存储目录
│   ├── requirements.txt       # Python 依赖
│   └── .env.example           # 环境变量模板
├── frontend/                   # React 前端
│   ├── src/
│   │   ├── components/        # UI 组件
│   │   │   ├── Sidebar.jsx    # 知识库侧边栏
│   │   │   ├── Workspace.jsx  # 问答工作区
│   │   │   └── ChatMessage.jsx # 消息组件
│   │   ├── hooks/             # React Hooks
│   │   │   ├── useDocuments.js # 文档管理逻辑
│   │   │   └── useChat.js      # 问答逻辑
│   │   ├── main.jsx           # 应用入口
│   │   └── styles.css         # 全局样式
│   ├── package.json
│   └── index.html
├── sample_docs/                # 示例文档
│   ├── 校园办事指南.md
│   └── 人工智能课程说明.md
└── README.md
```

### 核心流程

```
用户提问
  ↓
前端发送 POST /chat
  ↓
后端向量化问题（TF-IDF + n-gram）
  ↓
计算与所有 chunk 的余弦相似度
  ↓
返回 Top-K 相关片段
  ↓
[可选] 调用大模型生成回答
  ↓
返回答案 + 引用来源
  ↓
前端展示结果
```

---

## 🔧 配置指南

### 接入大模型（可选）

后端默认使用抽取式回答（直接返回相关片段），无需 API key。如需接入大模型：

#### 方式 1：环境变量（推荐）

```bash
# Windows PowerShell
$env:AI_API_KEY="your-api-key"
$env:AI_BASE_URL="https://api.deepseek.com"
$env:AI_MODEL="deepseek-v4-pro"
uvicorn app.main:app --reload
```

```bash
# macOS/Linux
export AI_API_KEY="your-api-key"
export AI_BASE_URL="https://api.deepseek.com"
export AI_MODEL="deepseek-v4-pro"
uvicorn app.main:app --reload
```

#### 方式 2：.env 文件

```bash
cd backend
cp .env.example .env
```

编辑 `.env` 文件：

```env
AI_API_KEY=your-api-key
AI_BASE_URL=https://api.deepseek.com
AI_MODEL=deepseek-v4-pro
```

**支持的模型**：
- DeepSeek Chat
- OpenAI GPT-3.5/4
- 任何 OpenAI-compatible API（如 Azure OpenAI、本地 Ollama 等渠道api）

---

## 📦 部署指南

### 生产环境部署

#### 1. 构建前端

```bash
cd frontend
npm run build
```

构建产物位于 `frontend/dist/`

#### 2. 配置后端静态文件服务

编辑 `backend/app/main.py`，添加：

```python
from fastapi.staticfiles import StaticFiles

app.mount("/", StaticFiles(directory="../frontend/dist", html=True), name="static")
```

#### 3. 使用 Gunicorn 启动

```bash
cd backend
pip install gunicorn
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

#### 4. 配置 Nginx 反向代理（可选）

```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Docker 部署（推荐）

```dockerfile
# Dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./backend/
COPY frontend/dist/ ./frontend/dist/

EXPOSE 8000
CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t campus-rag-assistant .
docker run -p 8000:8000 -v $(pwd)/data:/app/backend/data campus-rag-assistant
```

---

## 📚 开发文档

### API 接口

#### 1. 健康检查

```http
GET /health
```

**响应**：
```json
{"status": "ok"}
```

#### 2. 获取文档列表

```http
GET /documents
```

**响应**：
```json
[
  {
    "document_id": "校园办事指南-a1b2c3d4.md",
    "title": "校园办事指南",
    "chunks": 5,
    "characters": 637
  }
]
```

#### 3. 上传文档

```http
POST /documents/upload
Content-Type: multipart/form-data

file: <binary>
```

**响应**：
```json
{
  "document": {
    "document_id": "新文档-e5f6g7h8.pdf",
    "title": "新文档",
    "chunks": 8,
    "characters": 1024
  },
  "message": "文档已加入知识库"
}
```

#### 4. 问答接口

```http
POST /chat
Content-Type: application/json

{
  "question": "校园卡丢失后怎么办？"
}
```

**响应**：
```json
{
  "answer": "根据当前知识库，校园卡丢失后需要...",
  "sources": [
    {
      "document_id": "校园办事指南-a1b2c3d4.md",
      "title": "校园办事指南",
      "snippet": "校园卡丢失后，请立即前往...",
      "score": 0.8523
    }
  ]
}
```

### 核心算法

#### 文档切分

```python
def split_text(text: str, chunk_size: int = 420, overlap: int = 80) -> list[str]:
    """
    滑动窗口切分文档
    - chunk_size: 每个切片的字符数
    - overlap: 相邻切片的重叠字符数
    """
```

#### 向量化

```python
def vectorize(text: str) -> Counter[str]:
    """
    TF-IDF + 字符 n-gram 向量化
    - 分词：正则提取中英文单词
    - n-gram：2-gram 和 3-gram 字符片段
    """
```

#### 相似度计算

```python
def cosine_similarity(left: Counter[str], right: Counter[str]) -> float:
    """
    余弦相似度：dot(A, B) / (||A|| * ||B||)
    """
```


---

## 🔮 后续可升级改进方向

- [ ] 集成 FAISS/Chroma 向量数据库，提升检索性能
- [ ] 增加用户登录和权限管理
- [ ] 支持问答历史记录和会话管理
- [ ] 增加回答反馈机制，统计低质量回答
- [ ] 知识库分类：课程资料、校园制度、后勤服务、就业资料
- [ ] 支持文档删除和更新
- [ ] 增加 Embedding 模型（如 BGE、M3E）
- [ ] 支持流式输出（Server-Sent Events）
- [ ] 增加单元测试和集成测试

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 开发流程

1. Fork 本仓库
2. 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 提交 Pull Request

### 代码规范

- Python: 遵循 PEP 8，使用 `black` 格式化
- JavaScript: 遵循 ESLint 规则
- 提交信息: 使用 Conventional Commits 格式

---

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

---

## 📧 联系方式

如有问题或建议，欢迎通过以下方式联系：

- 提交 [Issue](https://github.com/shixiaogaoya/campus-rag-ai-assistant/issues)

---

<div align="center">

**⭐ 如果这个项目对你有帮助，请给个 Star！**

Made with ❤️ by [shixiaogaoya](https://github.com/shixiaogaoya)

</div>
