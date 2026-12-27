# Guide 2: DSA in Python (Basic → Medium → Advanced)

> **Back to roadmap:** [`../README.md`](../README.md) · **Log misses in:** [`../mistake_log.md`](../mistake_log.md)
> **Jump to:** [0. Analogies](#0-dsa-patterns-in-plain-english-analogy-cheat-sheet) · [Sources](#best-free-sources) · [Big-O](#big-o-complexity-quick-reference) · [Part 1](#part-1-foundations-basic--weeks-34-of-roadmap) · [Part 2](#part-2-core-interview-topics-medium--weeks-56-of-roadmap) · [Part 3](#part-3-graphs-backtracking--dp-medium--advanced--weeks-78-of-roadmap) · [Live Coding Flow](#the-25-minute-problem-solving-loop) · [6 Flashcards](#top-6-dsa-concept-questions-click-any-question-for-answer--analogy--link)

Structured specifically for a **1–2 month interview sprint** using **Python**. Focus on **patterns, not memorizing 500 answers**.

---

## 0. DSA Patterns in Plain English *(Analogy Cheat Sheet)*

Before solving LeetCode, lock in the **mental picture** behind every pattern:

| Pattern | Plain-English Analogy | Learn / Visualize |
| --- | --- | --- |
| **Big-O Complexity** | How fast work explodes as input grows (10 cards vs 10 million cards) | [Big-O Cheat Sheet](https://www.bigocheatsheet.com/) |
| **Hash Map (`dict`/`set`)** | **Hotel keycard** straight to Room 402 instead of knocking on every door | [Real Python: Dicts](https://realpython.com/python-dicts/) |
| **Two Pointers** | **Two fingers** sliding inward from both ends of a row of numbers | [NeetCode Practice](https://neetcode.io/practice) |
| **Sliding Window** | A **magnifying glass** sliding across a sentence without re-reading every word | [NeetCode Practice](https://neetcode.io/practice) |
| **Stack / Queue (`deque`)** | **Stack** = pile of plates (Last In, First Out) · **Queue** = metro ticket line (First In, First Out) | [VisuAlgo](https://visualgo.net/en/list) |
| **Binary Search** | Open a **dictionary in the middle**, throw away half every guess | [CP-Algorithms](https://cp-algorithms.com/num_methods/binary_search.html) |
| **Linked List** | **Treasure hunt clues** — each paper note points to the next location | [VisuAlgo](https://visualgo.net/en/list) |
| **Tree / BST** | **Company org chart**; BST keeps smaller values left, bigger values right | [VisuAlgo BST](https://visualgo.net/en/bst) |
| **Heap / Priority Queue** | **Hospital ER triage** — most urgent patient always goes first | [Real Python: `heapq`](https://realpython.com/python-heapq-module/) |
| **Graph (BFS / DFS / Dijkstra)** | **Delhi Metro map** (e.g., transit maps!) — BFS goes ring-by-ring, DFS explores one tunnel deep, Dijkstra picks fastest route | [VisuAlgo Graphs](https://visualgo.net/en/dfsbfs) |
| **Dynamic Programming (DP)** | **Sticky notes** — write down answers so you never solve the same sub-problem twice | [NeetCode Roadmap](https://neetcode.io/roadmap) |

---

## Best Free Sources
- **Structured Roadmap & Tracker:** **[NeetCode.io](https://neetcode.io)** (Start with **Blind 75**, then **NeetCode 150** — Easy + Medium first!)
- **Video Walkthroughs (Python):** **[NeetCode YouTube](https://www.youtube.com/@NeetCode)**
- **Intuition & Deep Explanations:** **[MAZHARMIK/Interview_DS_Algo](https://github.com/MAZHARMIK/Interview_DS_Algo)** (*codestorywithMIK* YouTube)
- **Visualizations:** **[VisuAlgo](https://visualgo.net/en)** (great for Trees, Heaps, Graphs, Sorting)
- **Algorithm Reference:** **[CP-Algorithms](https://cp-algorithms.com/)** (advanced reference only)

---

## Big-O Complexity Quick Reference

| Input Size $n$ | Acceptable Time Complexity | Typical Approach |
| --- | --- | --- |
| $n \le 20$ | $O(2^n)$ or $O(n!)$ | Backtracking, recursion, bitmask DP |
| $n \le 10^3$ | $O(n^2)$ | Nested loops, 2D DP |
| $n \le 10^5$ | $O(n \log n)$ | Sorting, binary search, heap, divide & conquer |
| $n \le 10^6$ | $O(n)$ | Hash map, two pointers, sliding window, stack |
| $n \ge 10^9$ | $O(\log n)$ or $O(1)$ | Binary search on answer, math |

| Data Structure | Access | Search | Insert (end/front) | Delete |
| --- | :---: | :---: | :---: | :---: |
| `list` | $O(1)$ | $O(n)$ | $O(1)$ / $O(n)$ | $O(n)$ |
| `deque` | $O(n)$ | $O(n)$ | $O(1)$ / $O(1)$ | $O(1)$ ends |
| `dict` / `set` | — | $O(1)$ avg | $O(1)$ avg | $O(1)$ avg |
| `heapq` (min-heap) | $O(1)$ peek | $O(n)$ | $O(\log n)$ | $O(\log n)$ pop |
| Sorted list (`bisect`) | $O(1)$ | $O(\log n)$ | $O(n)$ | $O(n)$ |

---

## Part 1: Foundations (Basic — Weeks 3–4 of Roadmap)

- [ ] [**1. Arrays, Hashing & Prefix Sums**](https://neetcode.io/roadmap)
  - Patterns: frequency map ([`Counter`](https://realpython.com/python-counter/)), seen set, complement lookup, prefix sum + hashmap (`subarray sum == k`), [Kadane's algorithm](https://cp-algorithms.com/others/maximum_average_segment.html)
  - Must-do:
    - [ ] [Two Sum](https://leetcode.com/problems/two-sum/) (Easy)
    - [ ] [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) (Easy)
    - [ ] [Valid Anagram](https://leetcode.com/problems/valid-anagram/) (Easy)
    - [ ] [Group Anagrams](https://leetcode.com/problems/group-anagrams/) (Medium)
    - [ ] [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) (Medium)
    - [ ] [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) (Medium)
    - [ ] [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) (Medium)
    - [ ] [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) (Medium)
    - [ ] [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) — Kadane's (Medium)
  - Sources: [NeetCode — Arrays & Hashing](https://neetcode.io/practice) · [MAZHARMIK — Arrays](https://github.com/MAZHARMIK/Interview_DS_Algo)

- [ ] **2. Two Pointers**
  - Patterns: opposite ends (`l = 0, r = n - 1`), fast/slow in-place overwrite, sorting + fixing one element (3Sum)
  - Must-do:
    - [ ] [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) (Easy)
    - [ ] [Two Sum II — Sorted Array](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) (Medium)
    - [ ] [3Sum](https://leetcode.com/problems/3sum/) (Medium)
    - [ ] [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) (Medium)
    - [ ] [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) (Hard — great once comfortable)
  - Sources: [NeetCode — Two Pointers](https://neetcode.io/practice) · [VisuAlgo](https://visualgo.net/en)

- [ ] **3. Sliding Window**
  - Patterns: fixed window size `k`, variable window (expand `r`, shrink `l` while invalid), frequency tracking
  - Must-do:
    - [ ] [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) (Easy)
    - [ ] [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) (Medium)
    - [ ] [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) (Medium)
    - [ ] [Permutation in String](https://leetcode.com/problems/permutation-in-string/) (Medium)
    - [ ] [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) (Hard — classic!)
  - Sources: [NeetCode — Sliding Window](https://neetcode.io/practice) · [MAZHARMIK — Sliding Window](https://github.com/MAZHARMIK/Interview_DS_Algo)

- [ ] **4. Stack & Monotonic Stack**
  - Patterns: matching brackets, tracking min/max, **monotonic stack** (next greater/smaller element!)
  - Must-do:
    - [ ] [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) (Easy)
    - [ ] [Min Stack](https://leetcode.com/problems/min-stack/) (Medium)
    - [ ] [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) (Medium)
    - [ ] [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) (Medium)
    - [ ] [Car Fleet](https://leetcode.com/problems/car-fleet/) (Medium)
    - [ ] [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) (Hard — after core mediums)
  - Sources: [NeetCode — Stack](https://neetcode.io/practice) · [MAZHARMIK — Stack](https://github.com/MAZHARMIK/Interview_DS_Algo)

---

## Part 2: Core Interview Topics (Medium — Weeks 5–6 of Roadmap)

- [ ] [**5. Binary Search**](https://cp-algorithms.com/num_methods/binary_search.html)
  - Patterns: classic search, lower/upper bound (`bisect_left`/`bisect_right`), rotated sorted array, **binary search on answer space**
  - Always use: `mid = l + (r - l) // 2`
  - Must-do:
    - [ ] [Binary Search](https://leetcode.com/problems/binary-search/) (Easy)
    - [ ] [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) (Medium)
    - [ ] [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) (Medium — answer-space template!)
    - [ ] [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) (Medium)
    - [ ] [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) (Medium)
  - Sources: [NeetCode — Binary Search](https://neetcode.io/practice) · [Python `bisect` docs](https://docs.python.org/3/library/bisect.html)

- [ ] **6. Linked List**
  - Patterns: dummy head node, reverse in-place (`prev, curr, nxt`), fast/slow pointers (cycle & middle)
  - Must-do:
    - [ ] [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) (Easy)
    - [ ] [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) (Easy)
    - [ ] [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) (Easy)
    - [ ] [Reorder List](https://leetcode.com/problems/reorder-list/) (Medium)
    - [ ] [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) (Medium)
    - [ ] [LRU Cache](https://leetcode.com/problems/lru-cache/) (Medium — **huge backend/DE favorite!**)
  - Sources: [NeetCode — Linked List](https://neetcode.io/practice) · [VisuAlgo — Linked List](https://visualgo.net/en/list)

- [ ] **7. Trees & Binary Search Trees (BST)**
  - Patterns: DFS (preorder, inorder, postorder), BFS level order (`deque`), returning height/state bottom-up, BST bounds `(low, high)`
  - Must-do:
    - [ ] [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) (Easy)
    - [ ] [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) (Easy)
    - [ ] [Same Tree](https://leetcode.com/problems/same-tree/) (Easy)
    - [ ] [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) (Easy)
    - [ ] [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) (Easy)
    - [ ] [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) (Medium)
    - [ ] [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) (Medium)
    - [ ] [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) (Medium)
    - [ ] [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) (Medium)
  - Sources: [NeetCode — Trees](https://neetcode.io/practice) · [VisuAlgo — BST](https://visualgo.net/en/bst)

- [ ] **8. Heap / Priority Queue**
  - Patterns: Top K elements (size-`k` min-heap), K-way merge, median with two heaps (max-heap + min-heap), greedy scheduling
  - Must-do:
    - [ ] [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) (Easy)
    - [ ] [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) (Easy)
    - [ ] [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) (Medium)
    - [ ] [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) (Medium)
    - [ ] [Task Scheduler](https://leetcode.com/problems/task-scheduler/) (Medium)
    - [ ] [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) (Hard)
  - Sources: [NeetCode — Heap](https://neetcode.io/practice) · [Python `heapq` docs](https://docs.python.org/3/library/heapq.html)

- [ ] **9. Intervals & Greedy**
  - Patterns: sort by start time (merge) vs sort by end time (non-overlapping), jump reachability
  - Must-do:
    - [ ] [Insert Interval](https://leetcode.com/problems/insert-interval/) (Medium)
    - [ ] [Merge Intervals](https://leetcode.com/problems/merge-intervals/) (Medium — **very common!**)
    - [ ] [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) (Medium)
    - [ ] [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) / [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) (Easy/Medium)
    - [ ] [Jump Game](https://leetcode.com/problems/jump-game/) (Medium)
    - [ ] [Gas Station](https://leetcode.com/problems/gas-station/) (Medium)
  - Sources: [NeetCode — Intervals & Greedy](https://neetcode.io/practice)

---

## Part 3: Graphs, Backtracking & DP (Medium → Advanced — Weeks 7–8 of Roadmap)

- [ ] [**10. Recursion & Backtracking**](https://neetcode.io/roadmap)
  - Template: **choose → recurse → undo (pop)**
  - Must-do:
    - [ ] [Subsets](https://leetcode.com/problems/subsets/) (Medium)
    - [ ] [Combination Sum](https://leetcode.com/problems/combination-sum/) (Medium)
    - [ ] [Permutations](https://leetcode.com/problems/permutations/) (Medium)
    - [ ] [Word Search](https://leetcode.com/problems/word-search/) (Medium)
    - [ ] [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) (Medium)
  - Sources: [NeetCode — Backtracking](https://neetcode.io/practice) · [MAZHARMIK — Backtracking](https://github.com/MAZHARMIK/Interview_DS_Algo)

- [ ] [**11. Graphs (High-Yield)**](https://cp-algorithms.com/graph/breadth-first-search.html)
  - Patterns: [Grid DFS/BFS](https://cp-algorithms.com/graph/depth-first-search.html), visited set, [**Topological Sort (Kahn's BFS / DFS)**](https://cp-algorithms.com/graph/topological-sort.html), [**Union-Find (DSU)**](https://cp-algorithms.com/data_structures/disjoint_set_union.html), [**Dijkstra shortest path**](https://cp-algorithms.com/graph/dijkstra.html) *(shortest path on road/transit graphs!)*
  - Must-do:
    - [ ] [Number of Islands](https://leetcode.com/problems/number-of-islands/) (Medium)
    - [ ] [Clone Graph](https://leetcode.com/problems/clone-graph/) (Medium)
    - [ ] [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) (Medium)
    - [ ] [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) (Medium — multi-source BFS)
    - [ ] [Course Schedule](https://leetcode.com/problems/course-schedule/) (Medium — cycle detection / Topo sort)
    - [ ] [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) (Medium)
    - [ ] [Redundant Connection](https://leetcode.com/problems/redundant-connection/) (Medium — Union-Find)
    - [ ] [Network Delay Time](https://leetcode.com/problems/network-delay-time/) (Medium — Dijkstra!)
  - Sources: [NeetCode — Graphs](https://neetcode.io/practice) · [VisuAlgo — Graphs](https://visualgo.net/en/dfsbfs) · [CP-Algorithms — Dijkstra](https://cp-algorithms.com/graph/dijkstra.html)

- [ ] **12. Dynamic Programming (DP) — Only Core Patterns First**
  - Approach: **Recursion → Memoization (`@cache` / dict) → Bottom-up table → Space optimization**
  - Must-do **1D DP:**
    - [ ] [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) (Easy)
    - [ ] [House Robber](https://leetcode.com/problems/house-robber/) / [House Robber II](https://leetcode.com/problems/house-robber-ii/) (Medium)
    - [ ] [Coin Change](https://leetcode.com/problems/coin-change/) (Medium)
    - [ ] [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) (Medium)
    - [ ] [Word Break](https://leetcode.com/problems/word-break/) (Medium)
  - Must-do **2D DP:**
    - [ ] [Unique Paths](https://leetcode.com/problems/unique-paths/) (Medium)
    - [ ] [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) (Medium)
    - [ ] [Edit Distance](https://leetcode.com/problems/edit-distance/) (Medium)
  - Sources: [NeetCode — 1D/2D DP](https://neetcode.io/practice) · [MAZHARMIK — DP](https://github.com/MAZHARMIK/Interview_DS_Algo)

---

## Part 4: Advanced (Only After Everything Above Is Solid)
- [ ] **Trie (Prefix Tree):** [Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/), [Word Search II](https://leetcode.com/problems/word-search-ii/)
- [ ] **Bit Manipulation:** [Single Number](https://leetcode.com/problems/single-number/) (`^` XOR), [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/), [Counting Bits](https://leetcode.com/problems/counting-bits/)
- [ ] **Segment Tree / Fenwick Tree (BIT):** skip for standard 3–4 YoE Data Engineer / Python Backend roles (only needed for competitive programming or rare FAANG hard rounds)

---

## The 25-Minute Problem-Solving Loop
1. Read constraints carefully — pick target Big-O from the table above.
2. Spend **25 min** alone: brute force → spot repeated work → optimize.
3. Stuck? Watch **only the intuition** part of NeetCode / codestorywithMIK. Pause before code and type it yourself.
4. Write a **1-line pattern note** + test edge cases (`[]`, `[x]`, duplicates, negatives, `None`).
5. Re-solve missed problems after **3 days** and **14 days** from a blank editor.

### Live Coding Interview Flow *(from [Tech Interview Handbook](https://www.techinterviewhandbook.org/coding-interview-cheatsheet/))*
1. **Repeat & clarify** — inputs, outputs, sorted?, duplicates?, negatives?, size of `n`?
2. **State brute force first** (with Big-O) → then optimize *before* typing code.
3. **Talk while coding** — keep names clean, break logic into small helpers.
4. **Dry-run by hand** on a normal input **plus** [corner cases](https://www.techinterviewhandbook.org/algorithms/study-cheatsheet/) (`[]`, `[x]`, duplicates, cycles, `None`) before saying *"I'm done."*

---

## Top 6 DSA Concept Questions *(Click Any Question for Answer + Analogy + Link)*

1. <details><summary><strong>Array/<code>list</code> vs Linked List — when to use each?</strong></summary>

   - **Answer:** Arrays (`list`) give **$O(1)$ random access** by index and great CPU cache locality, but inserting/deleting in the middle is $O(n)$. Linked lists give **$O(1)$ insert/delete** if you already hold the node pointer (e.g., inside an **LRU Cache**), but **$O(n)$ search**.
   - **Analogy:** **Row of numbered lockers** (array) vs **treasure-hunt clues** (linked list).
   - **Learn:** [VisuAlgo: Linked List](https://visualgo.net/en/list)
   </details>

2. <details><summary><strong>BFS vs DFS — which one finds the shortest path?</strong></summary>

   - **Answer:** **BFS** (uses a `deque` queue) explores level-by-level, so it **guarantees the shortest path in unweighted graphs**. **DFS** (recursion / stack) goes deep first — better for connected components, cycles, backtracking, and topological sort.
   - **Analogy:** **BFS** = water ripple spreading evenly ring-by-ring; **DFS** = walking one maze tunnel all the way to a dead end before backtracking.
   - **Learn:** [VisuAlgo: Graphs](https://visualgo.net/en/dfsbfs)
   </details>

3. <details><summary><strong>Why does Dijkstra fail with negative edge weights?</strong></summary>

   - **Answer:** Dijkstra greedily locks in the closest unvisited node assuming adding more edges can only *increase* cost. A **negative edge** later could secretly make a "longer" path cheaper! For negative weights, use **Bellman-Ford**. *(e.g., transit maps with positive travel times!)*
   - **Analogy:** Assuming every extra **metro stop adds minutes** — if a secret stop *gave you time back*, your "shortest" guess would be wrong.
   - **Learn:** [CP-Algorithms: Dijkstra](https://cp-algorithms.com/graph/dijkstra.html)
   </details>

4. <details><summary><strong>Greedy vs Dynamic Programming (DP) — how do you tell them apart?</strong></summary>

   - **Answer:** **Greedy** makes the best *local* choice once and never looks back (fast, works only when locally optimal guarantees globally optimal — e.g. interval scheduling). **DP** tries all choices and caches overlapping sub-problems (e.g., **Coin Change**: greedy fails for coins `[1, 3, 4]` making `6`, DP finds `3 + 3 = 2` coins!).
   - **Analogy:** **Greedy** = grabbing the biggest bill in front of you; **DP** = checking all combinations using **sticky notes** to pick the true best total.
   - **Learn:** [NeetCode Roadmap](https://neetcode.io/roadmap)
   </details>

5. <details><summary><strong>Stack vs Queue — where are they used in real systems?</strong></summary>

   - **Answer:** **Stack (LIFO):** undo/redo, function call stack, matching brackets, DFS, monotonic stack. **Queue (FIFO via `deque`):** task/job queues (Pub/Sub, Celery), rate-limit windows, BFS level-order traversal.
   - **Analogy:** **Stack** = pile of cafeteria plates; **Queue** = metro ticket line.
   - **Learn:** [Real Python: `deque`](https://realpython.com/python-deque/)
   </details>

6. <details><summary><strong>How does a Hash Table handle collisions?</strong></summary>

   - **Answer:** When two keys hash to the same slot, engines use either **Chaining** (linked list/bucket per slot) or **Open Addressing** (probe next open slot — what Python's `dict` uses!) and **resize** the table when load factor gets high to keep avg lookup $O(1)$.
   - **Analogy:** Two guests assigned to the same **coat-check hook** — either hang both on that hook (chaining) or step to the next empty hook (open addressing).
   - **Learn:** [Real Python: Dictionaries](https://realpython.com/python-dicts/)
   </details>
