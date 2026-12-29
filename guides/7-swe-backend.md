# Guide 7: SWE / Backend Extras *(Optional Track — Pure SDE & Python Backend Roles)*

> **Back to roadmap:** [`../README.md`](../README.md) · **Log misses in:** [`../mistake_log.md`](../mistake_log.md)
> **Jump to:** [0. Analogies](#0-swe--backend-in-plain-english-analogy-sheet) · [1. LLD & SOLID](#1-low-level-design-lld--solid-principles) · [2. Backend HLD](#2-backend-system-design-hld-essentials) · [3. OS & Networking](#3-cs-core-essentials-os--networking) · [4. AI for SWE](#4-ai-skills-expected-in-modern-swe-interviews) · [5. 12 Flashcards](#5-top-12-swe--backend-flashcards-click-to-reveal)

> **When to read this:** Skip this unless you are **also applying to pure SWE / Python Backend / SDE-2 roles**. Roughly **60–65%** of SWE prep is already covered in [`1-python.md`](1-python.md), [`2-dsa.md`](2-dsa.md), [`3-sql-and-de.md`](3-sql-and-de.md), and [`4-linux.md`](4-linux.md) — this compact guide covers **only the gaps**.

---

## 0. SWE & Backend in Plain English *(Analogy Sheet)*

| Concept | Plain-English Analogy | Learn Here |
| --- | --- | --- |
| **Load Balancer** | A **host at a busy restaurant** sending each new guest to the least-busy table | [System Design Primer](https://github.com/donnemartin/system-design-primer) |
| **CDN** | Storing **copies of popular snacks in neighborhood shops** instead of shipping every order from 1 factory | [MDN: CDN](https://developer.mozilla.org/en-US/docs/Glossary/CDN) |
| **Cache-Aside (Redis)** | **Sticky note on your desk** — check the note first; if missing, look in the filing cabinet and write it down | [Redis Caching Guide](https://redis.io/docs/latest/develop/use/patterns/) |
| **CAP Theorem** | During a **phone outage** between 2 branches, pick *either* **exact agreement** (Consistency) *or* **keep taking orders** (Availability) | [IBM: CAP Theorem](https://www.ibm.com/think/topics/cap-theorem) |
| **Sharding** | Splitting a **huge phonebook A–M / N–Z** across 2 separate rooms so each stays fast | [System Design Primer](https://github.com/donnemartin/system-design-primer) |
| **Message Queue** *(Kafka / Pub/Sub)* | **Kitchen order rail** — waiters drop tickets fast and move on; chefs cook them at their own pace | [Apache Kafka Intro](https://kafka.apache.org/intro) |
| **Process vs Thread** | **Two separate kitchens** (isolated memory) vs **two chefs in one kitchen** (shared memory — fast, watch out for collisions!) | [GeeksforGeeks / OS](https://pages.cs.wisc.edu/~remzi/OSTEP/) |
| **Deadlock** | Two people in a narrow hallway **each refusing to step aside** until the other moves first | [OSTEP Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/) |
| **TCP vs UDP** | **Registered courier with signatures** (TCP: reliable, ordered) vs **shouting across a room** (UDP: fast, may miss words — video calls/games) | [MDN: TCP / UDP](https://developer.mozilla.org/en-US/docs/Glossary/TCP) |
| **SOLID** | Clean **LEGO-brick rules** so swapping one piece doesn't force you to rebuild the entire castle | [Real Python: SOLID](https://realpython.com/solid-principles-python/) |

---

## 1. Low-Level Design (LLD) & SOLID Principles

- [ ] [**SOLID principles in Python:**](https://realpython.com/solid-principles-python/) **S**ingle Responsibility · **O**pen/Closed · **L**iskov Substitution · **I**nterface Segregation · **D**ependency Inversion
- [ ] [**Core design patterns (know 4, skip the other 19):**](https://refactoring.guru/design-patterns/python) **Strategy** (swap algorithms/rate-limit rules cleanly) · **Factory** (build objects by type) · **Observer** (event callbacks/pub-sub) · **Singleton** (shared DB pool/config — use sparingly!)
- [ ] **Python modeling tools:** `ABC` / `Protocol` (interfaces), `@dataclass`, type hints, composition over inheritance
- [ ] **Classic 45-min LLD prompts to sketch:** *Rate Limiter class* · *LRU Cache* ([LeetCode 146](https://leetcode.com/problems/lru-cache/)) · *Parking Lot* · *Splitwise (expense splitter)* · *Notification Service* (Email/SMS/Push via Strategy!)
- [ ] **References:** [Refactoring Guru — Patterns](https://refactoring.guru/design-patterns/python) · [Awesome Low-Level Design](https://github.com/ashishps1/awesome-low-level-design)

---

## 2. Backend System Design (HLD Essentials)

> *Already covered in [`3-sql-and-de.md`](3-sql-and-de.md#part-c-system-design-walkthroughs-de--backend-basics): URL Shortener, Rate Limiter, Batch/Streaming Pipelines, SQL Indexing & ACID.*

- [ ] [**What happens when you type a URL in the browser:**](https://github.com/alex/what-happens-when) DNS lookup → TCP handshake → TLS/HTTPS handshake → HTTP request → Load Balancer → App server → DB/Cache → Response
- [ ] [**Scaling reads & writes:**](https://github.com/donnemartin/system-design-primer) Horizontal scaling (stateless servers + load balancer) · Read replicas (watch replication lag!) · **Sharding** (hash vs range; hot-shard risk) · **Consistent hashing**
- [ ] [**Caching strategies:**](https://redis.io/docs/latest/develop/use/patterns/) Cache-aside vs Write-through vs Write-behind · Eviction (`LRU` / `LFU`) · TTL · **Cache stampede** & invalidation
- [ ] [**Async & communication:**](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview) Sync **REST** vs **gRPC** (fast typed internal calls) vs **WebSockets** (live two-way chat/updates) · **Message queues** (decouple slow work, retries, DLQ, idempotency)
- [ ] [**CAP Theorem & Consistency:**](https://www.ibm.com/think/topics/cap-theorem) CP (banking balances) vs AP (social feeds/likes); eventual vs strong consistency
- [ ] **Reliability basics:** Idempotency keys (`POST /payments`), pagination (cursor > offset at scale!), retries with exponential backoff + jitter, circuit breakers, structured logging/metrics

---

## 3. CS Core Essentials (OS & Networking)

- [ ] **Operating Systems ([OSTEP free book](https://pages.cs.wisc.edu/~remzi/OSTEP/)):**
  - Process vs Thread (memory isolation, context-switch cost) · Concurrency vs Parallelism
  - Race conditions, Mutex vs Semaphore, **4 Deadlock conditions** (Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait)
  - Virtual memory, Paging, Page fault, Stack vs Heap memory
- [ ] **Networking ([MDN HTTP Overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)):**
  - **TCP** (3-way handshake, reliable, ordered) vs **UDP** (connectionless, low latency)
  - **HTTP/1.1 vs HTTP/2 vs HTTP/3**, Status codes (`200/201/204`, `301/302`, `400/401/403/404/409/429`, `500/502/503/504`)
  - **HTTPS / TLS** handshake (asymmetric key exchange → fast symmetric encryption) · **DNS** resolution · Cookies vs JWT · **CORS**

---

## 4. AI Skills Expected in Modern SWE Interviews

Even **non-AI** SWE / Backend roles now expect practical AI engineering awareness (no PhD math needed!):

- [ ] **Working safely with AI coding tools *(interviewers test this closely!)*:**
  - Treat AI like a **fast junior dev** — read every diff, verify edge cases & security, run unit tests, and be ready to explain **every line** yourself (never blame AI in a code review or interview!).
  - Know **what NOT to paste** into external AI tools (API keys, secrets, customer PII, proprietary credentials).
  - Practice **AI-assisted debugging**: paste *minimal repro + exact stack trace + expected vs actual* instead of *"fix my code."*
- [ ] **Integrating LLM APIs cleanly into a backend service *(most common SWE+AI question)*:**
  - Enforce **timeouts**, **retries with exponential backoff** ([`tenacity`](https://tenacity.readthedocs.io/)), **rate limits**, and **fallback models** ([LiteLLM](https://docs.litellm.ai/docs/routing)) — LLMs are flaky external APIs!
  - Stream responses over [**SSE**](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events) so users aren't staring at a spinner.
  - Validate outputs with [**Pydantic / JSON Schema**](https://docs.pydantic.dev/latest/) and track **token cost + latency** per request.
  - Add **caching** + **async job queues** for slow multi-step AI calls.
- [ ] **Core GenAI literacy (cross-link — zero duplication):** know *what* [RAG, embeddings, tool calling, MCP & prompt injection](6-ai-engineer.md#0-start-here-ai--genai-in-plain-english-analogy-sheet) are in 2 minutes so you can collaborate with AI teams effortlessly.

---

## 5. Top 12 SWE / Backend Flashcards *(Click to Reveal)*

1. <details><summary><strong>Process vs Thread — what's the difference?</strong></summary>

   - **Answer:** A **process** has its own isolated memory space (safe, heavier to spawn/switch). A **thread** lives inside a process and shares memory with sibling threads (lightweight/fast, requires locks to avoid race conditions).
   - **Analogy:** **Two separate houses** (processes) vs **two roommates sharing one kitchen** (threads).
   - **Learn:** [OSTEP (Free OS Book)](https://pages.cs.wisc.edu/~remzi/OSTEP/)
   </details>

2. <details><summary><strong>What causes a deadlock, and how do you prevent it?</strong></summary>

   - **Answer:** Requires 4 conditions simultaneously: **Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait**. Breaking *any one* prevents deadlock — in practice, **acquire locks in a consistent global order** and use **timeouts**!
   - **Analogy:** Two cars nose-to-nose on a single-lane bridge refusing to reverse until the other moves.
   - **Learn:** [OSTEP Concurrency](https://pages.cs.wisc.edu/~remzi/OSTEP/)
   </details>

3. <details><summary><strong>TCP vs UDP — when do you choose each?</strong></summary>

   - **Answer:** **TCP** guarantees ordered, reliable delivery (3-way handshake, retransmits) — used for HTTP, SQL DBs, payments. **UDP** skips handshakes/retries for minimal latency — used for video calls, gaming, DNS lookups, live streaming.
   - **Analogy:** **Registered courier with signature** (TCP) vs **live radio broadcast** (UDP).
   - **Learn:** [MDN: TCP](https://developer.mozilla.org/en-US/docs/Glossary/TCP)
   </details>

4. <details><summary><strong>What happens when you type a URL in your browser?</strong></summary>

   - **Answer:** **DNS** resolves domain → IP → **TCP** 3-way handshake → **TLS** handshake (HTTPS) → Browser sends **HTTP GET** → hits **CDN / Load Balancer** → App server queries **Cache / DB** → returns HTML/JSON → Browser parses & renders.
   - **Analogy:** Looking up a shop's address (**DNS**), knocking & verifying ID (**TCP+TLS**), placing an order (**HTTP**), and receiving the parcel.
   - **Learn:** [What Happens When (GitHub)](https://github.com/alex/what-happens-when)
   </details>

5. <details><summary><strong><code>401 Unauthorized</code> vs <code>403 Forbidden</code>?</strong></summary>

   - **Answer:** **`401`** = *Who are you?* (missing or invalid authentication / token). **`403`** = *I know who you are, and you're not allowed* (authorization / missing permission).
   - **Analogy:** **`401`** = forgot your office ID badge; **`403`** = badge works at the front door, denied at the server room.
   - **Learn:** [MDN HTTP Status Codes](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status)
   </details>

6. <details><summary><strong>Explain the CAP Theorem in 2 sentences.</strong></summary>

   - **Answer:** In a distributed system experiencing a network **Partition (P)**, you must trade off **Consistency (C)** (every read sees the latest write) against **Availability (A)** (every request still gets a non-error response). Since network splits always happen in real life, you practically design **CP** (payments) vs **AP** (social feeds).
   - **Analogy:** Two bank branches lose phone connection — either **freeze withdrawals** until synced (CP) or **keep serving** and reconcile later (AP).
   - **Learn:** [IBM: CAP Theorem](https://www.ibm.com/think/topics/cap-theorem)
   </details>

7. <details><summary><strong>Cache-aside vs Write-through caching?</strong></summary>

   - **Answer:** **Cache-aside:** app checks Redis → on miss, reads DB and populates cache (lazy; only caches hot keys!). **Write-through:** every write updates cache *and* DB synchronously (fresh reads, slower writes). Always set a **TTL** and guard against stale data.
   - **Analogy:** **Cache-aside** = writing down a recipe only after someone orders it; **Write-through** = updating both notebook and master cookbook on every change.
   - **Learn:** [Redis Caching Patterns](https://redis.io/docs/latest/develop/use/patterns/)
   </details>

8. <details><summary><strong>Cursor pagination vs <code>OFFSET</code> pagination — which scales better?</strong></summary>

   - **Answer:** **`OFFSET 100000`** forces the DB to scan & discard 100,000 rows (slow + drifts when new rows insert!). **Cursor (keyset) pagination** (`WHERE id > last_seen_id ORDER BY id LIMIT 20`) jumps straight using the index in $O(\log n)$.
   - **Analogy:** **Bookmarking page 500** (cursor) vs **counting 500 pages from page 1 every time** (`OFFSET`).
   - **Learn:** [Use The Index, Luke! — No Offset](https://use-the-index-luke.com/no-offset)
   </details>

9. <details><summary><strong>How do you prevent double-charges on a flaky <code>POST /payments</code> retry?</strong></summary>

   - **Answer:** Require the client to send a unique **idempotency key** (UUID) per payment attempt; store it in a DB table with a `UNIQUE` constraint (inside a transaction) and return the original result on retries instead of charging twice!
   - **Analogy:** Writing a **ticket number** on a check so depositing a duplicate photo never pays out twice.
   - **Learn:** [System Design Primer](https://github.com/donnemartin/system-design-primer)
   </details>

10. <details><summary><strong>REST vs gRPC vs WebSockets?</strong></summary>

    - **Answer:** **REST** (JSON/HTTP) = best for public web APIs & human readability. **gRPC** (Protobuf/HTTP2) = tiny, typed, super-fast microservice-to-microservice calls. **WebSockets** = persistent two-way connection for live chat, dashboards, or collaborative apps.
    - **Analogy:** **REST** = postcard · **gRPC** = pneumatic tube inside an office · **WebSocket** = open phone call.
    - **Learn:** [MDN HTTP Overview](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview)
    </details>

11. <details><summary><strong>What is the Strategy pattern, and where would you use it?</strong></summary>

    - **Answer:** Define a common interface and plug in interchangeable behaviors at runtime instead of giant `if/elif/else` chains (e.g., swapping **discount rules**, **rate-limit algorithms**, or **OpenAI vs Gemini LLM providers** cleanly!).
    - **Analogy:** A **power drill with swappable bits** — same drill handle, swap between Phillips, flathead, or masonry bit.
    - **Learn:** [Refactoring Guru — Strategy](https://refactoring.guru/design-patterns/strategy/python/example)
    </details>

12. <details><summary><strong>How do you make an LLM API call production-safe inside a normal backend service?</strong></summary>

    - **Answer:** Treat it like any slow, flaky 3rd-party API: **hard timeout**, **exponential backoff retries** on `429/5xx`, **fallback model/provider**, **strict Pydantic schema validation**, **SSE streaming**, **response caching (TTL)**, **token/cost logging**, and **zero PII/secrets leaked** in prompts.
    - **Analogy:** Calling a **busy restaurant kitchen** — set a timer, have a backup restaurant, confirm the order receipt format, and don't read your credit card PIN over speakerphone!
    - **Learn:** [LiteLLM Routing/Fallbacks](https://docs.litellm.ai/docs/routing) · [Guide 6: Applied AI](6-ai-engineer.md)
    </details>
