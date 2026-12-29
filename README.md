# 8-Week Roadmap: Data Engineer + Applied AI / GenAI Engineer

**Target Role:** Data Engineer · Applied AI / GenAI Engineer (Python + SQL + GCP + LLMs/RAG)
**Rule #1:** This is the **ONLY** file you need to follow every day. Check one box at a time. Don't jump between guides.

**Quick Jump:** [Practice Hub](https://mandy321.github.io/data-ai-interview-prep/practice/) · [Python & SQL Playground](https://mandy321.github.io/data-ai-interview-prep/practice/playground.html) · [JupyterLite Notebook](https://mandy321.github.io/data-ai-interview-prep/jupyterlite/notebooks/index.html?path=notebook.ipynb&kernel=python) · [Open in Colab](https://colab.research.google.com/github/mandy321/data-ai-interview-prep/blob/main/practice/sandbox.ipynb) · [Mistake Log](mistake_log.md) · [Python](guides/1-python.md) · [DSA](guides/2-dsa.md) · [SQL & DE](guides/3-sql-and-de.md) · [Linux](guides/4-linux.md) · [Behavioral](guides/5-behavioral.md) · [AI Engineer](guides/6-ai-engineer.md) · [SWE/Backend](guides/7-swe-backend.md) · [Cheatsheets](guides/cheatsheets.md)

---

## Quick Start
- [ ] Open the [Browser Practice Hub](https://mandy321.github.io/data-ai-interview-prep/practice/) — choose [Python & SQL Playground](https://mandy321.github.io/data-ai-interview-prep/practice/playground.html) *(Pyodide + SQLite)*, [JupyterLite Notebook](https://mandy321.github.io/data-ai-interview-prep/jupyterlite/notebooks/index.html?path=notebook.ipynb&kernel=python) *(blank, mobile-friendly)*, [Desktop JupyterLab](https://mandy321.github.io/data-ai-interview-prep/jupyterlite/lab/index.html?path=notebook.ipynb), or [Google Colab](https://colab.research.google.com/github/mandy321/data-ai-interview-prep/blob/main/practice/sandbox.ipynb)
- [ ] Pick your starting week below (Python → SQL/GCP → DSA → Applied AI / RAG)
- [ ] Log missed DSA/SQL problems in [`mistake_log.md`](mistake_log.md) for `+3d` / `+14d` spaced repetition

---

## Your Linear 8-Week Checklist (One Step at a Time)

### Week 1 — Python Core Refresher *(Syntax & Fundamentals)*
> **Pick ONE video course:** [Data with Baraa — Free Python Course](https://www.youtube.com/playlist?list=PLNcg_FV9n7qZGfFl2ANI_zISzNp257Lwn) *(fast & visual, DE-focused)* **OR** [Harvard CS50P](https://cs50.harvard.edu/python) *(deep rigor + auto-graded problem sets)*. Reading companion: [Automate the Boring Stuff (3rd Ed.)](https://automatetheboringstuff.com/) · Full notes: [`guides/1-python.md`](guides/1-python.md).
- [ ] **Day 1:** [Variables & Types](https://realpython.com/python-variables/) · [Data Types](https://realpython.com/python-data-types/) · [`f""` Strings](https://realpython.com/python-f-strings/) · [Operators (`//`, `%`, `**`)](https://realpython.com/python-operators-expressions/) · [Try](practice/playground.html)
- [ ] **Day 2:** [`if / elif / else`](https://realpython.com/python-conditional-statements/) · [`and / or / not`](https://realpython.com/python-boolean/) · [`is` vs `==`](https://realpython.com/python-is-identity-vs-equality/) · [Try](practice/playground.html)
- [ ] **Day 3:** [`for` Loops](https://realpython.com/python-for-loop/) · [`while` Loops](https://realpython.com/python-while-loop/) · [`range()`](https://realpython.com/python-range/) · [`break` / `continue`](https://docs.python.org/3/tutorial/controlflow.html#break-and-continue-statements) · [`enumerate()`](https://realpython.com/python-enumerate/) · [Try](practice/playground.html)
- [ ] **Day 4:** [`def` & Functions](https://realpython.com/defining-your-own-python-function/) · [Default Args & Returns](https://docs.python.org/3/tutorial/controlflow.html#defining-functions) · [`*args` / `**kwargs`](https://realpython.com/python-kwargs-and-args/) · [Scope (LEGB)](https://realpython.com/python-scope-legb-rule/) · [Try](practice/playground.html)
- [ ] **Day 5:** [Lists & Slicing](https://realpython.com/python-lists-tuples/) · [Tuples](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences) · [Sets](https://realpython.com/python-sets/) · [Shallow vs Deep Copy](https://realpython.com/copying-python-objects/) · [Try](practice/playground.html)
- [ ] **Day 6:** [Dictionaries (`.get()`, `.items()`)](https://realpython.com/python-dicts/) · [Frequency Counting (`Counter`)](https://realpython.com/python-counter/) → **run [`practice/day01/day01_starter.py`](practice/day01/day01_starter.py)!**
- [ ] **Day 7:** [Strings & Methods (`.strip/.split/.join`)](https://realpython.com/python-strings/) · [Core Python Notes](guides/1-python.md#part-1-core-python-fundamentals)
- [ ] **Mini drills (10 min/day on Days 3–7):** *string parsing*, *frequency counting*, *deduplicating preserving order*, *list/dict transformations*

### Week 2 — Python for Data & AI + SQL Refresh
- [ ] **Day 8:** [Files (`with open`)](https://realpython.com/read-write-files-python/) · [CSV (`DictReader`)](https://realpython.com/python-csv/) · [JSON (`loads`/`dumps`)](https://realpython.com/python-json/)
- [ ] **Day 9:** [`try / except`](https://realpython.com/python-exceptions/) · [Comprehensions](https://realpython.com/list-comprehension-python/) · [`lambda` & Sorting](https://realpython.com/python-lambda/)
- [ ] **Day 10:** [OOP (`class`, `__init__`, `self`)](https://realpython.com/python3-object-oriented-programming/) · [`@dataclass`](https://realpython.com/python-data-classes/) + **Checkpoint:** write [`two_sum`](https://leetcode.com/problems/two-sum/), [`group_anagrams`](https://leetcode.com/problems/group-anagrams/), [`top_k_words`](https://leetcode.com/problems/top-k-frequent-words/) from scratch
- [ ] **Day 11:** [`collections` (`Counter`, `defaultdict`, `deque`)](https://docs.python.org/3/library/collections.html) · [`heapq`](https://realpython.com/python-heapq-module/) · [`bisect`](https://docs.python.org/3/library/bisect.html) · [Generators (`yield`)](https://realpython.com/introduction-to-python-generators/)
- [ ] **Day 12–14:** Finish [SQLBolt](https://sqlbolt.com/) Lessons 1–12 (basics, `JOIN`s, `GROUP BY`, `HAVING`) · [SQL Basics Notes](guides/3-sql-and-de.md#part-1-basic-sql)

### Week 3 — Core SQL + Core DSA (Arrays & Hashing)
- [ ] **SQL:** Start [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/) (do 3–4/day — focus on joins, `NULL` traps, `LEFT JOIN` filter placement) · [SQL Traps](guides/3-sql-and-de.md#classic-sql-traps)
- [ ] **DSA (Python):** [NeetCode](https://neetcode.io/practice) — [Arrays & Hashing + Two Pointers](guides/2-dsa.md#part-1-foundations-basic--weeks-34-of-roadmap) (start with Easy warmups, brute force → optimize; 25-min rule, log misses in [`mistake_log.md`](mistake_log.md))
- [ ] **Python API basics:** [`requests`](https://realpython.com/python-requests/) · [JSON](https://realpython.com/python-json/) · [Retries (`tenacity`)](https://tenacity.readthedocs.io/) · [FastAPI](https://fastapi.tiangolo.com/) · [Pydantic](https://docs.pydantic.dev/latest/) · [Notes](guides/6-ai-engineer.md#26-serving-layer-backend--deployment)

### Week 4 — SQL Window Functions + Applied AI Basics (LLMs & Structured Output)
- [ ] **SQL:** [Window Functions (`ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG`/`LEAD`)](https://mode.com/sql-tutorial/sql-window-functions/) · [CTEs (`WITH`)](https://www.postgresql.org/docs/current/queries-with.html) · [DataLemur Mediums](https://datalemur.com/questions) · [SQL Snippets](guides/3-sql-and-de.md#window-functions)
- [ ] **DSA:** [Sliding Window + Stack](guides/2-dsa.md#part-1-foundations-basic--weeks-34-of-roadmap) (8 Easy/Mediums)
- [ ] **AI (Step 1):** [LLM Basics & Embeddings](guides/6-ai-engineer.md#21-llm-basics--prompting) · Call [Gemini API](https://ai.google.dev/gemini-api/docs/structured-output) or [OpenAI API](https://platform.openai.com/docs/guides/structured-outputs) with **structured JSON output ([Pydantic](https://docs.pydantic.dev/latest/))**

### Week 5 — SQL Tuning / GCP + Build RAG Project #1
- [ ] **SQL & GCP:** [`EXPLAIN ANALYZE` & Indexes](https://use-the-index-luke.com/) · [GCS](https://cloud.google.com/storage/docs/storage-classes) · [Cloud SQL](https://cloud.google.com/sql/docs) · [BigQuery](https://cloud.google.com/bigquery/docs/partitioned-tables) · [Dataflow/Beam](https://beam.apache.org/documentation/programming-guide/) · [Full Notes](guides/3-sql-and-de.md#part-b-gcp--data-engineering-production-sql--cloud-focus)
- [ ] **DSA:** [Binary Search + Linked List](guides/2-dsa.md#part-2-core-interview-topics-medium--weeks-56-of-roadmap) (8 Easy/Mediums — include [`LRU Cache`](https://leetcode.com/problems/lru-cache/))
- [ ] **AI Project #1 (RAG):** Build & push to GitHub a **PDF/docs RAG assistant** ([chunk](https://www.pinecone.io/learn/chunking-strategies/) → [embed](https://www.pinecone.io/learn/vector-embeddings/) → [`pgvector`](https://github.com/pgvector/pgvector)/[Chroma](https://docs.trychroma.com/) → [FastAPI](https://fastapi.tiangolo.com/) + [Ragas](https://docs.ragas.io/) 20-Q eval) · [Project Spec](guides/6-ai-engineer.md#3-two-weekend-portfolio-projects-add-to-resume)

### Week 6 — Data Modeling + Agents / Tool Calling + Project #2
- [ ] **Data Modeling:** [Star Schema & SCD Type 1/2](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/) · [Medallion / Iceberg / Delta](guides/3-sql-and-de.md#7-medallion--lakehouse-architecture) · [Walkthrough 3](guides/3-sql-and-de.md#walkthrough-3-e-commerce--retail-star-schema--scd-type-2)
- [ ] **DSA:** [Trees & BST](guides/2-dsa.md#part-2-core-interview-topics-medium--weeks-56-of-roadmap) (8 Easy/Mediums)
- [ ] **AI Project #2 (Text-to-SQL Copilot):** Build a read-only [Tool-Calling](https://ai.google.dev/gemini-api/docs/function-calling) Text-to-SQL copilot over [SQLite](https://docs.python.org/3/library/sqlite3.html)/[Postgres](https://www.postgresql.org/docs/current/) *(optional: [LangGraph](https://academy.langchain.com/))* · [Project Spec](guides/6-ai-engineer.md#3-two-weekend-portfolio-projects-add-to-resume)

### Week 7 — DE/AI System Design + Graphs/Heaps + Linux
- [ ] **System Design:** Practice 3 walkthroughs out loud — [Batch ETL on GCP](guides/3-sql-and-de.md#walkthrough-1-daily-batch-retail-etl-pipeline-on-gcp-retail--e-commerce) · [Streaming Pub/Sub→Dataflow→BQ](guides/3-sql-and-de.md#walkthrough-2-real-time-clickstream--event-pipeline-on-gcp) · [Production RAG Architecture](guides/6-ai-engineer.md#23-rag-retrieval-augmented-generation--1-most-asked-topic)
- [ ] **DSA:** [Heaps, Intervals & Graphs](guides/2-dsa.md#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) ([Dijkstra](https://leetcode.com/problems/network-delay-time/) — shortest path on transit graphs!)
- [ ] **AI Depth:** [RAG vs Fine-Tuning](https://cloud.google.com/use-cases/retrieval-augmented-generation) · [Hybrid Search (BM25 + Vector)](https://www.pinecone.io/learn/hybrid-search-intro/) · [Reranking](https://www.pinecone.io/learn/series/rag/rerankers/) · [Evals](https://docs.ragas.io/) · [Prompt Injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/) · [25 Flashcards](guides/6-ai-engineer.md#5-top-25-ai-engineer-interview-flashcards-click-to-reveal)
- [ ] **Linux:** 1-hour refresh — [`grep`](https://www.gnu.org/software/grep/manual/grep.html), [`awk`](https://www.gnu.org/software/gawk/manual/gawk.html), [`sed`](https://www.gnu.org/software/sed/manual/sed.html), [`jq`](https://jqlang.org/manual/), [`cron`](https://crontab.guru/), [`set -euo pipefail`](https://explainshell.com/explain?cmd=set+-euo+pipefail) · [`guides/4-linux.md`](guides/4-linux.md)

### Week 8 — Revision, Resume Update & Applying!
- [ ] **Update Resume:** Add 2 AI portfolio projects (RAG + Text-to-SQL) + honest impact bullets · [Resume Feedback](guides/5-behavioral.md#6-resume-tips--offer-negotiation)
- [ ] **Behavioral:** Practice a [60-sec intro](guides/5-behavioral.md#1-tell-me-about-yourself-6090-seconds), [career break story](guides/5-behavioral.md#2-handling-a-career-break-cleanly), [4 STAR stories](guides/5-behavioral.md#3-star-story-templates-fill-before-week-7), and [5-question readiness check](guides/5-behavioral.md#4-5-question-pre-loop-readiness-check) out loud
- [ ] **DSA:** Re-solve your weakest 15 problems from [`mistake_log.md`](mistake_log.md)
- [ ] **Apply daily:** Target **Data Engineer**, **AI Data Engineer**, and **Applied AI / GenAI Engineer** roles ([LinkedIn](https://www.linkedin.com/jobs/) · [Wellfound](https://wellfound.com/jobs) · [Naukri](https://www.naukri.com/))

---

## Daily Split (2.5–3 hrs/day)
- **Weeks 1–2:** Just follow the Day 1–14 checkboxes above.
- **Weeks 3–8:** **1 hr** DSA/Python · **1 hr** SQL/GCP (or AI project) · **30 min** review 1 old miss in [`mistake_log.md`](mistake_log.md).

---

## Gold-Standard Free Resources *(Pick 1 Per Pillar — Don't Hoard)*

| Pillar | Gold Standard |
| --- | --- |
| **Python** | [Data with Baraa (YouTube)](https://www.youtube.com/playlist?list=PLNcg_FV9n7qZGfFl2ANI_zISzNp257Lwn) *(fast momentum)* **or** [Harvard CS50P](https://cs50.harvard.edu/python) *(deep rigor)* |
| **SQL** | [SQLBolt](https://sqlbolt.com/) → [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/) → [DataLemur](https://datalemur.com/questions) |
| **DSA (Python)** | [NeetCode](https://neetcode.io/practice) (Blind 75 → NeetCode 150) |
| **Data Engineering** | [DataTalksClub DE Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp) |
| **Applied AI / GenAI** | [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) + [mlabonne/llm-course](https://github.com/mlabonne/llm-course) |

---

## Optional Reference Shelf *(Open ONLY if you get stuck on a topic)*
- [`mistake_log.md`](mistake_log.md) — Log DSA/SQL misses (`+3d` / `+14d` retries)
- [`guides/6-ai-engineer.md`](guides/6-ai-engineer.md) — **Applied AI / GenAI guide** (RAG, Embeddings, Agents, Evals, 25 Flashcards)
- [`guides/7-swe-backend.md`](guides/7-swe-backend.md) — **Optional SWE / Backend extras** (LLD/SOLID, HLD, OS, Networking & AI for SWE)
- [`guides/1-python.md`](guides/1-python.md) — Detailed Python topic checklist + 10 Flashcards
- [`guides/2-dsa.md`](guides/2-dsa.md) — Big-O table, direct LeetCode links + 6 Flashcards
- [`guides/3-sql-and-de.md`](guides/3-sql-and-de.md) — SQL snippets, GCP, System Design + 18 Flashcards
- [`guides/4-linux.md`](guides/4-linux.md) — Bash & production debugging cheat sheet + 8 Flashcards
- [`guides/5-behavioral.md`](guides/5-behavioral.md) — Intro, career break, STAR stories, project Q&A & resume tips
- [`guides/cheatsheets.md`](guides/cheatsheets.md) — Bookmark hub of free cheatsheets & sandboxes

---

## License
Released under the [MIT License](LICENSE).
