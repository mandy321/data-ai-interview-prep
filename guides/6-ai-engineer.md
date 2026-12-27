# Guide 6: Applied AI / GenAI Engineer Roadmap

> **Back to main checklist:** [`../README.md`](../README.md)
> **Jump to:** [0. Analogies](#0-start-here-ai--genai-in-plain-english-analogy-sheet) · [1. Sources](#1-best-free-sources-pick-just-these-4) · [2. Core Checklist](#2-core-applied-ai-checklist-learning-order) ([LLMs](#21-llm-basics--prompting) · [Embeddings](#22-embeddings--vector-search) · [RAG](#23-rag-retrieval-augmented-generation--1-most-asked-topic) · [Agents](#24-tool-calling-langchain-langgraph-memory--mcp) · [Production](#25-evaluation-observability-updates-security--resilience) · [Serving](#26-serving-layer-backend--deployment)) · [3. Projects](#3-two-weekend-portfolio-projects-add-to-resume) · [4. ML & Transformers](#4-ml-transformers--inference-essentials) · [5. 25 Flashcards](#5-top-25-ai-engineer-interview-flashcards-click-to-reveal)

Focused on **Applied AI / GenAI / Data + AI Engineer** roles (3–4 YoE).
You do **NOT** need a PhD, calculus, or training transformers from scratch — companies hire you to **build reliable Python + data pipelines around LLMs** (which pairs directly with real **Python, SQL, and cloud** experience).

> **How to use this page (beginner-friendly pace):** Don't read it top-to-bottom on Day 1.
> - **Weeks 1–3:** Read **only Section 0 (Analogies)** (5 min).
> - **Weeks 4–6:** Work through **Section 2** & build **Section 3** (RAG + Text-to-SQL projects).
> - **Weeks 7–8:** Skim **Section 4** and drill **Section 5 (25 Flashcards)** out loud.

---

## 0. Start Here: AI / GenAI in Plain English *(Analogy Sheet)*

Every jargon term explained like talking to a friend:

| Term | Plain-English Analogy | Learn Here |
| --- | --- | --- |
| **LLM** *(GPT, Gemini, Claude)* | **Super-smart autocomplete** trained on billions of pages — predicts the next word-piece one step at a time | [Hugging Face LLM Intro](https://huggingface.co/learn/llm-course/chapter1/1) |
| **Token** | **Word-pieces** (~4 characters ≈ 1 token). APIs charge & limit context by tokens | [Hugging Face Tokenizers](https://huggingface.co/learn/llm-course/chapter2/4) |
| **Context Window** | The LLM's **desk space** — only so many pages (prompt + history + tool output + reply) fit on the desk at once | [Gemini Long Context Docs](https://ai.google.dev/gemini-api/docs/long-context) |
| **Embedding** | **GPS coordinates for meaning** — *"postponed"* and *"delayed"* land right next to each other on the map | [Pinecone: Vector Embeddings](https://www.pinecone.io/learn/vector-embeddings/) |
| **Vector Database** *(`pgvector`, Chroma, Pinecone)* | A **library organized by topic/meaning** instead of alphabetical order | [Pinecone: What is a Vector DB?](https://www.pinecone.io/learn/vector-database/) |
| **RAG** *(Retrieval-Augmented Generation)* | **An open-book exam!** Instead of letting the LLM guess from memory, you first look up the right pages from your PDFs/DB, hand them to the LLM, and say *"answer ONLY using these pages"* | [Google Cloud: What is RAG?](https://cloud.google.com/use-cases/retrieval-augmented-generation) · [AWS RAG Guide](https://aws.amazon.com/what-is/retrieval-augmented-generation/) |
| **Fine-Tuning** *(vs RAG)* | RAG = handing a doctor a **reference book**; Fine-tuning = sending them to **medical school** to change *how* they think/format answers | [Google: RAG vs Fine-Tuning](https://cloud.google.com/use-cases/retrieval-augmented-generation) |
| **Reranker** | Fast librarian grabs **20 books** → careful expert reads those 20 and picks the **best 3** | [Pinecone: Rerankers](https://www.pinecone.io/learn/series/rag/rerankers/) |
| **Function / Tool Calling** | Giving the LLM **hands** — it asks *your Python code* to run SQL or hit an API, reads the result, then replies | [Gemini Function Calling](https://ai.google.dev/gemini-api/docs/function-calling) |
| **Agent** *(vs Chain)* | Chain = fixed **recipe** (Step 1 → 2 → 3); Agent = **chef** who checks the taste, looks up a tool, and loops until done | [Anthropic: Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) |
| **LangChain vs LangGraph** | **LangChain** = straight assembly line · **LangGraph** = **flowchart with loops, branches & memory** | [LangChain Academy (Free)](https://academy.langchain.com/) |
| **MCP** *(Model Context Protocol)* | **USB-C for AI tools** — one standard plug to connect any AI app to any DB, GitHub, or API | [MCP Introduction](https://modelcontextprotocol.io/introduction) |
| **Eval / Golden Dataset** | **Unit tests for AI** — 30–50 real Q&A pairs re-run after every prompt change so you *know* if accuracy improved or broke | [Ragas Docs](https://docs.ragas.io/) |
| **Hallucination** | Confident guessing when the LLM has no real source — like a student bluffing an exam answer | [Google: AI Hallucinations](https://cloud.google.com/discover/what-are-ai-hallucinations) |

---

## 1. Best Free Sources *(Pick Just These 4)*
1. **Hands-on Short Courses:** [DeepLearning.AI Short Courses (free)](https://www.deeplearning.ai/short-courses/) — *Building Systems with the LLM API*, *Building & Evaluating Advanced RAG*, *Functions, Tools and Agents*
2. **LangChain & LangGraph (Official Free):** [LangChain Academy](https://academy.langchain.com/) — start with *Introduction to LangGraph* (nodes, edges, state, memory, human-in-the-loop)
3. **LLM Engineering Course (Free GitHub):** [mlabonne/llm-course](https://github.com/mlabonne/llm-course) — focus only on the **LLM Engineer** track (skip LLM Scientist)
4. **Google GenAI / Gemini Docs:** [Google AI for Developers (Gemini Docs)](https://ai.google.dev/gemini-api/docs) — structured outputs, embeddings, function calling, caching
5. **Quick Reading:** [Top 25 RAG Questions Asked in AI Engineer Interviews](https://medium.com/@rajeshmane711/top-25-rag-questions-asked-in-ai-engineer-interviews-760ce882116e)

---

## 2. Core Applied AI Checklist *(Learning Order)*

### 2.1 LLM Basics & Prompting
- [ ] [**How an LLM works:** neural net predicting next-token probabilities one token at a time (autoregressive)](https://huggingface.co/learn/llm-course/chapter1/1)
- [ ] [**Tokens vs Embeddings:**](https://huggingface.co/learn/llm-course/chapter2/4) *Tokens* = text pieces processed by the LLM; *Embeddings* = numerical vectors capturing *semantic meaning* (*"postponed"* ≈ *"delayed"*)
- [ ] [**Why LLMs hallucinate:**](https://cloud.google.com/discover/what-are-ai-hallucinations) missing/outdated knowledge, ambiguous prompts, insufficient context — they predict *plausible* text, not verified truth
- [ ] [Context window](https://ai.google.dev/gemini-api/docs/long-context) (active budget: prompt + history + tool outputs + reply) vs external long-term memory
- [ ] [**Sampling (`temperature`, `top_p`, `top_k`, `max_tokens`):**](https://huggingface.co/blog/how-to-generate) `temperature` scales randomness; **Top-K** keeps top `K` tokens; **Top-P** keeps smallest set summing to probability `P` (adapts dynamically)
- [ ] [**Prompting techniques:**](https://www.promptingguide.ai/techniques) **Zero-shot** (no examples) · **Few-shot** (2–3 examples) · **Chain-of-Thought** (step-by-step reasoning) · **ReAct** (Reason → Act/Tool → Observe) · System/User/Assistant roles
- [ ] **Structured Outputs ([JSON Schema](https://json-schema.org/) / [Pydantic](https://docs.pydantic.dev/latest/))** — never regex-parse free-text LLM output in production!
- [ ] [**Streaming responses (SSE)**](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) to cut perceived wait time

### 2.2 Embeddings & Vector Search
- [ ] [What an embedding is](https://www.pinecone.io/learn/vector-embeddings/) (text → dense float vector representing *meaning*, not keywords)
- [ ] [**Cosine similarity** vs dot product vs L2 distance](https://www.pinecone.io/learn/vector-similarity/)
- [ ] Vector DBs & ANN indexes: [`pgvector`](https://github.com/pgvector/pgvector) (PostgreSQL / **Cloud SQL** — ties to your resume! Supports [HNSW/IVFFlat](https://github.com/pgvector/pgvector#indexing)) · [Chroma](https://docs.trychroma.com/) · [Qdrant](https://qdrant.tech/documentation/) · [FAISS](https://github.com/facebookresearch/faiss) · [Pinecone](https://docs.pinecone.io/)
- [ ] [**Hybrid search:** combining keyword search (**BM25**) + vector search via RRF](https://www.pinecone.io/learn/hybrid-search-intro/) (fixes exact-term misses like SKU/order IDs!)

### 2.3 RAG (Retrieval-Augmented Generation) — **#1 Most Asked Topic**
> **What is RAG? (Start here first!):** LLMs don't know your company's private PDFs/databases and forget recent facts. **RAG** fixes that like an **open-book exam**: **(1)** find the most relevant snippets from *your* data → **(2)** paste them into the LLM's prompt → **(3)** ask the LLM to answer *only* from those snippets with citations.
> **Best free intros to read first:** [Google Cloud — What is RAG?](https://cloud.google.com/use-cases/retrieval-augmented-generation) · [IBM — What is RAG?](https://www.ibm.com/think/topics/retrieval-augmented-generation) · [AWS — What is RAG?](https://aws.amazon.com/what-is/retrieval-augmented-generation/) · [Hugging Face — RAG Cookbook](https://huggingface.co/learn/cookbook/en/advanced_rag) · [Pinecone — RAG Guide](https://www.pinecone.io/learn/retrieval-augmented-generation/)

- [ ] **Ingestion pipeline** *(just like ETL!)*: load docs → clean → [**chunk** (recursive vs fixed vs semantic, with 10–15% overlap)](https://www.pinecone.io/learn/chunking-strategies/) → embed → store with metadata (`doc_id`, `source`, `tenant_id`, `version`, `content_hash`)
- [ ] **Multi-format docs, PDFs & Excel:** plain text/MD (direct) · PDFs with tables/images/charts → preserve structure as **Markdown/HTML** ([`Docling`](https://docling-project.github.io/docling/) / [`Unstructured`](https://docs.unstructured.io/) / [`pdfplumber`](https://github.com/jsvine/pdfplumber) / [`PyMuPDF`](https://pymupdf.readthedocs.io/) / [`pypdf`](https://pypdf.readthedocs.io/)) + vision LLM for charts · `.docx` ([`python-docx`](https://python-docx.readthedocs.io/)) · scanned docs → OCR ([Tesseract](https://tesseract-ocr.github.io/), [Google Document AI](https://cloud.google.com/document-ai/docs), [Azure Document Intelligence](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/)) · **Excel/spreadsheets:** load into SQL/[DuckDB](https://duckdb.org/docs/)/Postgres + Text-to-SQL tool for exact math (never blindly split rows!)
- [ ] **Query pipeline:** embed query → retrieve top-`k` → *(optional)* [**rerank** (cross-encoder)](https://www.pinecone.io/learn/series/rag/rerankers/) → inject with source tags → generate **with citations**
- [ ] [**Classic RAG vs Agentic RAG:**](https://langchain-ai.github.io/langgraph/tutorials/rag/langgraph_agentic_rag/) classic = fixed single-pass *retrieve → generate*; **Agentic RAG** = LLM dynamically decides *whether* to retrieve, rewrite queries, decompose multi-doc questions, or verify in a loop
- [ ] [**Common RAG failure modes & fixes:**](https://www.anthropic.com/news/contextual-retrieval)
  - *Wrong chunks / missing IDs* → better chunking, metadata pre-filtering, hybrid search (BM25 + vector), reranking
  - *Right chunks retrieved, poor answer* → [**Lost in the middle**](https://arxiv.org/abs/2307.03172), noisy/conflicting chunks, weak grounding prompt, context truncated
  - *Question spans 5 docs* → [**query decomposition**](https://python.langchain.com/docs/how_to/MultiQueryRetriever/) (sub-questions → retrieve → dedup/rerank → budget context)
  - *10K → 1M docs* → flat scan breaks → **HNSW/IVFFlat ANN index**, metadata pre-filters, incremental hash upserts, sharding / dedicated vector DB

### 2.4 Tool Calling, LangChain, LangGraph, Memory & MCP
- [ ] **SDKs first, frameworks second:** know raw **[OpenAI Python SDK](https://platform.openai.com/docs/quickstart) / [Google GenAI SDK](https://ai.google.dev/gemini-api/docs/quickstart)** before adding LangChain/LangGraph
- [ ] [**Function / Tool calling:**](https://ai.google.dev/gemini-api/docs/function-calling) LLM emits structured JSON args → **your Python code** executes the tool (SQL, API, calculator) → returns result → LLM answers
- [ ] **[LangChain](https://python.langchain.com/docs/introduction/) vs [LangGraph](https://langchain-ai.github.io/langgraph/):**
  - **LangChain:** glue for prompts, loaders, splitters, retrievers, and model wrappers (linear chains)
  - **LangGraph:** stateful **directed graph** for agents — **State** flows through **Nodes** (functions/LLM calls) connected by **Edges** (normal or conditional routing), with **Checkpointers** (Postgres/Redis) for pause/resume & memory
- [ ] [**Single vs Multi-Agent patterns:**](https://www.anthropic.com/engineering/building-effective-agents) start with **1 agent + good tools**; split into [**supervisor + specialist sub-agents**](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) only when tools/prompts bloat, permissions differ, or tasks run in parallel
- [ ] [**Conversation Memory & Context Bloat:**](https://langchain-ai.github.io/langgraph/concepts/memory/)
  - *Short-term:* per-`thread_id` sliding window of last `N` turns + rolling summary
  - *Long-term:* user facts/preferences in DB/`pgvector`, retrieved only when relevant
  - *Prevent bloat:* summarize old turns, truncate verbose tool outputs, pass only top-`k` reranked chunks
- [ ] [**MCP (Model Context Protocol):**](https://modelcontextprotocol.io/specification/2025-03-26) Host/Client ↔ **MCP Server** over **JSON-RPC 2.0** (`stdio` locally or HTTP remotely), exposing **Tools** (actions), **Resources** (read-only data), and **Prompts** (templates)
- [ ] [Guardrails](https://github.com/guardrails-ai/guardrails): max step limits, timeouts, retries, read-only SQL permissions for Text-to-SQL

### 2.5 Evaluation, Observability, Updates, Security & Resilience
- [ ] [**Incremental RAG updates, dedup & failure recovery:**](https://python.langchain.com/docs/how_to/indexing/) store `doc_id`, `chunk_id`, `version`, `content_hash` (SHA-256) → dedup identical uploads → embed updated chunks into **staging (`active=false`)** → flip atomically to `active=true` and delete old version *only when all chunks succeed* (fixes half-failed ingestion + stale reads!)
- [ ] [**Evaluation & Golden Dataset:**](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/) deterministic checks (JSON schema, latency, tokens, citations) + **retrieval metrics** ([**Recall@k, MRR, NDCG**](https://www.pinecone.io/learn/offline-evaluation/)) + **RAG metrics ([Ragas](https://docs.ragas.io/))** (faithfulness, answer relevance, context precision/recall) + **LLM-as-a-judge** on a fixed 30–50 Q golden set (CI gate before prompt/model changes!)
- [ ] **Debugging & Tracing:** log every node (prompt, chunks, tool args/output, latency, tokens) via **[LangSmith](https://docs.smith.langchain.com/) / [OpenTelemetry](https://opentelemetry.io/docs/) / structured logs**
- [ ] [**Output Consistency:**](https://cookbook.openai.com/examples/reproducible_outputs_with_the_seed_parameter) control `temperature=0`, fixed `seed`, pinned model version, deterministic retrieval order, structured enums, TTL caching, and math in code; align clients on *consistent facts/decisions* (GPU batching & provider updates prevent 100% identical wording)
- [ ] [**Cost, Latency & Scaling:**](https://ai.google.dev/gemini-api/docs/caching) exact/semantic caching (with TTL), model routing (small fast model for simple tasks), streaming, parallel tool calls, stateless async workers, Redis/queue for slow jobs
- [ ] [**Provider Outage Resilience:**](https://docs.litellm.ai/docs/routing) timeouts + exponential backoff retries → circuit breaker → **fallback provider/model** → cached/graceful degradation
- [ ] **Practical Python coding drills:** retry + exponential backoff wrapper ([`tenacity`](https://tenacity.readthedocs.io/)), `@timer`/token-logging decorator, token counting ([`tiktoken`](https://github.com/openai/tiktoken))
- [ ] **Enterprise Security & Access Control:** [**RBAC at retrieval time**](https://docs.pinecone.io/guides/data/filter-with-metadata) (`WHERE allowed_groups && user_groups` & `tenant_id` isolation — never rely on the prompt to hide secrets!) + [**prompt injection defenses**](https://owasp.org/www-project-top-10-for-large-language-model-applications/) + PII masking ([Microsoft Presidio](https://microsoft.github.io/presidio/)) + [**Azure OpenAI**](https://learn.microsoft.com/en-us/azure/ai-services/openai/) / [**Vertex AI**](https://cloud.google.com/vertex-ai/generative-ai/docs) / [**AWS Bedrock**](https://docs.aws.amazon.com/bedrock/) for private enterprise networking & IAM

### 2.6 Serving Layer (Backend & Deployment)
- [ ] **[FastAPI](https://fastapi.tiangolo.com/)** basics: `POST /ask`, [Pydantic](https://docs.pydantic.dev/latest/) models, async endpoints, streaming
- [ ] **FastAPI vs [Flask](https://flask.palletsprojects.com/):** FastAPI = async-native, Pydantic validation, auto OpenAPI docs, fast (great for LLM APIs); Flask = simpler/sync-first
- [ ] [**Securing FastAPI:**](https://fastapi.tiangolo.com/tutorial/security/) JWT/OAuth2 auth, rate limiting, strict Pydantic validation, [Secret Manager](https://cloud.google.com/secret-manager/docs/overview), CORS allowlist, timeouts, least-privilege DB roles
- [ ] [**HTTP methods:**](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods) `GET` (read), `POST` (create/trigger), `PUT` (full replace), `PATCH` (partial update), `DELETE` (remove)
- [ ] **Deployment:** **[Docker](https://docs.docker.com/get-started/)** container → **[Cloud Run](https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service)** / Kubernetes autoscaling + CI eval gate
- [ ] **Hybrid Design Example — Resume-Matching Engine:** parse resumes & JDs → structured JSON (skills, YoE) → **hybrid score** (exact skill overlap + embedding cosine similarity) → rerank & explain match gaps

---

## 3. Two Weekend Portfolio Projects *(Add to Resume!)*

Shipping **1–2 real deployed AI + Data projects** turns you from *"Data Engineer learning AI"* into *"Data + Applied AI Engineer"*:

1. **Project A — Data-Backed RAG Assistant *(Best for Resume!)***
   - Ingest PDFs/docs/notes → [chunk](https://www.pinecone.io/learn/chunking-strategies/) + [embed](https://www.pinecone.io/learn/vector-embeddings/) → store in [`pgvector` (Postgres)](https://github.com/pgvector/pgvector) or [Chroma](https://docs.trychroma.com/)/[Qdrant](https://qdrant.tech/documentation/) → [hybrid search](https://www.pinecone.io/learn/hybrid-search-intro/) + citations → [FastAPI](https://fastapi.tiangolo.com/) endpoint + simple UI
   - **Bonus flex:** Add a **golden eval script** (`eval.py`) using [Ragas](https://docs.ragas.io/) measuring retrieval hit-rate on 20 test questions!
2. **Project B — Safe Text-to-SQL Analytics Copilot**
   - Plain-English question → LLM calls a [schema tool](https://ai.google.dev/gemini-api/docs/function-calling) → generates **read-only SQL** → validates/runs on [SQLite](https://docs.python.org/3/library/sqlite3.html)/[Postgres](https://www.postgresql.org/docs/current/)/[BigQuery](https://cloud.google.com/bigquery/docs/introduction) → returns table + explanation
   - **Bonus flex:** Directly connects your **SQL** strength with **Applied AI**!

---

## 4. ML, Transformers & Inference Essentials

Enterprise & consulting AI rounds often mix **Applied GenAI** with a quick check on **ML/DL fundamentals**:

- [**Classic ML models (high-level):**](https://developers.google.com/machine-learning/crash-course)
  - *Supervised:* [Linear/Logistic Regression](https://scikit-learn.org/stable/modules/linear_model.html), [Decision Trees / Random Forest](https://scikit-learn.org/stable/modules/ensemble.html), [XGBoost](https://xgboost.readthedocs.io/en/stable/) (tabular king!), [**SVM**](https://scikit-learn.org/stable/modules/svm.html) (max-margin hyperplane + *kernel trick*), [**KNN**](https://scikit-learn.org/stable/modules/neighbors.html) (*lazy learner* — predicts from `k` nearest neighbors at query time)
  - *Unsupervised:* [K-Means](https://scikit-learn.org/stable/modules/clustering.html#k-means), [PCA](https://scikit-learn.org/stable/modules/decomposition.html#pca) · [*Reinforcement Learning:*](https://huggingface.co/learn/deep-rl-course/unit1/introduction) reward/penalty learning (robotics, RLHF)
  - *NLP basics:* [**Stemming vs Lemmatization**](https://www.nltk.org/howto/stem.html) (chopping suffixes roughly vs dictionary base form)
  - *Quickfire — "Why need an LLM if you have a vector DB?"* A vector DB only **retrieves** raw chunks; the **LLM** synthesizes, reasons, follows instructions, and writes the grounded answer.
- [**Overfitting & prevention:**](https://developers.google.com/machine-learning/crash-course/overfitting/overfitting) memorizing training noise → fixes: more data, train/val/test split, cross-validation, L1/L2 regularization, dropout, early stopping, simpler model.
- [**Class imbalance & FP vs FN metrics:**](https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall) never trust raw *accuracy*! Use class weights / SMOTE (train only) / undersampling. **Precision** when *false positives* hurt (spam); **Recall** when *false negatives* hurt (fraud/cancer); **F1 / PR-AUC** for balance.
- [**Neural network basics:**](https://developers.google.com/machine-learning/crash-course/neural-networks) input → hidden → output layers, weights/biases, activations (`ReLU`, `Sigmoid`, `Softmax`), loss function, **forward pass → backprop → gradient descent**. *(Know how to code a tiny 1-neuron forward pass + MSE loss in Python/NumPy.)*
- [**Transformers & Self-Attention:**](https://jalammar.github.io/illustrated-transformer/) processes all tokens in parallel (positional encoding). **Self-attention (`Q`, `K`, `V`)** lets every word attend to every other word via `softmax(QK^T / sqrt(d_k)) V`.
- [**BERT vs GPT:**](https://huggingface.co/learn/llm-course/chapter1/5) BERT = *encoder-only* (bidirectional understanding: classification, embeddings, NER); GPT/Gemini = *decoder-only* (autoregressive text generation).
- [**LoRA**](https://arxiv.org/abs/2106.09685) & [**QLoRA:**](https://arxiv.org/abs/2305.14314) PEFT ([Hugging Face PEFT](https://huggingface.co/docs/peft/index)) — **LoRA** freezes base weights and trains tiny low-rank adapters; **QLoRA** runs LoRA on a **4-bit quantized** base model to fit on 1 GPU.
- **Optimizing slow LLM inference:** [**Quantization**](https://huggingface.co/docs/transformers/quantization/overview) (FP16 → INT8/INT4) · [**KV cache**](https://huggingface.co/docs/transformers/kv_cache) (reuse past key/value tensors) · continuous batching ([**vLLM**](https://docs.vllm.ai/)) · [**speculative decoding**](https://huggingface.co/blog/assisted-generation) · [**FlashAttention**](https://huggingface.co/docs/transformers/perf_infer_gpu_one#flashattention-2) · [**distillation**](https://huggingface.co/learn/llm-course/chapter1/4) / model routing.
- [**Generative image models (rare trivia — 1-line only):**](https://www.ibm.com/think/topics/generative-ai) **GAN** (*forger vs detective*) · **VAE** (*lossy compressor + sketch artist* latent space) · [**Diffusion**](https://huggingface.co/learn/diffusion-course/unit0/1) (*un-blurring TV static* step-by-step — Stable Diffusion / Flux / Imagen).

---

## 5. Top 25 AI Engineer Interview Flashcards *(Click to Reveal)*

> **Tip:** Say your answer out loud for 30 seconds **before** clicking to reveal!

### A. RAG & Retrieval (1–8)

1. <details><summary><strong>RAG vs Fine-tuning — when do you choose each?</strong></summary>

   - **Answer:** Use **RAG** for *changing, private, or citable facts* (docs, policies, DBs). Use **Fine-tuning** (LoRA/QLoRA) only to teach *consistent style, tone, JSON format, or niche domain language*. Most teams start with **RAG first** (cheaper, faster, updatable, zero retraining).
   - **Analogy:** RAG = **open-book exam**; Fine-tuning = **medical school**.
   - **Learn:** [Google Cloud — RAG vs Fine-Tuning](https://cloud.google.com/use-cases/retrieval-augmented-generation)
   </details>

2. <details><summary><strong>What are your RAG application's data sources, and how do you ingest data?</strong></summary>

   - **Answer:** Treat ingestion exactly like a **Data Engineering ETL pipeline**: load PDFs/Word/HTML/SQL rows/APIs → parse & clean (convert tables to Markdown, OCR scanned pages) → split into overlapping chunks with metadata (`doc_id`, `source`, `updated_at`, `tenant_id`, `content_hash`) → generate embeddings → upsert idempotently.
   - **Analogy:** Turning messy cardboard boxes of receipts into **labeled, indexed folders** before anyone ever asks a question.
   - **Learn:** [Pinecone — Chunking Strategies](https://www.pinecone.io/learn/chunking-strategies/) · [Docling (PDF/Tables)](https://docling-project.github.io/docling/)
   </details>

3. <details><summary><strong>Which chunking strategy do you use, and how do you pick size &amp; overlap?</strong></summary>

   - **Answer:** Default to **recursive character splitting** (~500–800 tokens, 10–15% overlap) so paragraphs stay intact and facts near boundaries aren't sliced in half. Use structure-aware splitting for Markdown/code/tables, and tune size on your golden eval set (FAQs: 200–400; legal/narrative: 800–1200).
   - **Analogy:** Overlapping **puzzle pieces** slightly so no word falls into the crack between pages.
   - **Learn:** [Pinecone — Chunking Strategies](https://www.pinecone.io/learn/chunking-strategies/)
   </details>

4. <details><summary><strong>Why do you use hybrid search (BM25 + semantic search)?</strong></summary>

   - **Answer:** **Vector (semantic) search** finds *meaning and synonyms* (*"refund policy"* ↔ *"return rules"*), while **BM25 (keyword) search** nails *exact matches* like SKUs, order IDs, error codes, and names. Run both, then merge ranked lists using **RRF (Reciprocal Rank Fusion)** before optional reranking.
   - **Analogy:** Asking **two librarians** at once — one who knows *themes* (semantic) and one who checks *exact spellings* (BM25).
   - **Learn:** [Pinecone — Hybrid Search](https://www.pinecone.io/learn/hybrid-search-intro/)
   </details>

5. <details><summary><strong>What is a reranker, and why use it after top-<code>k</code> retrieval?</strong></summary>

   - **Answer:** Bi-encoder vector search scans 1M chunks fast, so you fetch top-`20` candidates quickly — then a slower, sharper **cross-encoder reranker** reads `(query, chunk)` *together* to pick the true best `3–5` chunks for the LLM prompt.
   - **Analogy:** **Round 1 resume screening** (fast scan → top 20) followed by **deep human interview** (accurate → top 3 hires).
   - **Learn:** [Pinecone — Rerankers](https://www.pinecone.io/learn/series/rag/rerankers/)
   </details>

6. <details><summary><strong>Your RAG bot gives wrong answers — retrieval problem or generation problem?</strong></summary>

   - **Answer:** Inspect the **retrieved chunks** *before* looking at the final answer. Right fact missing → **retrieval bug** (fix chunking, metadata filter, hybrid search, embeddings, reranker). Right fact *present* yet answer wrong → **generation bug** (fix prompt grounding, context order / *lost in the middle*, model strength).
   - **Analogy:** If a cook makes bad pasta, check **first** whether they were handed salt instead of sugar (retrieval) or whether they burned it (generation).
   - **Learn:** [Ragas Metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/)
   </details>

7. <details><summary><strong>How do you update a specific chunk among 1 million records without reprocessing everything?</strong></summary>

   - **Answer:** Give every document a stable `doc_id`, `version`, and **SHA-256 `content_hash`**. On update, skip unchanged docs, embed *only* changed chunks into **staging (`active=false`)**, and once **all** succeed, atomically flip to `active=true` and delete old chunks for that `doc_id`. (Exact same idea as DE incremental CDC + staging-then-swap!)
   - **Analogy:** Replacing **one burnt-out bulb** in a building instead of rewiring all 10 floors.
   - **Learn:** [LangChain Indexing API](https://python.langchain.com/docs/how_to/indexing/)
   </details>

8. <details><summary><strong>Why do you use <code>pgvector</code>, and how do you select a vector database?</strong></summary>

   - **Answer:** **`pgvector`** is the best default when you already run PostgreSQL / **Cloud SQL** — zero extra infra, ACID transactions, exact SQL joins & RBAC metadata filters (`WHERE tenant_id = ...`), and HNSW indexing handles millions of vectors. Move to a dedicated vector DB (Qdrant, Pinecone, Milvus) at tens/hundreds of millions of vectors or extreme QPS.
   - **Analogy:** Adding a **new shelf inside your existing kitchen** (`pgvector`) vs renting a **separate warehouse** (Pinecone/Qdrant).
   - **Learn:** [`pgvector` GitHub](https://github.com/pgvector/pgvector) · [Qdrant Docs](https://qdrant.tech/documentation/) · [Pinecone Docs](https://docs.pinecone.io/)
   </details>

### B. Agents, Tool Calling, LangGraph & Memory (9–14)

9. <details><summary><strong>What are OpenAI and Google GenAI SDKs, and when do you use them?</strong></summary>

   - **Answer:** Official thin Python libraries to call OpenAI / Gemini APIs directly (chat, embeddings, structured outputs, tools, streaming). **Use raw SDKs first** for simple, fast, easy-to-debug apps; add **LangChain / LangGraph** only when you genuinely need complex multi-step state, loops, checkpoints, or multi-provider swaps.
   - **Analogy:** Driving a **car directly** (SDK) vs hiring a **logistics platform** (LangGraph) for 10 delivery trucks.
   - **Learn:** [OpenAI SDK Quickstart](https://platform.openai.com/docs/quickstart) · [Google GenAI SDK Quickstart](https://ai.google.dev/gemini-api/docs/quickstart)
   </details>

10. <details><summary><strong>How does function/tool calling actually work under the hood?</strong></summary>

    - **Answer:** The LLM **never executes code itself**. You pass tool schemas (name, description, JSON args). The LLM returns JSON like `{"tool": "run_sql", "args": {"query": "..."}}`. **Your Python code** validates & executes it, sends the result back, and the LLM writes the final reply.
    - **Analogy:** A **manager** passing a sticky note asking an **assistant** to check Excel, reading the number returned, and replying to the client.
    - **Learn:** [Gemini Function Calling](https://ai.google.dev/gemini-api/docs/function-calling)
    </details>

11. <details><summary><strong>How do graph nodes work, and how does your agent workflow execute?</strong></summary>

    - **Answer:** In LangGraph, a shared **State** (dict/Pydantic) flows through **Nodes** (functions/LLM calls returning state updates). **Edges** connect nodes — normal edges go A → B; **conditional edges** inspect State (e.g., *"retrieval good enough?"*) to route, retry, loop, or finish at `END` (always set a max-steps limit!).
    - **Analogy:** A **board game**: State is the scorecard, each Node is a square doing one action, and Conditional Edges are arrows saying *"rolled 6? go right; else loop back."*
    - **Learn:** [LangGraph Docs](https://langchain-ai.github.io/langgraph/) · [LangChain Academy (Free)](https://academy.langchain.com/)
    </details>

12. <details><summary><strong>How do you design multi-agent architecture and enable agent communication?</strong></summary>

    - **Answer:** **Start with 1 agent + clear tools.** Split only when prompts/tools bloat, permissions differ, or tasks run in parallel. Use a **supervisor/router pattern** delegating to focused specialists (*SQL Agent*, *Doc Search Agent*) via **shared typed State** or structured tool calls — avoid chaotic free-text agent-to-agent chat loops.
    - **Analogy:** A **clinic receptionist** (supervisor) routing patients to specialists using a clean **medical chart** (typed State).
    - **Learn:** [LangGraph Multi-Agent](https://langchain-ai.github.io/langgraph/concepts/multi_agent/) · [Anthropic — Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)
    </details>

13. <details><summary><strong>How do you store conversation history and manage short-term vs long-term memory?</strong></summary>

    - **Answer:** **Short-term (session) memory** saves the active `thread_id`'s recent messages + rolling summary in **Postgres / Redis** (LangGraph checkpointer) so chats survive restarts. **Long-term (cross-session) memory** extracts durable facts/preferences into a **DB / `pgvector`** and retrieves only relevant ones later.
    - **Analogy:** **Short-term** = today's **open chat tab**; **Long-term** = your **contacts notebook** remembering preferences months later.
    - **Learn:** [LangGraph Memory Concepts](https://langchain-ai.github.io/langgraph/concepts/memory/)
    </details>

14. <details><summary><strong>How do you handle context window bloat?</strong></summary>

    - **Answer:** Keep only what the LLM needs *now*: **(1)** sliding window of last `N` turns + **rolling summary** of older turns, **(2)** truncate verbose tool/SQL outputs, **(3)** pass only top-`k` **reranked** chunks, and **(4)** store long-term facts externally in DB/`pgvector`.
    - **Analogy:** Cleaning your **study desk** — keep today's notes in front of you and file last month's pages back into the cabinet.
    - **Learn:** [Gemini Long Context Docs](https://ai.google.dev/gemini-api/docs/long-context)
    </details>

### C. Production, Debugging, Scaling & Reliability (15–21)

15. <details><summary><strong>Explain your project's overall architecture.</strong></summary>

    - **Answer:** 5 clean layers: **(1) Sources** (PDFs/docs/DBs) → **(2) Ingestion** (clean, chunk, embed, upsert into `pgvector`) → **(3) API/Orchestration** (FastAPI + LangGraph/SDK with tools & guardrails) → **(4) LLM + Caching** (structured output, citations, streaming) → **(5) Observability & Evals** (step tracing + golden test set).
    - **Analogy:** A **restaurant**: groceries arrive (ingestion), sit on labeled shelves (vector DB), chef cooks from recipes (agent + LLM), waiters serve fast (streaming), inspector tastes random plates (evals).
    - **Learn:** [Google Cloud — RAG Overview](https://cloud.google.com/use-cases/retrieval-augmented-generation) · [FastAPI Docs](https://fastapi.tiangolo.com/)
    </details>

16. <details><summary><strong>How do you reduce your AI agent's response latency?</strong></summary>

    - **Answer:** **(1) Stream** tokens (SSE), **(2) route** simple queries to smaller/faster models, **(3) trim context** (fewer reranked chunks), **(4) cache** repeated exact/semantic queries (with TTL), **(5) parallelize** independent tool calls, and **(6) remove extra graph hops**.
    - **Analogy:** **Pre-prep popular dishes** (cache), send simple orders to **junior cooks** (small model), and serve the **appetizer first** (streaming).
    - **Learn:** [Gemini Caching Docs](https://ai.google.dev/gemini-api/docs/caching) · [MDN Streaming (SSE)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events)
    </details>

17. <details><summary><strong>How do you debug and fix issues in your AI agent?</strong></summary>

    - **Answer:** Enable **step-by-step tracing** (prompt, retrieved chunks, tool args/output, latency, tokens per node). Isolate *where* it broke: retrieval bug vs tool/schema bug vs prompt/model bug. Fix that layer and **add the failing case to your golden eval set** so it never regresses.
    - **Analogy:** Tracing a **broken water pipe** room by room instead of repainting the whole wall blindly.
    - **Learn:** [LangSmith Tracing](https://docs.smith.langchain.com/) · [OpenTelemetry](https://opentelemetry.io/docs/)
    </details>

18. <details><summary><strong>How do you ensure accurate, reliable, and trustworthy AI responses?</strong></summary>

    - **Answer:** Layer 5 defenses: **(1)** grounded prompt (*"answer ONLY from context; say 'I don't know'"*), **(2)** inline citations, **(3)** hybrid search + reranking, **(4)** structured JSON (Pydantic) + `temperature=0` + math/rules in code, and **(5)** automated evals (faithfulness, groundedness) before every release.
    - **Analogy:** A **journalist** who checks two sources, cites page numbers, uses a calculator, and has an editor verify before publishing.
    - **Learn:** [Anthropic — Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval) · [Ragas Docs](https://docs.ragas.io/)
    </details>

19. <details><summary><strong>How do you deploy AI agents into production?</strong></summary>

    - **Answer:** Async **FastAPI** → **Docker** container → **Cloud Run / Kubernetes** (autoscaling stateless workers) → keys in **Secret Manager** → **JWT auth, rate limits, timeouts, fallback routing, tracing** → **CI golden eval gate** before promoting changes.
    - **Analogy:** Taking a car from a **garage prototype** to a **factory-tested vehicle** with seatbelts (guardrails), gauges (tracing), and crash tests (CI evals).
    - **Learn:** [Docker Get Started](https://docs.docker.com/get-started/) · [Cloud Run Python Deploy](https://cloud.google.com/run/docs/quickstarts/build-and-deploy/deploy-python-service)
    </details>

20. <details><summary><strong>How do you scale your AI agent and handle increased traffic?</strong></summary>

    - **Answer:** Keep FastAPI **stateless** for horizontal autoscaling; use **DB connection pooling**; add **Redis exact/semantic caching**; push slow ingestion/multi-step jobs onto an **async queue**; handle rate limits with **retries + exponential backoff + multi-provider fallback routing**.
    - **Analogy:** Opening **more checkout lanes** (autoscaling), pre-packing popular orders (**cache**), and giving huge orders a **ticket number** (async queue).
    - **Learn:** [LiteLLM Routing/Fallbacks](https://docs.litellm.ai/docs/routing) · [Redis Rate Limiting](https://redis.io/glossary/rate-limiting/)
    </details>

21. <details><summary><strong>What are your project's limitations, and what would you improve?</strong></summary>

    - **Answer:** Show honest engineering maturity! Name 2–3 real ones: growing the golden eval set (20 → 200+ real queries), tougher PDF tables/charts, multi-hop latency, adding hybrid BM25 + cross-encoder reranking, and tightening CI eval gates.
    - **Analogy:** An honest chef saying *"the food is great — next I'm speeding up peak-hour delivery and adding allergy checks."*
    - **Learn:** [Ragas Evaluation Metrics](https://docs.ragas.io/en/stable/concepts/metrics/available_metrics/)
    </details>

### D. Structured Outputs, Safety & Your Resume (22–25)

22. <details><summary><strong>How do you guarantee an LLM returns valid JSON every time?</strong></summary>

    - **Answer:** Use **native Structured Outputs / JSON Schema mode** (OpenAI/Gemini constrained decoding + **Pydantic**), validate in Python, and retry once with the validation error if needed — never parse free-text markdown with regex!
    - **Analogy:** A **fill-in-the-boxes government form** instead of a blank sheet of paper.
    - **Learn:** [Pydantic Docs](https://docs.pydantic.dev/latest/) · [Gemini Structured Output](https://ai.google.dev/gemini-api/docs/structured-output)
    </details>

23. <details><summary><strong>How do you build a safe Text-to-SQL assistant so it can't <code>DROP TABLE</code> or hallucinate columns?</strong></summary>

    - **Answer:** Pass *exact* table schemas (+ sample rows) → enforce a **read-only DB user** (least privilege!) → allow **only `SELECT`** via SQL AST validation (block `DROP/DELETE/UPDATE/INSERT`) → add row `LIMIT` and timeout → log queries & feed errors back once for safe self-correction.
    - **Analogy:** Giving an intern a **view-only glass window** into the bank vault — they can read balances, never touch the cash.
    - **Learn:** [OWASP LLM Top 10](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
    </details>

24. <details><summary><strong>The same prompt gives different answers — what can you control vs not?</strong></summary>

    - **Answer:** *CAN control:* `temperature=0`, fixed `seed`, pinned model snapshot, deterministic prompt/retrieval order, structured enums, TTL caching, and keeping math/rules in Python/SQL. *CANNOT guarantee:* GPU floating-point non-determinism, dynamic batching, and silent provider updates — so align clients on **consistent facts/decisions**, not exact wording.
    - **Analogy:** Asking two chefs to follow the **exact same recipe** — same dish and taste, slightly different plating.
    - **Learn:** [OpenAI Reproducible Outputs](https://cookbook.openai.com/examples/reproducible_outputs_with_the_seed_parameter)
    </details>

25. <details><summary><strong>Explain your resume project, your contribution, and its technical challenges.</strong></summary>

    - **Answer:** Follow **Problem → Architecture → My Decisions → Challenge/Fix → Result**. Walk through a real pipeline or optimization (e.g., Python → SQL pushdown keeping data integrity intact, lower cloud cost, faster runs) and connect it directly to your shipped **RAG / Text-to-SQL** projects.
    - **Analogy:** Tell a crisp **3-minute story** of a real problem solved — not a grocery list of tools.
    - **Learn:** [Your STAR & Project Scripts (`5-behavioral.md`)](5-behavioral.md)
    </details>
