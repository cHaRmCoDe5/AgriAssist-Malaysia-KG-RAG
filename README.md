# 🌾 AgriAssist Malaysia
## Hybrid Knowledge Graph + Retrieval-Augmented Generation (KG-RAG) Assistant

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Frontend-Streamlit-red)
![Neo4j](https://img.shields.io/badge/Knowledge_Graph-Neo4j_Aura-green)
![FAISS](https://img.shields.io/badge/Vector_DB-FAISS-orange)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI_GPT-purple)

---

# 📖 Project Overview

AgriAssist Malaysia is an AI-powered assistant designed to answer agriculture-related questions using a **Hybrid Knowledge Graph + Retrieval-Augmented Generation (KG-RAG)** architecture.

The system combines:

- 🕸 Neo4j Knowledge Graph
- 📚 FAISS Vector Database
- 🧠 OpenAI Embeddings
- 🤖 OpenAI GPT
- 💬 Streamlit Dashboard

to provide grounded, citation-based answers from Malaysian Department of Agriculture (DOA) information.

---

# 🎯 Objectives

The objectives of this project are:

- Crawl agriculture information from DOA Malaysia
- Extract meaningful content from HTML pages
- Build structured knowledge graph entities and relationships
- Store semantic embeddings in FAISS
- Perform Hybrid Retrieval (Knowledge Graph + Vector Search)
- Generate reliable AI answers
- Display citations and retrieval metrics
- Prevent hallucinations using Guardrails

---

# 🚀 Features

✅ Web Crawling

✅ HTML Content Extraction

✅ Smart HTML Cleaning

✅ Document Builder

✅ OpenAI Embeddings

✅ FAISS Vector Search

✅ Neo4j Aura Knowledge Graph

✅ Hybrid Retrieval

✅ Query Rewriting

✅ Guardrails

✅ Source Citations

✅ Retrieval Metrics

✅ Streamlit Dashboard

✅ Multilingual Knowledge Graph
- English
- Bahasa Melayu
- Tamil

---

# 🏗 System Architecture

```text
                      User Question
                            │
                            ▼
                    Query Rewriter
                            │
                            ▼
                     Guardrails Check
                            │
                            ▼
                    Hybrid Retriever
              ┌─────────────────────────┐
              │                         │
              ▼                         ▼
      Neo4j Knowledge Graph      FAISS Vector Search
              │                         │
              └────────────┬────────────┘
                           ▼
                    Prompt Builder
                           │
                           ▼
                    OpenAI GPT Model
                           │
                           ▼
              AI Generated Answer
                           │
                           ▼
         Citations + Metrics + Streamlit UI
```

---

# 📂 Project Structure

```
W3D1_KGrag/

backend/
│
├── api/
├── crawler/
├── ingestion/
├── extraction/
├── embeddings/
├── graph/
├── retrieval/
├── rag/
├── vectorstore/
├── evaluation/
└── utils/

frontend/
│
├── components/
├── services/
├── styles/
└── app.py

data/
│
├── raw_html/
├── extracted_content/
├── graph_data/
├── entities/
├── relationships/
└── vectorstore/

README.md
requirements.txt
```

---

# ⚙ Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Backend |
| Streamlit | Frontend |
| OpenAI GPT | Answer Generation |
| OpenAI Embeddings | Semantic Search |
| Neo4j Aura | Knowledge Graph |
| FAISS | Vector Database |
| BeautifulSoup | HTML Parsing |
| Requests | Web Crawling |
| NetworkX | Graph Processing |

---

# 🔄 Workflow

## Step 1

Web Crawling

↓

Collect agriculture-related web pages.

---

## Step 2

Content Extraction

↓

Extract only useful article text.

---

## Step 3

Smart Cleaning

↓

Remove menus, navigation bars, advertisements and unwanted HTML.

---

## Step 4

Document Builder

↓

Convert cleaned content into structured documents.

---

## Step 5

Embedding Generation

↓

Generate semantic embeddings using OpenAI.

---

## Step 6

Vector Database

↓

Store embeddings inside FAISS.

---

## Step 7

Knowledge Graph Construction

↓

Extract entities and relationships and store them in Neo4j Aura.

---

## Step 8

Hybrid Retrieval

↓

Retrieve relevant information from

- Knowledge Graph
- FAISS Vector Search

---

## Step 9

Answer Generation

↓

Generate final response using GPT.

---

## Step 10

Display Results

↓

Show

- AI Answer
- Citations
- Retrieval Metrics
- Knowledge Graph Context

---

# ▶ Installation

Clone repository

```bash
git clone https://github.com/yourusername/W3D1_KGrag.git
```

Create virtual environment

```bash
python -m venv myenv
```

Activate

Windows

```bash
myenv\Scripts\activate
```

Install packages

```bash
pip install -r requirements.txt
```

Create `.env`

```env
OPENAI_API_KEY=YOUR_OPENAI_API_KEY
```

---

# ▶ Run Project

Build Embeddings

```bash
python -m backend.embeddings.build_embeddings
```

Run Hybrid Retriever

```bash
python -m backend.retrieval.hybrid_graph_retriever
```

Run KG-RAG Pipeline

```bash
python -m backend.rag.pipeline
```

Launch Streamlit

```bash
streamlit run frontend/app.py
```

---

# 💬 Sample Questions

```text
How do I apply for myGAP?

What is the fee for myGAP?

Who is eligible for PA examination?

Who should I contact for PA examination?

What are the regulations for PA?

What are the benefits of myGAP?

How long is the myGAP certificate valid?
```

---

# 📸 Project Screenshots

## 1️⃣ Streamlit Dashboard

The Streamlit dashboard provides a modern interface for interacting with the AI assistant.

Features include:

- Chat Interface
- Language Selection
- Suggested Questions
- Retrieval Metrics
- Citations
- Knowledge Graph Panel
- Guardrail Status

> **Screenshot:** `images/streamlit_dashboard.png`

---

## 2️⃣ Neo4j Knowledge Graph

Knowledge is represented inside Neo4j Aura as connected entities.

Example:

```
myGAP Pesticide Free Certification Scheme
│
├── Introduction
├── Benefits
├── How to Apply
├── Service Fee Rate
├── Certification Process
└── Certificate Validity and Renewal
```

Cypher Query

```cypher
MATCH (a)-[r]->(b)
RETURN
a.name_en,
type(r),
b.name_en;
```

> **Screenshot:** `images/neo4j_graph.png`

---

## 3️⃣ Hybrid Retrieval

The Hybrid Retriever combines:

- Knowledge Graph Search
- Semantic Vector Search

before generating the final answer.

Example

```
Question

How do I apply for myGAP?

↓

Query Rewriter

↓

Knowledge Graph Search

↓

FAISS Retrieval

↓

GPT

↓

Answer + Citations
```

> **Screenshot:** `images/hybrid_retrieval.png`

---

## 4️⃣ Guardrails

Guardrails prevent the assistant from answering unrelated questions.

Example

Question

```
What is today's weather?
```

Response

```
I can only answer agriculture-related
questions from the knowledge graph.
```

> **Screenshot:** `images/guardrail.png`

---

# 📊 Example Retrieval Output

```
QUESTION

How do I apply for myGAP?

KEYWORDS

myGAP
application

GRAPH RESULTS

myGAP Certification Scheme
↓

How to Apply

VECTOR RESULTS

Relevant Agriculture Documents

↓

ANSWER

To apply for the myGAP Pesticide Free Certification Scheme,
please refer to the "How to Apply" section.

CITATIONS

Source 1
Source 2
```

---

# 🛡 Guardrails

The system only answers agriculture-related questions.

Example

```
User:

Who won yesterday football match?
```

Response

```
I can only answer agriculture-related
questions from the knowledge graph.
```

---

# 📈 Current Capabilities

✅ Hybrid KG-RAG

✅ Knowledge Graph Retrieval

✅ Vector Search

✅ Semantic Search

✅ Query Rewriting

✅ Guardrails

✅ Citations

✅ Streamlit Dashboard

✅ Multilingual Knowledge Graph

---

# ⚠ Limitations

- Some government pages contain noisy HTML.
- Certain pages provide only section headings instead of detailed information.
- Retrieval quality depends on extracted document quality.

---

# 🔮 Future Improvements

- Cross-Encoder Reranking
- LangGraph Workflow
- Better HTML Parsing
- PDF Support
- REST API Deployment
- Docker Deployment
- Voice Assistant
- Multi-turn Conversation Memory

---

# 👩‍💻 Author

**Priya**

Generative AI Learning

Week 3 Project

Hybrid Knowledge Graph + Retrieval-Augmented Generation (KG-RAG)

---

# 📜 License

This project was developed for educational and learning purposes.