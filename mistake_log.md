# DSA & SQL Mistake Log (Spaced Repetition)

> **"If you don't log why you got stuck, you will get stuck the exact same way in the interview."**

Use this after every session in your **25-minute loop**:
- Log **only problems you struggled with, needed a hint for, or took >25 min**.
- Re-solve from a **blank editor** after **3 days** and **14 days**.

---

## Status Legend
- `🔴 Stuck` — Needed video/solution to finish
- `🟡 Slow` — Solved, but >25 min or missed an edge case
- `🟢 Clean` — Re-solved cleanly in <20 min from a blank editor

---

## DSA Log

| Date | Topic | Problem | Pattern (1-line trigger) | What tripped me up / Edge case | Retry +3d | Retry +14d | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| *YYYY-MM-DD* | *Arrays* | *[Example] [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/)* | *Prefix sum + hashmap of seen counts* | *Forgot to seed `counts = {0: 1}` for subarrays starting at index 0* | *YYYY-MM-DD* | *YYYY-MM-DD* | 🔴 |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

---

## SQL Log

| Date | Topic | Problem | Pattern (1-line trigger) | SQL Trap / Edge case | Retry +3d | Retry +14d | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| *YYYY-MM-DD* | *Window* | *[Example] [Dept Top 3 Salaries](https://leetcode.com/problems/department-top-three-salaries/)* | *`DENSE_RANK() OVER (PARTITION BY dept ORDER BY sal DESC)`* | *Used `ROW_NUMBER()` instead of `DENSE_RANK()` and dropped ties* | *YYYY-MM-DD* | *YYYY-MM-DD* | 🟡 |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |
| | | | | | | | |

---

## Quick Pattern Cheat Triggers (Review Before Every Mock)

| When the problem says... | Reach for... | Guide |
| --- | --- | --- |
| "Pair/subarray summing to `k`" (negatives allowed) | Prefix sum + hash map (`{0: 1}`) | [Arrays & Hashing](guides/2-dsa.md#part-1-foundations-basic--weeks-34-of-roadmap) |
| "Longest/shortest contiguous substring/subarray" (positive / freq constraint) | Sliding window (expand `r`, shrink `l`) | [Sliding Window](guides/2-dsa.md#part-1-foundations-basic--weeks-34-of-roadmap) |
| "Sorted array" or "minimize the maximum / feasible answer" | Binary search (or binary search on answer) | [Binary Search](guides/2-dsa.md#part-2-core-interview-topics-medium--weeks-56-of-roadmap) |
| "Next greater / smaller element" | Monotonic stack | [Stack](guides/2-dsa.md#part-1-foundations-basic--weeks-34-of-roadmap) |
| "Top K", "Kth largest", "merge K sorted" | Heap (`heapq`, size-`k` min-heap) | [Heap](guides/2-dsa.md#part-2-core-interview-topics-medium--weeks-56-of-roadmap) |
| "Overlapping meetings / ranges" | Sort intervals by start (merge) or end (max non-overlapping) | [Intervals](guides/2-dsa.md#part-2-core-interview-topics-medium--weeks-56-of-roadmap) |
| "Shortest path with non-negative weights" | Dijkstra + min-heap | [Graphs](guides/2-dsa.md#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) |
| "Dependencies / prerequisites / build order" | Topological sort (Kahn's BFS) | [Graphs](guides/2-dsa.md#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) |
| "Connected components / cycle in undirected graph" | Union-Find (DSU) or DFS/BFS | [Graphs](guides/2-dsa.md#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) |
| "Count ways / min cost / choices with overlap" | DP (`@cache` recursion → bottom-up table) | [DP](guides/2-dsa.md#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) |
| SQL: "Top N per group" (with ties) | `DENSE_RANK()` / `RANK()` + CTE | [Window Functions](guides/3-sql-and-de.md#window-functions) |
| SQL: "Deduplicate keeping latest" | `ROW_NUMBER() ... ORDER BY ts DESC` = `1` | [Dedup Pattern](guides/3-sql-and-de.md#deduplicating-a-table-classic-de-question) |
| SQL: "Consecutive days / streaks" | Gaps-and-islands (`dt - ROW_NUMBER()`) or `LAG()` | [Classic Patterns](guides/3-sql-and-de.md#part-2-intermediate-sql-interview-core) |
| SQL: "Missing records / never ordered" | `LEFT JOIN ... WHERE b.id IS NULL` or `NOT EXISTS` (avoid `NOT IN` with `NULL`s!) | [SQL Traps](guides/3-sql-and-de.md#classic-sql-traps) |
