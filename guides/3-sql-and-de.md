# Guide 3: SQL, GCP, Data Engineering & System Design

> **Back to roadmap:** [`../README.md`](../README.md) · **Log misses in:** [`../mistake_log.md`](../mistake_log.md)
> **Jump to:** [0. Analogies](#0-sql--data-engineering-in-plain-english-analogy-sheet) · [Part A: SQL](#part-a-sql-roadmap-basic--intermediate--advanced--tuning) · [10 SQL Flashcards](#must-answer-sql-interview-questions-click-any-question-for-answer--analogy--link) · [SQL Snippets](#sql-cheat-sheet-high-yield-interview-patterns) · [Part B: GCP & DE](#part-b-gcp--data-engineering-production-sql--cloud-focus) · [8 GCP Flashcards](#top-8-gcp--de-interview-questions-click-any-question-for-answer--analogy--link) · [PySpark](#pyspark-quick-hit-hsbc--general-de-rounds) · [Part C: System Design](#part-c-system-design-walkthroughs-de--backend-basics)

---

## 0. SQL & Data Engineering in Plain English *(Analogy Sheet)*

| Concept | Plain-English Analogy | Learn Here |
| --- | --- | --- |
| **OLTP (Cloud SQL) vs OLAP (BigQuery)** | **Cash register** (1 receipt, super fast) vs **Accountant's ledger** (summarize 1M receipts) | [Cloud SQL](https://cloud.google.com/sql/docs) · [BigQuery](https://cloud.google.com/bigquery/docs/introduction) |
| **Index** | **Back-of-book index** — jump straight to page 240 instead of flipping every page | [Use The Index, Luke!](https://use-the-index-luke.com/) |
| **Partitioning vs Clustering** | Filing cabinets **split by Year** (partition) + **alphabetized inside** (clustering) | [BigQuery Partitions](https://cloud.google.com/bigquery/docs/partitioned-tables) |
| **Window Function (`OVER`)** | Adds a **rank / running-total column** *without* squishing rows like `GROUP BY` | [Mode Window Functions](https://mode.com/sql-tutorial/sql-window-functions/) |
| **CTE (`WITH`)** | Named **scratch-pad steps** so long SQL reads cleanly like a recipe | [PostgreSQL `WITH`](https://www.postgresql.org/docs/current/queries-with.html) |
| **ETL vs ELT** | **Wash veggies before fridge** (ETL) vs **put in fridge, wash when cooking** (ELT) | [GCP Architecture](https://cloud.google.com/architecture) |
| **CDC (Change Data Capture)** | Subscribing to *"only what changed today"* instead of re-copying the whole phonebook nightly | [Datastream CDC](https://cloud.google.com/datastream/docs/overview) |
| **Idempotency** | Pressing an **elevator button 5 times** still calls **1** elevator — reruns never duplicate rows | [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html) |
| **Dead-Letter Queue (DLQ)** | **Airport quarantine tray** for 1 bad bag so the whole plane leaves on time | [Pub/Sub DLQ Docs](https://cloud.google.com/pubsub/docs/overview) |
| **Medallion (Bronze/Silver/Gold)** | **Crude oil → refined fuel → finished product** (raw → cleaned → BI-ready) | [Delta / Iceberg](https://iceberg.apache.org/docs/latest/) |
| **Star Schema & SCD Type 2** | Fact = **sales receipts**; Dim = customer/store info; **SCD 2** keeps old address rows with dates instead of erasing history | [Kimball Techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/) |
| **Event Time vs Processing Time** | When you **sent a text on a flight** vs when it **arrived after landing** | [Beam Guide](https://beam.apache.org/documentation/programming-guide/) |
| **Watermark** | A waiter waiting **5 extra minutes** for a late friend before closing the order | [Dataflow Docs](https://cloud.google.com/dataflow/docs) |
| **Data Skew / Hot Key** | **1 cashier gets 80% of customers** while 9 other cashiers stand idle | [Spark Tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html) |

---

## Part A: SQL Roadmap (Basic → Intermediate → Advanced → Tuning)

SQL is typically **40–50% of the offer decision** for **Data Engineer, Analytics Engineer, and Python Backend** roles (3–4 YoE). Every topic below includes the best free learning + practice links.

---

## Best Free Sources
- **Interactive Basics:** **[SQLBolt](https://sqlbolt.com/)** (finish in 1 weekend!)
- **Deep Tutorial (Basic → Advanced):** **[Mode SQL Tutorial](https://mode.com/sql-tutorial/)**
- **Structured Practice:** **[LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/)** (do all 50!)
- **Real DE Interview Questions:** **[DataLemur](https://datalemur.com/questions)** (free Medium window-function & product-analytics problems)
- **PostgreSQL / SQL Docs:** **[PostgreSQL Official Docs](https://www.postgresql.org/docs/current/sql.html)**
- **Indexing & Performance Bible:** **[Use The Index, Luke!](https://use-the-index-luke.com/)** (free online book!)

---

## Part 1: Basic SQL

- [ ] **1. Querying & Filtering**
  - `SELECT`, `DISTINCT`, `WHERE`, `AND` / `OR` / `NOT`, `IN`, `BETWEEN`, `LIKE` / `ILIKE`
  - `IS NULL` / `IS NOT NULL` (never `= NULL`!)
  - `ORDER BY`, `LIMIT` / `OFFSET`
  - **SQL Logical Execution Order (classic interview question!):**
    `FROM` → `JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`
  - Sources: [SQLBolt Lessons 1–5](https://sqlbolt.com/) · [Mode Basic SQL](https://mode.com/sql-tutorial/introduction-to-sql/)

- [ ] **2. Aggregations & Grouping**
  - `COUNT(*)`, `COUNT(col)` (ignores `NULL`s!), `COUNT(DISTINCT col)`, `SUM`, `AVG`, `MIN`, `MAX`
  - `GROUP BY` vs `HAVING` (`WHERE` filters rows *before* grouping; `HAVING` filters groups *after*)
  - Conditional aggregation: `SUM(CASE WHEN status = 'paid' THEN amount ELSE 0 END)`
  - Sources: [SQLBolt Lessons 10–11](https://sqlbolt.com/) · [Mode Intermediate SQL](https://mode.com/sql-tutorial/sql-group-by/)

- [ ] **3. Joins & Set Operations**
  - `INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `FULL OUTER JOIN`, `CROSS JOIN`, **Self Join**
  - `UNION` (deduplicates, slower) vs `UNION ALL` (keeps duplicates, faster)
  - `INTERSECT`, `EXCEPT`
  - **Classic trap:** filtering the right table of a `LEFT JOIN` inside `WHERE` turns it into an `INNER JOIN` — put it in the `ON` clause!
  - Sources: [SQLBolt Lessons 6–8](https://sqlbolt.com/) · [Mode SQL Joins](https://mode.com/sql-tutorial/sql-joins/)

- [ ] **4. Essential Scalar Functions & `NULL` Handling**
  - `COALESCE(a, b, 0)`, `NULLIF(a, 0)` (avoid division-by-zero!)
  - `CASE WHEN ... THEN ... ELSE ... END`
  - Dates: `DATE_TRUNC()`, `DATEDIFF`, `EXTRACT(YEAR FROM dt)`, intervals
  - Strings: `TRIM`, `LOWER`, `UPPER`, `CONCAT`, `SUBSTRING`, `SPLIT_PART`
  - Sources: [Mode SQL Data Types & Functions](https://mode.com/sql-tutorial/sql-data-types/)

---

## Part 2: Intermediate SQL (Interview Core)

- [ ] **5. Subqueries & CTEs (`WITH`)**
  - Scalar, multi-row, and **correlated subqueries**
  - `EXISTS` / `NOT EXISTS` vs `IN` / `NOT IN` (**always prefer `NOT EXISTS` when `NULL`s can exist!**)
  - Readable multi-step **CTEs** (`WITH step1 AS (...), step2 AS (...)`)
  - Sources: [Mode Subqueries](https://mode.com/sql-tutorial/sql-sub-queries/) · [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/)

- [ ] **6. Window Functions (MOST Tested Topic!)**
  - Syntax: `func() OVER (PARTITION BY col ORDER BY col ROWS/RANGE ...)`
  - Ranking: `ROW_NUMBER()` (`1,2,3,4`), `RANK()` (`1,1,3,4`), `DENSE_RANK()` (`1,1,2,3`)
  - Value access: `LAG(col, 1)`, `LEAD(col, 1)`, `FIRST_VALUE()`, `LAST_VALUE()`
  - Running totals & moving averages:
    `SUM(rev) OVER (ORDER BY dt ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)`
    `AVG(rev) OVER (ORDER BY dt ROWS BETWEEN 6 PRECEDING AND CURRENT ROW)`
  - Difference between `ROWS` (physical rows) and `RANGE` (logical peer values — matters on duplicate dates!)
  - Sources: [Mode SQL Window Functions](https://mode.com/sql-tutorial/sql-window-functions/) · [DataLemur Window Function Guide](https://datalemur.com/questions)

- [ ] **7. Top Classic Interview Query Patterns** — Practice on: [LeetCode SQL 50](https://leetcode.com/studyplan/top-sql-50/) · [DataLemur](https://datalemur.com/questions) · [StrataScratch](https://www.stratascratch.com/)
  - [ ] [Nth highest salary](https://leetcode.com/problems/nth-highest-salary/) (with & without ties → `DENSE_RANK()`)
  - [ ] [Top 3 earners per department](https://leetcode.com/problems/department-top-three-salaries/) (`PARTITION BY dept_id`)
  - [ ] [Deduplicate rows keeping latest `updated_at`](https://mode.com/sql-tutorial/sql-window-functions/) (`ROW_NUMBER() = 1`)
  - [ ] [Consecutive days / streaks](https://leetcode.com/problems/consecutive-numbers/) (`LAG` or gaps-and-islands: `dt - ROW_NUMBER()`)
  - [ ] [Month-over-month (MoM) growth %](https://datalemur.com/questions) (`LAG` + `NULLIF`)
  - [ ] [Rolling 7-day average](https://leetcode.com/problems/restaurant-growth/) (`ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`)
  - [ ] [Find missing IDs / inactive users](https://leetcode.com/problems/customers-who-never-order/) (`LEFT JOIN ... WHERE b.id IS NULL` / `NOT EXISTS`)
  - [ ] [Cumulative sum crossing a threshold](https://leetcode.com/problems/last-person-to-fit-in-the-bus/) (bus weight / running budget)
  - [ ] [Year-over-year retention / cohorts](https://leetcode.com/problems/game-play-analysis-iv/)

---

## Part 3: Advanced SQL & Query Performance (Your enterprise retail Edge!)

- [ ] **8. Recursive CTEs**
  - Org-chart hierarchies (manager → employee chains), generating date spines (filling missing dates)
  - Sources: [PostgreSQL `WITH RECURSIVE`](https://www.postgresql.org/docs/current/queries-with.html)

- [ ] **9. Execution Plans & Query Tuning**
  - Reading `EXPLAIN` / `EXPLAIN ANALYZE` (Seq Scan vs Index Scan vs Index-Only Scan, Hash Join vs Nested Loop vs Merge Join, disk spills)
  - **Sargability:** write `dt >= '2026-01-01' AND dt < '2027-01-01'`, NOT `YEAR(dt) = 2026`
  - Avoid `SELECT *`, push filters down before joins, pre-aggregate before joining large tables
  - Sources: [Use The Index, Luke!](https://use-the-index-luke.com/) · [Mode Performance Tuning](https://mode.com/sql-tutorial/sql-performance-tuning/)

- [ ] **10. Indexes, Partitioning & Clustering**
  - B-Tree vs Hash vs GIN/GiST vs Partial/Covering indexes
  - **Composite Index Leftmost Prefix Rule:** index on `(a, b, c)` serves `(a)`, `(a, b)`, `(a, b, c)` — put **equality** columns before **range** columns!
  - **Write overhead:** indexes speed up reads but slow down `INSERT`/`UPDATE`/`DELETE`
  - **Partitioning** (by date/region → partition pruning) vs **Clustering** (sorting inside partitions)
  - Sources: [Use The Index, Luke! — The Leaf Nodes](https://use-the-index-luke.com/sql/anatomy)

- [ ] **11. Transactions, ACID & Concurrency**
  - Atomicity, Consistency, Isolation, Durability
  - Isolation levels: Read Uncommitted, Read Committed, Repeatable Read, Serializable
  - Dirty read, non-repeatable read, phantom read, deadlocks
  - `TRUNCATE` vs `DELETE` vs `DROP` (DDL vs DML, rollback, triggers, speed)
  - Sources: [PostgreSQL Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)

- [ ] **12. Data Modeling & Warehousing**
  - Normalization (`1NF`, `2NF`, `3NF`) for OLTP vs **Denormalization** for OLAP
  - **Star Schema** (fact + dimension tables) vs **Snowflake Schema**
  - **SCD Type 1** (overwrite) vs **SCD Type 2** (history with `effective_from`, `effective_to`, `is_current`)
  - **Idempotent loads:** `MERGE` / upsert or delete-and-reload partition
  - Sources: [Data Warehouse Concepts (Star/Snowflake/SCD)](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)

---

## Must-Answer SQL Interview Questions *(Click Any Question for Answer + Analogy + Link)*

1. <details><summary><strong>Logical execution order of a SQL query?</strong></summary>

   - **Answer:** `FROM` → `JOIN` → `WHERE` → `GROUP BY` → `HAVING` → `SELECT` → `DISTINCT` → `ORDER BY` → `LIMIT`. That's why you *cannot* use a `SELECT` alias inside `WHERE` (it hasn't been computed yet!).
   - **Analogy:** **Cooking**: pick ingredients (`FROM`/`JOIN`), wash & toss bad ones (`WHERE`), sort into bowls (`GROUP BY`/`HAVING`), plate (`SELECT`), order plates (`ORDER BY`).
   - **Learn:** [Mode SQL Tutorial](https://mode.com/sql-tutorial/introduction-to-sql/)
   </details>

2. <details><summary><strong><code>WHERE</code> vs <code>HAVING</code>?</strong></summary>

   - **Answer:** `WHERE` filters **individual rows *before*** grouping (cannot use aggregates like `SUM`/`COUNT`). `HAVING` filters **groups *after*** `GROUP BY` (used with aggregates like `HAVING COUNT(*) > 5`).
   - **Analogy:** `WHERE` = rejecting spoiled apples **before** putting them in baskets; `HAVING` = tossing baskets with **fewer than 5 apples**.
   - **Learn:** [Mode: `GROUP BY` & `HAVING`](https://mode.com/sql-tutorial/sql-group-by/)
   </details>

3. <details><summary><strong><code>RANK()</code> vs <code>DENSE_RANK()</code> vs <code>ROW_NUMBER()</code>?</strong></summary>

   - **Answer:** On scores `100, 100, 90`: `ROW_NUMBER()` → `1, 2, 3` (always unique — best for dedup!). `RANK()` → `1, 1, 3` (skips 2 after tie). `DENSE_RANK()` → `1, 1, 2` (no gaps — best for *"2nd highest salary"*).
   - **Analogy:** Sports podiums: two gold medalists leave **no silver** (`RANK`) vs **next medal is silver** (`DENSE_RANK`) vs **strict bib numbers** (`ROW_NUMBER`).
   - **Learn:** [Mode: Window Functions](https://mode.com/sql-tutorial/sql-window-functions/)
   </details>

4. <details><summary><strong><code>UNION</code> vs <code>UNION ALL</code>?</strong></summary>

   - **Answer:** `UNION` removes duplicate rows (requires sorting/hashing → slower). `UNION ALL` keeps all rows including duplicates (faster — always prefer it unless you truly need deduplication!).
   - **Analogy:** Merging two guest lists and **crossing off repeats** (`UNION`) vs simply **stapling both sheets together** (`UNION ALL`).
   - **Learn:** [PostgreSQL `UNION` Docs](https://www.postgresql.org/docs/current/queries-union.html)
   </details>

5. <details><summary><strong><code>DELETE</code> vs <code>TRUNCATE</code> vs <code>DROP</code>?</strong></summary>

   - **Answer:** `DELETE` (DML) removes rows one-by-one, supports `WHERE`, fires triggers, can be rolled back. `TRUNCATE` (DDL) wipes *all* rows instantly (resets identity/keeps schema). `DROP` (DDL) deletes the entire **table structure + data**.
   - **Analogy:** Erasing **selected lines** (`DELETE`) · ripping out **all pages but keeping the binder** (`TRUNCATE`) · throwing the **whole binder in the trash** (`DROP`).
   - **Learn:** [PostgreSQL Docs](https://www.postgresql.org/docs/current/sql.html)
   </details>

6. <details><summary><strong>Why does <code>NOT IN</code> break when a subquery returns <code>NULL</code>?</strong></summary>

   - **Answer:** In SQL three-valued logic (`TRUE / FALSE / UNKNOWN`), `x NOT IN (1, 2, NULL)` becomes `x != 1 AND x != 2 AND x != NULL`. Comparing anything to `NULL` returns `UNKNOWN`, so the whole `WHERE` fails and returns **0 rows**! Always use `NOT EXISTS` or `LEFT JOIN ... WHERE right.id IS NULL`.
   - **Analogy:** Asking *"are you sure your name isn't on this list?"* when one line is **smudged out** — you can never be 100% sure, so SQL answers *"unknown"* and drops everyone.
   - **Learn:** [Mode: Subqueries](https://mode.com/sql-tutorial/sql-sub-queries/)
   </details>

7. <details><summary><strong>How do you tune a slow SQL query step-by-step?</strong></summary>

   - **Answer:** Start with `EXPLAIN ANALYZE` to find the actual bottleneck (full table scan, bad row estimates, disk spill, nested loops). Then fix: drop `SELECT *`, filter early (make predicates **sargable** — no `YEAR(dt)`!), pre-aggregate before big joins, add composite/covering indexes (equality cols before range cols), and partition huge tables by date. *(great real-world story for interviews!)*
   - **Analogy:** Reading a **car diagnostic report** before replacing random parts.
   - **Learn:** [Use The Index, Luke!](https://use-the-index-luke.com/) · [Explain Visualizer](https://explain.dalibo.com/)
   </details>

8. <details><summary><strong>What is the leftmost prefix rule for composite indexes?</strong></summary>

   - **Answer:** A composite index on `(a, b, c)` efficiently serves queries filtering on `(a)`, `(a, b)`, or `(a, b, c)` — **not** `(b)` or `(c)` alone! Put **equality** columns first and **range** columns (`>`, `<`, `BETWEEN`) last.
   - **Analogy:** A **phonebook sorted by (Last Name, First Name)** — easy to find everyone named *"Singh"* or *"Singh, Alex"*, useless if you only know *"Alex"*.
   - **Learn:** [Use The Index, Luke! — Anatomy](https://use-the-index-luke.com/sql/anatomy)
   </details>

9. <details><summary><strong>What is SCD Type 2 and how do you implement it?</strong></summary>

   - **Answer:** Slowly Changing Dimension **Type 2** keeps **full history** instead of overwriting old values. Add a **surrogate key** + `effective_from`, `effective_to`, `is_current`. When a customer changes city, `MERGE`/update closes the old row (`effective_to = yesterday, is_current = false`) and inserts a fresh row (`is_current = true`).
   - **Analogy:** Keeping your **old passport stamps/addresses** with start/end dates instead of using white-out over your old city.
   - **Learn:** [Kimball Techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)
   </details>

10. <details><summary><strong>Difference between <code>COUNT(*)</code>, <code>COUNT(1)</code>, and <code>COUNT(column_name)</code>?</strong></summary>

    - **Answer:** `COUNT(*)` and `COUNT(1)` both count **every row** (including `NULL`s) with identical speed in modern engines. `COUNT(col)` counts **only non-`NULL` values** in that column!
    - **Analogy:** Counting **all seats in a bus** (`COUNT(*)`) vs counting **only seats where a passenger wrote their name** (`COUNT(name)`).
    - **Learn:** [Mode: SQL Aggregate Functions](https://mode.com/sql-tutorial/sql-group-by/)
    </details>

---

## SQL Cheat Sheet (High-Yield Interview Patterns)

### Window Functions
```sql
-- Top 2 highest-paid employees per department (ties handled differently)
WITH ranked AS (
    SELECT
        emp_id,
        dept_id,
        salary,
        ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn,
        RANK()       OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk,
        DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS drnk
    FROM employees
)
SELECT emp_id, dept_id, salary
FROM ranked
WHERE drnk <= 2;
```
- `ROW_NUMBER()`: `1, 2, 3, 4` (strictly unique — great for deduplicating rows!)
- `RANK()`: `1, 1, 3, 4` (skips ranks after ties)
- `DENSE_RANK()`: `1, 1, 2, 3` (no gaps — usually what "2nd highest" means)

### `LAG` / `LEAD` & Running Totals
```sql
SELECT
    dt,
    revenue,
    LAG(revenue, 1) OVER (ORDER BY dt) AS prev_day_rev,
    SUM(revenue)    OVER (ORDER BY dt ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS running_total
FROM daily_sales;
```

### Deduplicating a Table (Classic DE Question)
```sql
DELETE FROM events
WHERE id IN (
    SELECT id FROM (
        SELECT
            id,
            ROW_NUMBER() OVER (PARTITION BY user_id, event_type, event_ts ORDER BY ingested_at DESC) AS rn
        FROM events
    ) t
    WHERE rn > 1
);
```

### Duplicate Transactions Within a 5-Minute Window (HSBC Classic!)
```sql
WITH lagged AS (
    SELECT
        txn_id,
        user_id,
        amount,
        txn_ts,
        LAG(txn_ts) OVER (PARTITION BY user_id, amount ORDER BY txn_ts) AS prev_ts
    FROM transactions
)
SELECT *
FROM lagged
WHERE prev_ts IS NOT NULL
  AND txn_ts - prev_ts <= INTERVAL '5 minutes';
```

### Classic SQL Traps
1. **`LEFT JOIN` filter trap:** putting a filter on the right table inside `WHERE` turns it into an `INNER JOIN`. Put it in `ON` instead.
2. **`NOT IN` with `NULL`:** returns **0 rows** if the subquery contains any `NULL`. Always prefer `NOT EXISTS` or `LEFT JOIN ... WHERE right.id IS NULL`.
3. **Join multiplication:** verify key uniqueness before joining two tables, or aggregate before joining.
4. **Non-sargable predicates:** `WHERE YEAR(order_date) = 2026` disables index usage. Write `WHERE order_date >= '2026-01-01' AND order_date < '2027-01-01'`.

### Query Tuning & Indexing (Ties to Your enterprise retail Experience)
- Always mention checking the **execution plan** (`EXPLAIN ANALYZE`) first — look for full table scans, high row estimates mismatch, spills to disk, and nested loops on huge tables.
- **Composite index rule (Leftmost Prefix):** an index on `(a, b, c)` speeds up queries filtering on `(a)`, `(a, b)`, or `(a, b, c)` — **not** `(b)` or `(c)` alone. Put **equality** filters before **range** filters.
- **Partitioning** (e.g., by `date`) prunes entire chunks of data; **clustering/sorting** groups values inside partitions for faster filters and joins.

---

## Python-for-DE Essentials

Interviewers love asking: *"How would you process a 10 GB CSV file on a machine with 2 GB RAM?"*
- **Wrong answer:** `pd.read_csv("big.csv")` (loads everything into RAM → OOM).
- **Right answer:** stream line-by-line or in chunks using a **generator** (`yield`) or `csv.DictReader` / `pd.read_csv(..., chunksize=100_000)`.

```python
import csv

def stream_valid_rows(path):
    """Yield one cleaned row at a time — O(1) memory."""
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            if row.get("amount"):
                yield {
                    "user_id": row["user_id"],
                    "amount": float(row["amount"]),
                }
```

Also know:
- **Idempotency:** running a pipeline twice for the same date should produce the exact same result (use `MERGE` / upsert, or delete-and-reload partition).
- **Retries with exponential backoff** for transient network/DB errors.
- **Dead-letter queue (DLQ):** route malformed records aside instead of crashing a 5-million-row batch job.

---

## Part B: GCP & Data Engineering *(Production SQL & Cloud Focus)*

Complete topic-wise guide for **Data Engineer / Analytics Engineer / GCP Engineer** interviews (3–4 YoE), organized around the exact stack on your resume (**Cloud SQL, Cloud Dataflow / Apache Beam, Python ETL, GCS**).

---

## Best Free Sources
- **GCP Official Architecture Center:** [Google Cloud Architecture Center](https://cloud.google.com/architecture)
- **Apache Beam (Python):** [Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/) · [Beam Python Quickstart](https://beam.apache.org/get-started/quickstart-py/)
- **BigQuery Docs:** [BigQuery Introduction](https://cloud.google.com/bigquery/docs/introduction)
- **Data Engineering Book (classic):** *Fundamentals of Data Engineering* (Joe Reis & Matt Housley)
- **Dimensional Modeling:** [Kimball Techniques](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/)
- **Apache Airflow:** [Airflow Official Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)

---

## 1. Google Cloud Storage (GCS) — Data Lake Layer
- [ ] Storage classes: Standard, Nearline, Coldline, Archive (cost vs access frequency)
- [ ] Object lifecycle policies (auto-tiering / auto-deletion)
- [ ] File formats: **CSV/JSON** (raw landing) vs **Parquet / Avro / ORC** (columnar vs row-based, compression, schema evolution)
- [ ] Partitioning layout in GCS (`gs://bucket/table/dt=2026-12-27/part-000.parquet`)
- Links: [GCS Storage Classes](https://cloud.google.com/storage/docs/storage-classes) · [Object Lifecycle Management](https://cloud.google.com/storage/docs/lifecycle) · [Apache Parquet](https://parquet.apache.org/docs/) · [Apache Avro](https://avro.apache.org/docs/) · [Apache ORC](https://orc.apache.org/docs/)

## 2. Cloud SQL (OLTP / enterprise retail Refactor Focus)
- [ ] Managed MySQL / PostgreSQL / SQL Server features (automated backups, HA, read replicas, connection pooling)
- [ ] Stored procedures & pushdown compute: **why moving row-by-row Python transformations into set-based SQL cuts network I/O and compute cost**
- [ ] Query tuning: `EXPLAIN ANALYZE`, composite index order (leftmost prefix), covering indexes, avoiding row locks / long transactions
- [ ] Vacuum / statistics updates (`ANALYZE`) and handling replication lag
- Links: [Cloud SQL Docs](https://cloud.google.com/sql/docs) · [Use The Index, Luke!](https://use-the-index-luke.com/)

## 3. BigQuery (Analytics / OLAP)
- [ ] Columnar storage & separation of storage and compute
- [ ] **Partitioning** (ingestion-time, date/timestamp column, integer range) vs **Clustering** (up to 4 columns)
- [ ] Cost optimization: avoid `SELECT *`, `require_partition_filter`, dry-run estimates, BI Engine / materialized views
- [ ] On-demand vs Editions (slot reservations)
- [ ] Nested & repeated fields (`STRUCT`, `ARRAY`, `UNNEST`)
- Links: [BigQuery Partitioned Tables](https://cloud.google.com/bigquery/docs/partitioned-tables) · [BigQuery Best Practices](https://cloud.google.com/bigquery/docs/best-practices-performance-overview)

## 4. Cloud Dataflow & Apache Beam (Batch + Streaming)
- [ ] Core abstractions: `Pipeline`, `PCollection`, `PTransform`, `ParDo` / `DoFn`
- [ ] Aggregations: `GroupByKey`, `CombinePerKey` (why `Combine` scales better than `GroupByKey` — map-side combining!)
- [ ] **Event time vs Processing time**, **Windowing** (Fixed, Sliding, Session), **Watermarks**, **Triggers**, allowed lateness
- [ ] Side inputs & Dead-Letter Queues (routing bad records cleanly instead of failing the batch job)
- [ ] Scaling & cost: autoscaling workers, data skew / hot keys, Flex Templates
- Links: [Dataflow Docs](https://cloud.google.com/dataflow/docs) · [Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/)

## 5. Ingestion & Messaging (Pub/Sub, CDC, APIs)
- [ ] **Pub/Sub:** topics, subscriptions (pull vs push), ack deadline, dead-letter topic, at-least-once delivery (why downstream MUST be idempotent!)
- [ ] Batch vs Streaming vs Micro-batch (how to choose based on SLA + cost)
- [ ] **CDC (Change Data Capture):** Debezium / Datastream for syncing Cloud SQL → BigQuery/GCS
- [ ] API ingestion: pagination, rate limits, retries with exponential backoff + jitter
- Links: [Pub/Sub Docs](https://cloud.google.com/pubsub/docs/overview) · [Datastream (CDC)](https://cloud.google.com/datastream/docs/overview) · [Debezium](https://debezium.io/documentation/) · [Python `tenacity` Retries](https://tenacity.readthedocs.io/)

## 6. Orchestration (Airflow / Cloud Composer)
- [ ] DAGs, operators, sensors, XComs (small metadata only — never pass gigabytes!)
- [ ] Backfills, catchup, task retries, SLAs & alerting
- [ ] **Idempotency patterns:** partition overwrite (`WRITE_TRUNCATE`), `MERGE`/upsert, staging-then-swap
- Links: [Cloud Composer Docs](https://cloud.google.com/composer/docs) · [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)

## 7. Medallion / Lakehouse Architecture
- [ ] **Bronze (Raw):** immutable source data, full audit trail
- [ ] **Silver (Cleaned):** deduplicated, typed, validated, schema-enforced
- [ ] **Gold (Curated):** business aggregates, star schema, BI/ML ready
- [ ] Open table formats: **Delta Lake / Apache Iceberg** (ACID transactions, time travel, schema evolution on data lakes)
- Links: [Apache Iceberg Docs](https://iceberg.apache.org/docs/latest/) · [Delta Lake Docs](https://docs.delta.io/latest/index.html)

## 8. Data Quality, Observability & Security
- [ ] 5 pillars of data quality: freshness, volume, schema, distribution, null/uniqueness checks
- [ ] IAM least privilege, service accounts, Secret Manager (never hardcode keys!)
- [ ] PII handling: masking, tokenization, column-level security, encryption at rest/in transit
- Links: [Great Expectations Docs](https://docs.greatexpectations.io/) · [GCP IAM Overview](https://cloud.google.com/iam/docs/overview) · [Secret Manager](https://cloud.google.com/secret-manager/docs/overview)

---

## Top 8 GCP / DE Interview Questions *(Click Any Question for Answer + Analogy + Link)*

1. <details><summary><strong>Why is moving Python ETL logic into SQL stored procedures sometimes dramatically faster &amp; cheaper?</strong></summary>

   - **Answer:** Pulling millions of rows out of Cloud SQL into Python adds huge **network I/O, serialization, and row-by-row loop overhead**. Pushing transforms into **set-based SQL** runs right where the data lives using indexes & query optimizers — cutting GCP billing, speeding up runs, and making debugging/schema edits much simpler *(classic SQL pushdown win!)*.
   - **Analogy:** Sorting **10,000 books inside the library** (SQL pushdown) instead of shipping them to your house, sorting them, and shipping them back (Python loop).
   - **Learn:** [Cloud SQL Docs](https://cloud.google.com/sql/docs)
   </details>

2. <details><summary><strong>Difference between partitioning and clustering in BigQuery?</strong></summary>

   - **Answer:** **Partitioning** splits a table into coarse physical segments (usually by `date`) so queries skip entire days — guarantees cost reduction. **Clustering** sorts data inside each partition by up to 4 columns (`store_id, sku`) for even faster filters/joins and aggregations.
   - **Analogy:** Filing cabinets **by Year** (partition) + **alphabetized folders inside each cabinet** (clustering).
   - **Learn:** [BigQuery Partitioned Tables](https://cloud.google.com/bigquery/docs/partitioned-tables)
   </details>

3. <details><summary><strong>Explain event time vs processing time and how Beam handles late-arriving data.</strong></summary>

   - **Answer:** **Event time** = when the event *actually happened*; **Processing time** = when our pipeline *received* it. Apache Beam uses **Watermarks** (estimate of event-time completeness), **Windowing** (Fixed/Sliding/Session), **Triggers**, and **allowed lateness** to bucket late events accurately.
   - **Analogy:** When you **sent a text on a flight** (event time) vs when it **delivered after landing** (processing time) — a waiter holding the table **5 extra minutes** is a watermark.
   - **Learn:** [Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/)
   </details>

4. <details><summary><strong>How do you guarantee a pipeline is idempotent when Pub/Sub delivers duplicate messages?</strong></summary>

   - **Answer:** Assume **at-least-once** delivery! Write idempotently using a unique `event_id` with **`MERGE`/upsert**, **deduping in window/Silver layer**, or **partition overwrite** (`WRITE_TRUNCATE` / staging-then-swap) so running the same batch twice produces the exact same output.
   - **Analogy:** Pressing an **elevator button 5 times** still calls **1** elevator.
   - **Learn:** [Pub/Sub Docs](https://cloud.google.com/pubsub/docs/overview) · [Airflow Best Practices](https://airflow.apache.org/docs/apache-airflow/stable/best-practices.html)
   </details>

5. <details><summary><strong>CSV vs Parquet vs Avro — when do you pick each?</strong></summary>

   - **Answer:** **CSV/JSON** = human-readable raw exchange/landing. **Parquet** = **columnar** (best for analytics/BigQuery/Spark — tiny compressed files, reads only needed columns!). **Avro** = **row-based** with strong schema evolution (best for streaming/Kafka/write-heavy pipelines).
   - **Analogy:** **CSV** = plain notebook · **Parquet** = neatly binned spreadsheets by column · **Avro** = compact labeled shipping envelopes for streaming.
   - **Learn:** [Apache Parquet](https://parquet.apache.org/docs/) · [Apache Avro](https://avro.apache.org/docs/)
   </details>

6. <details><summary><strong>How do you debug a data discrepancy between source DB and downstream report?</strong></summary>

   - **Answer:** Trace stage-by-stage (Bronze → Silver → Gold): compare **row counts**, **sum of key metrics**, and **primary key uniqueness** at each hop. Look for `LEFT JOIN` multiplication, `NULL`/timezone mismatches, duplicate reruns, stale filters, or late-arriving data. Fix, backfill idempotently, and add automated DQ checks.
   - **Analogy:** Checking the **bank statement at every transfer stop** to find which step dropped ₹500.
   - **Learn:** [Great Expectations Docs](https://docs.greatexpectations.io/)
   </details>

7. <details><summary><strong>What happens when a single key has 80% of your data (hot key / data skew) in Dataflow/Spark?</strong></summary>

   - **Answer:** One worker gets crushed with 80% of rows (OOM / straggler / timeout) while all other workers sit idle! Fix: **salting** (append random `0..N` suffix to the key → partial combine → strip salt → final combine), **combiners** (`CombinePerKey` instead of `GroupByKey`), or **broadcast join** for small lookup tables.
   - **Analogy:** **1 busy cashier** with 80 customers while 9 cashiers stand empty — split that line into 10 smaller queues first, then add up the totals!
   - **Learn:** [Spark Performance Tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html) · [Dataflow Docs](https://cloud.google.com/dataflow/docs)
   </details>

8. <details><summary><strong>How do you handle bad/corrupted records in a 10M-row batch load without aborting the entire job?</strong></summary>

   - **Answer:** Use a **Dead-Letter Queue (DLQ)**: wrap row parsing/validation so valid rows keep flowing straight to Silver, while malformed rows (with error reason + raw payload + timestamp) are routed to `gs://bucket/dlq/dt=...` (or a DLQ Pub/Sub topic) + alert if error rate exceeds a threshold (e.g., >1%).
   - **Analogy:** **Airport quarantine tray** for 1 damaged suitcase so the remaining 299 passengers still fly on time.
   - **Learn:** [Pub/Sub Docs](https://cloud.google.com/pubsub/docs/overview)
   </details>

## PySpark Quick-Hit (HSBC / General DE Rounds)
> **Docs:** [PySpark Documentation](https://spark.apache.org/docs/latest/api/python/index.html) · [PySpark SQL Functions](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html) · [Spark Performance Tuning](https://spark.apache.org/docs/latest/sql-performance-tuning.html) · [PySpark Quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html)
- **Optimize a slow PySpark job:** filter early (predicate pushdown) · select only needed columns · use **Parquet** · [**broadcast join**](https://spark.apache.org/docs/latest/sql-performance-tuning.html#broadcast-hash-join) for small lookup tables · avoid Python UDFs (use built-in `pyspark.sql.functions`) · fix **data skew** (salting / [AQE](https://spark.apache.org/docs/latest/sql-performance-tuning.html#adaptive-query-execution)) · cache wisely (`persist()`) · tune shuffle partitions · inspect [**Spark UI**](https://spark.apache.org/docs/latest/web-ui.html) (spill, skewed tasks).
- **Narrow vs Wide transformations:** *Narrow* (`map`, `filter`, `select`) = no shuffle, stays in same partition; *Wide* (`groupBy`, `join`, `distinct`) = triggers expensive **shuffle** across network.
- **`repartition()` vs `coalesce()`:** [`repartition(n)`](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.repartition.html) does a **full shuffle** (can increase or decrease partitions, evenly balanced); [`coalesce(n)`](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.coalesce.html) **avoids full shuffle** (decrease only — use before writing fewer output files!).
- **Partitioning vs Bucketing in Spark:** **Partitioning** splits data into folders by column value (`dt=...`) for pruning; **Bucketing** hashes rows into a fixed number of files to skip shuffles on repeated joins/aggregations.

---

## Part C: System Design Walkthroughs *(DE & Backend Basics)*

Worked 30–45 minute interview blueprints tailored to a **3–4 YoE Data & Software Engineer (GCP · Python · SQL)**.

## Universal 6-Step Structure (Say This Out Loud)
1. **Clarify requirements** — Volume, velocity (batch vs streaming), latency SLA, read/write patterns, budget.
2. **High-level diagram** — Sources → Ingestion → Storage → Processing → Serving → Monitoring.
3. **Data model / Schema** — Partitioning, clustering, indexes, Star Schema / SCD Type 2.
4. **Reliability & Edge cases** — Idempotency, retries, backfills, dead-letter queue (DLQ), late-arriving data.
5. **Observability & Data Quality** — Freshness, volume, schema, null/uniqueness checks, alerts.
6. **Trade-offs & Cost** — Why X over Y (e.g., batch vs streaming, BigQuery vs Cloud SQL, Parquet vs CSV).

---

## Walkthrough 1: Daily Batch Retail ETL Pipeline on GCP *(Retail / E-Commerce)*

**Prompt:** *"Design a daily pipeline that ingests 50 GB of retail sales & inventory files from stores/APIs, cleans them, and serves BI dashboards by 7 AM."*

```text
[POS APIs / CSV Drops]
        │  (Airflow / Cloud Composer scheduled DAG @ 02:00)
        ▼
[GCS Raw / Bronze]        (Immutable, partitioned: dt=YYYY-MM-DD/*.parquet or raw CSV)
        │  (Cloud Dataflow / Apache Beam  OR  BigQuery load + SQL)
        ▼
[GCS/BQ Silver]           (Typed, deduplicated, DQ checks; bad rows → DLQ bucket)
        │  (SQL / dbt / Stored Procedures — set-based!)
        ▼
[BigQuery / Cloud SQL Gold] (Star Schema: fact_sales, dim_store, dim_product, dim_date)
        │
        ▼
[Looker / BI Dashboard]   (Pre-aggregated marts, partitioned + clustered)
```

**Key talking points interviewers listen for:**
- **Immutable Bronze:** Always keep raw landing data so you can **backfill/replay** after a transformation bug without re-calling source APIs.
- **Pushdown compute:** For heavy relational joins/aggregations, SQL inside BigQuery/Cloud SQL beats pulling rows into Python.
- **Idempotency:** Write to a date partition with `WRITE_TRUNCATE` (or `MERGE` / staging-table swap) so rerunning `dt=2026-12-27` never doubles sales.
- **Dead-Letter Queue (DLQ):** Route malformed rows (bad timestamps, missing SKU) to `gs://bucket/dlq/dt=...` + alert if error rate > 1%, instead of crashing the entire 50 GB job.
- **Data Quality gates:** Check row count within ±20% of 7-day rolling avg, zero null `order_id`, unique PK, freshness SLA alert at 06:30 AM.

---

## Walkthrough 2: Real-Time Clickstream / Event Pipeline on GCP

**Prompt:** *"Design a pipeline to capture 100k web/app events per second and power near-real-time analytics + daily reports."*

```text
[Web / Mobile Apps]
        │  (HTTPS API / Collector)
        ▼
[Cloud Pub/Sub]           (Decouples spikes, buffering, dead-letter topic)
        │
        ▼
[Cloud Dataflow (Beam)]   (Streaming: parse JSON, enrich, dedup, windowing)
    ├── Hot path  ──► [BigQuery (Streaming / Storage Write API)]  (dashboards, <1 min)
    ├── Cold path ──► [GCS Parquet Archive]                       (cheap long-term storage / replay)
    └── Bad rows  ──► [DLQ Pub/Sub Topic / GCS]                   (alerts + manual inspection)
```

**Key talking points:**
- **At-least-once delivery:** Pub/Sub can redeliver messages → downstream **must** deduplicate using `event_id` (or idempotent upsert).
- **Event time vs Processing time:** Use **event time** with **Watermarks** + **Fixed/Sliding Windows** + **allowed lateness** so offline mobile users uploading late still land in the right hour/day bucket.
- **Hot key / Data skew:** If 1 giant tenant/store generates 80% of traffic, add a **salted key** (`tenant_id + "_" + hash(event_id) % N`) for partial aggregation, then combine without salt.
- **Cost control:** Only stream what truly needs sub-minute freshness; batch everything else.

---

## Walkthrough 3: E-Commerce / Retail Star Schema + SCD Type 2

**Prompt:** *"Model a data warehouse for customer orders, products, and stores where customer tier/city and product price can change over time."*

```text
                  dim_date (date_key PK, date, week, month, quarter, is_weekend)
                      │
dim_customer ──►  fact_sales  ◄── dim_product
(SCD Type 2)    (order_line_id,   (SCD Type 2)
                 order_id,
                 date_key FK,
                 cust_sk FK,
                 prod_sk FK,
                 store_sk FK,
                 qty, unit_price,
                 discount, net_amt)
                      │
                  dim_store
```

- **Why snapshot `unit_price` on `fact_sales`?** Even if `dim_product` changes price later, historical revenue stays accurate.
- **Surrogate keys (`cust_sk`) for SCD Type 2:**
  - `dim_customer`: `cust_sk` (PK), `customer_id` (natural key), `city`, `tier`, `effective_from`, `effective_to`, `is_current`.
  - When a customer moves from Delhi → Mumbai, close the old row (`effective_to = yesterday, is_current = false`) and insert a new row with a new `cust_sk`.
- **Partition `fact_sales` by `order_date`**, cluster by `store_sk, prod_sk` (or composite index `(order_date, store_id)` in Cloud SQL).

---

## Walkthrough 4: Light Backend Design — API Rate Limiter / URL Shortener *(If Applying to Backend Roles)*
> **References:** [System Design Primer](https://github.com/donnemartin/system-design-primer) · [Redis Rate Limiting (`INCR` + `EXPIRE`)](https://redis.io/glossary/rate-limiting/) · [BigQuery Storage Write API](https://cloud.google.com/bigquery/docs/write-api) · [dbt Best Practices](https://docs.getdbt.com/best-practices)

### URL Shortener (TinyURL)
- **Write:** `POST /shorten` → generate unique short code (base62 of counter/Snowflake ID, or hash + collision check) → store `(short_code, long_url, created_at, expires_at)` in DB.
- **Read (100:1 read-heavy):** `GET /:code` → check **Redis cache** first → fallback to DB → return `301` (permanent, browser caches) vs `302` (temporary, lets you track click analytics).
- **Scale:** Read replicas + Redis LRU cache + hash-partitioned DB by `short_code`.

### Rate Limiter (Basic)
- **Algorithm:** Token bucket (allows short bursts) or Sliding Window Counter (accurate + low memory).
- **Store:** Redis using atomic `INCR` + `EXPIRE` (or Lua script) keyed by `user_id` or `IP`.
- **Response:** Return HTTP `429 Too Many Requests` + `Retry-After` header.

---

## Quick Trade-Off Cheat Sheet

| Choice A | Choice B | Rule of Thumb |
| --- | --- | --- |
| **Batch** | **Streaming** | Default to **batch** unless business genuinely acts on data in seconds/minutes |
| **OLTP** (Cloud SQL / Postgres) | **OLAP** (BigQuery / Snowflake) | OLTP = fast single-row reads/writes; OLAP = huge columnar scans & aggregations |
| **CSV / JSON** | **Parquet / Avro** | CSV/JSON for raw exchange; **Parquet** for analytics (columnar); **Avro** for streaming/schema evolution |
| **ETL** | **ELT** | Cloud warehouses favor **ELT** (load raw cheap, transform inside warehouse with SQL) |
| **SCD Type 1** | **SCD Type 2** | Type 1 overwrites (fix typos); Type 2 preserves history (pricing, tier, address changes) |
| **SQL Index** | **Partitioning** | Index speeds up selective lookups; partitioning skips entire date/region chunks |
