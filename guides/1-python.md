# Guide 1: Python (Days 1–14 Reboot + Complete Reference)

> **Back to roadmap:** [`../README.md`](../README.md)
> **Jump to:** [0. Analogies](#0-python-in-plain-english-analogy-sheet) · [Phase 1 (Days 1–10)](#phase-1-python-syntax-reboot-days-110) · [Phase 2 (Days 11–14)](#phase-2-python-for-data-structures--interviews-days-1114) · [Part 1: Basic](#part-1-basic-python-rebuild-syntax-muscle-memory) · [Part 2: Intermediate](#part-2-intermediate-python-fluent-coding--interviews) · [Part 3: Advanced](#part-3-advanced-python-senior34-yoe-depth) · [Part 4: Python for DE](#part-4-python-for-data-engineering-your-resume-edge) · [10 Flashcards](#top-10-python-interview-questions-click-any-question-for-answer--analogy--link)

Follow the **14-day schedule below first** (type every line yourself — don't just watch). Use the topic checklist underneath as your reference and interview question bank.

---

## 0. Python in Plain English *(Analogy Sheet)*

Forgot the basics? Refresh your intuition in **60 seconds** before Day 1:

| Term | Plain-English Analogy | Learn Here |
| --- | --- | --- |
| **Variable** | A **labeled storage box** holding a value (`age = 27`) | [Variables](https://realpython.com/python-variables/) |
| **`list` / `tuple` / `set` / `dict`** | **Shelf** (ordered, editable) · **Sealed box** (fixed) · **Bag of unique marbles** · **Phonebook** (key → value) | [Collections](https://realpython.com/python-data-structures/) |
| **Loop (`for` / `while`)** | Doing the **same chore** for every item in a laundry basket | [For Loops](https://realpython.com/python-for-loop/) |
| **Function (`def`)** | A **reusable kitchen recipe**: ingredients in → dish out | [Functions](https://realpython.com/defining-your-own-python-function/) |
| **Comprehension** | A **1-line shortcut loop** to build a new list/dict cleanly | [Comprehensions](https://realpython.com/list-comprehension-python/) |
| **`try / except`** | A **car airbag** — catches a crash so your program doesn't blow up | [Exceptions](https://realpython.com/python-exceptions/) |
| **Class / Object (OOP)** | **Cookie cutter** (`class`) vs actual **cookie** (`object`) | [OOP Basics](https://realpython.com/python3-object-oriented-programming/) |
| **Generator (`yield`)** | **Netflix streaming** 1 episode at a time instead of downloading 100 GB into RAM | [Generators](https://realpython.com/introduction-to-python-generators/) |
| **Decorator (`@timer`)** | **Gift-wrapping** a function to add logging/timing without editing inside it | [Decorators](https://realpython.com/primer-on-python-decorators/) |
| **Context Manager (`with`)** | **Auto-closing door** — closes files/DB connections even if an error crashes halfway | [With Statement](https://realpython.com/python-with-statement/) |
| **GIL (`threading` vs `multiprocessing`)** | **1 chef waiting on ovens** (I/O: `threading`/`asyncio`) vs **4 kitchens chopping** (CPU: `multiprocessing`) | [Python GIL](https://realpython.com/python-gil/) |

---

## Phase 1: Python Syntax Reboot (Days 1–10)

**Pick ONE video course:** [Data with Baraa — Free Python Course](https://www.youtube.com/playlist?list=PLNcg_FV9n7qZGfFl2ANI_zISzNp257Lwn) *(fast & visual, DE-focused)* **OR** [Harvard CS50P](https://cs50.harvard.edu/python) *(deep rigor)* — optional alternative: [Corey Schafer Beginner Playlist](https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7). Reading companion: [Automate the Boring Stuff (3rd Ed.)](https://automatetheboringstuff.com/).

| Day | Exact Reading (Automate 3rd Ed.) | Direct Topic Links | Practice Goal |
| --- | --- | --- | --- |
| **1** | **Ch 1** — Python Basics | [Variables](https://realpython.com/python-variables/) · [Data Types](https://realpython.com/python-data-types/) · [`f""` Strings](https://realpython.com/python-f-strings/) · [Operators](https://realpython.com/python-operators-expressions/) | Variables, types, `f""` strings, `//`, `%`, `**` |
| **2** | **Ch 2** — `if-else` & Flow Control | [`if/elif/else`](https://realpython.com/python-conditional-statements/) · [`and/or/not`](https://realpython.com/python-boolean/) · [`is` vs `==`](https://realpython.com/python-is-identity-vs-equality/) | Conditionals & truthy/falsy |
| **3** | **Ch 3** — Loops | [`for`](https://realpython.com/python-for-loop/) · [`while`](https://realpython.com/python-while-loop/) · [`range()`](https://realpython.com/python-range/) · [`enumerate()`](https://realpython.com/python-enumerate/) | Loops, `break/continue`, `enumerate()` |
| **4** | **Ch 4** — Functions | [`def`](https://realpython.com/defining-your-own-python-function/) · [`*args/**kwargs`](https://realpython.com/python-kwargs-and-args/) · [Scope (LEGB)](https://realpython.com/python-scope-legb-rule/) | Functions, default args, return tuples |
| **5** | **Ch 6** — Lists | [Lists & Tuples](https://realpython.com/python-lists-tuples/) · [Sets](https://realpython.com/python-sets/) · [Shallow vs Deep Copy](https://realpython.com/copying-python-objects/) | Slicing (`[::-1]`), `.append/.pop/.sort` |
| **6** | **Ch 7** — Dictionaries | [Dicts](https://realpython.com/python-dicts/) · [`Counter`](https://realpython.com/python-counter/) · [`day01_starter.py`](../practice/day01/day01_starter.py) | `.get()`, `.items()`, frequency counting |
| **7** | **Ch 8** — Strings | [Strings & Methods](https://realpython.com/python-strings/) · [Text Sequence Docs](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str) | `.strip/.split/.join/.replace`, immutability |
| **8** | **Ch 10** — Files + **Ch 18** — CSV/JSON | [Files (`with open`)](https://realpython.com/read-write-files-python/) · [CSV](https://realpython.com/python-csv/) · [JSON](https://realpython.com/python-json/) | `with open(...)`, `json.loads/dumps`, `csv.DictReader` |
| **9** | **Ch 5** — Debugging | [`try/except`](https://realpython.com/python-exceptions/) · [Comprehensions](https://realpython.com/list-comprehension-python/) · [`lambda`](https://realpython.com/python-lambda/) | Exceptions, comprehensions, sort keys |
| **10** | Review day | [OOP Basics](https://realpython.com/python3-object-oriented-programming/) · [`@dataclass`](https://realpython.com/python-data-classes/) | `class`, `__init__`, `self` + tiny CLI tool |

> [!TIP]
> **Confidence Check at Day 10:** Write these 5 functions from a blank editor **without Googling**:
> 1. `count_vowels(s)` — case-insensitive vowel count ([`day01_starter.py`](../practice/day01/day01_starter.py))
> 2. [`two_sum(nums, target)`](https://leetcode.com/problems/two-sum/) — return index pair in $O(n)$
> 3. [`group_anagrams(words)`](https://leetcode.com/problems/group-anagrams/) — group using `defaultdict(list)`
> 4. [`top_k_words(text, k)`](https://leetcode.com/problems/top-k-frequent-words/) — using `Counter`
> 5. Read a CSV file and print average salary per department ([CSV docs](https://realpython.com/python-csv/))

---

## Phase 2: Python for Data Structures & Interviews (Days 11–14)

Focus on these **4 standard-library modules**:
- [`collections`](https://docs.python.org/3/library/collections.html): [`Counter`](https://realpython.com/python-counter/), `defaultdict`, [`deque`](https://realpython.com/python-deque/) (know why `deque.popleft()` is $O(1)$ vs `list.pop(0)` which is $O(n)$)
- [`heapq`](https://realpython.com/python-heapq-module/): `heappush`, `heappop`, `heapify`, min-heap & max-heap negation trick (`-val`)
- [`bisect`](https://docs.python.org/3/library/bisect.html): `bisect_left`, `bisect_right`
- [`itertools`](https://docs.python.org/3/library/itertools.html): `accumulate` (prefix sums), `combinations`, `permutations`

**Also review Python interview questions:**
- [Mutable vs immutable types](https://realpython.com/python-mutable-vs-immutable-types/) (`list/dict/set` vs `int/str/tuple`)
- [Why `[[0]*m]*n` is a bug](https://docs.python.org/3/faq/programming.html#how-do-i-create-a-multidimensional-list) (use `[[0]*m for _ in range(n)]`)
- [Generators (`yield`) vs lists](https://realpython.com/introduction-to-python-generators/) (memory efficiency for ETL pipelines!)
- [Decorators](https://realpython.com/primer-on-python-decorators/) & [context managers (`with`)](https://realpython.com/python-with-statement/)
- [GIL (Global Interpreter Lock)](https://realpython.com/python-gil/) — I/O-bound ([`threading`](https://realpython.com/python-concurrency/)/[`asyncio`](https://realpython.com/async-io-python/)) vs CPU-bound ([`multiprocessing`](https://docs.python.org/3/library/multiprocessing.html))

---

## Complete Topic Checklist (Basic → Intermediate → Advanced → DE)

A complete topic-wise Python study guide tailored for a **returning developer reboot** and **Data & Software Engineer interviews (Python + SQL + GCP)**. Every topic includes checkboxes, what to master, and the best free source links.

---

## Fast-Start Interactive Reboot
- **[Data with Baraa — Free Python Course](https://www.youtube.com/playlist?list=PLNcg_FV9n7qZGfFl2ANI_zISzNp257Lwn)** (Best visual Data Engineer Python course)
- **[CodeShack — Learn Python](https://codeshack.io/learn/python)** (33 interactive in-browser lessons)
- **[Automate the Boring Stuff with Python (3rd Ed.)](https://automatetheboringstuff.com/)** (Free online book — focus on Ch 1–8, 10, 18)
- **[Harvard CS50P](https://cs50.harvard.edu/python)** ([YouTube Playlist](https://www.youtube.com/playlist?list=PLhQjrBD2T3817j24-GogXmWqO5Q5vYy0V)) — Lecture-style deep dive with auto-graded problem sets
- **[Corey Schafer — Python Beginner Tutorials](https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7)** (Alternative concise YouTube series)
- **[Official Python Tutorial](https://docs.python.org/3/tutorial/index.html)** & **[Built-in Functions Reference](https://docs.python.org/3/library/functions.html)**

---

## Part 1: Basic Python (Rebuild Syntax Muscle Memory)

- [ ] **1. Setup, Interpreter & Basics**
  - Variables, dynamic typing, `print()`, `input()`, comments, indentation rules
  - Data types: `int`, `float`, `str`, `bool`, `None`
  - Operators: arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), comparison (`==`, `!=`, `<`, `>`), logical (`and`, `or`, `not`), identity (`is`, `is not`), membership (`in`, `not in`)
  - Type casting: `int()`, `float()`, `str()`, `bool()`, truthy/falsy values (`0`, `""`, `[]`, `{}`, `None`)
  - Sources: [CodeShack Getting Started](https://codeshack.io/learn/python) · [Automate Ch 1](https://automatetheboringstuff.com/) · [Corey Schafer — Strings & Numbers](https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7)

- [ ] **2. Conditionals & Control Flow**
  - `if`, `elif`, `else`, nested conditionals, ternary expression (`a if cond else b`)
  - Short-circuit evaluation (`and`/`or`), chained comparisons (`1 <= x <= 10`)
  - `match / case` (structural pattern matching, Python 3.10+)
  - Sources: [CodeShack Making Decisions](https://codeshack.io/learn/python) · [Automate Ch 2](https://automatetheboringstuff.com/) · [Real Python — Conditional Statements](https://realpython.com/python-conditional-statements/)

- [ ] **3. Loops & Iteration**
  - `for` loops, `while` loops, `range(start, stop, step)`
  - `break`, `continue`, `pass`, `for ... else`
  - `enumerate()` (index + value), `zip()` (parallel iteration), `reversed()`, `sorted()`
  - Sources: [CodeShack Loops](https://codeshack.io/learn/python) · [Automate Ch 3](https://automatetheboringstuff.com/) · [Real Python — For Loops](https://realpython.com/python-for-loop/)

- [ ] **4. Functions & Scope** *(Day 4)*
  - `def`, parameters vs arguments, default values (**never use mutable defaults like `x=[]`!**)
  - Positional vs keyword arguments, `*args`, `**kwargs`
  - Returning multiple values (tuple unpacking)
  - **LEGB** scope rule (Local, Enclosing, Global, Built-in), `global` vs `nonlocal`
  - Sources: [CodeShack Functions & Modules](https://codeshack.io/learn/python) · [Automate Ch 4](https://automatetheboringstuff.com/) · [Real Python — Defining Functions](https://realpython.com/defining-your-own-python-function/)

- [ ] **5. Core Collections (Lists, Tuples, Sets, Dictionaries)** *(Days 5–6)*
  - **List (mutable, ordered):** `.append()`, `.extend()`, `.pop()`, `.insert()`, `.remove()`, `.sort(key=..., reverse=...)`, slicing, shallow vs deep copy
  - **Tuple (immutable, hashable):** unpacking (`a, b = b, a`), namedtuples, using tuples as dict keys
  - **Set (mutable, unique, $O(1)$ lookup):** `.add()`, `.discard()`, `.remove()`, union (`|`), intersection (`&`), difference (`-`), symmetric difference (`^`)
  - **Dict (key → value, $O(1)$ avg lookup):** `.get(k, default)`, `.keys()`, `.values()`, `.items()`, `.setdefault()`, `.pop()`, merging (`d1 | d2`)
  - Sources: [CodeShack Collections](https://codeshack.io/learn/python) · [Automate Ch 6 & Ch 7](https://automatetheboringstuff.com/) · [Python Docs — Data Structures](https://docs.python.org/3/tutorial/datastructures.html)

- [ ] **6. Strings & Text Manipulation** *(Day 7)*
  - String immutability, indexing, slicing (`s[start:stop:step]`, `s[::-1]`)
  - f-strings (`f"{val:.2f}"`, `f"{name=}"`)
  - Essential methods: `.strip()`, `.lower()`, `.upper()`, `.split()`, `.join()`, `.replace()`, `.find()`, `.count()`, `.startswith()`, `.endswith()`, `.isdigit()`, `.isalpha()`, `.isalnum()`
  - ASCII helpers: `ord()`, `chr()`
  - Sources: [Automate Ch 8](https://automatetheboringstuff.com/) · [Python Docs — Text Sequence Type](https://docs.python.org/3/library/stdtypes.html#text-sequence-type-str)

---

## Part 2: Intermediate Python (Fluent Coding & Interviews)

- [ ] **7. Comprehensions & Functional Tools**
  - List comprehensions: `[x * x for x in nums if x > 0]`
  - Dict & Set comprehensions: `{k: v for k, v in pairs}`
  - Generator expressions: `(x * x for x in range(10**7))` — lazy, $O(1)$ memory
  - `lambda`, `map()`, `filter()`, `any()`, `all()`, `functools.reduce()`
  - Sources: [Real Python — List Comprehensions](https://realpython.com/list-comprehension-python/) · [Corey Schafer — Comprehensions](https://www.youtube.com/playlist?list=PL-osiE80TeTskrapNbzXhwoFUiLCjGgY7)

- [ ] **8. File I/O, CSV, JSON & Context Managers**
  - `with open(path, "r", encoding="utf-8") as f:` (why `with` prevents leaked file handles)
  - Reading line-by-line (streaming big files without OOM!)
  - `csv.reader`, `csv.DictReader`, `csv.DictWriter`
  - `json.loads()`, `json.dumps()`, `json.load()`, `json.dump()`
  - `pathlib.Path` (modern replacement for `os.path`)
  - Sources: [Automate Ch 10 & Ch 18](https://automatetheboringstuff.com/) · [Real Python — Working With Files](https://realpython.com/working-with-files-in-python/) · [Real Python — JSON](https://realpython.com/python-json/)

- [ ] **9. Error Handling, Debugging & Logging**
  - `try`, `except SpecificError as e`, `else`, `finally`, `raise`
  - Custom exception classes, never swallowing errors with bare `except:`
  - `logging` module (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `EXCEPTION`) instead of `print()` in production
  - Sources: [Automate Ch 5](https://automatetheboringstuff.com/) · [Real Python — Exceptions](https://realpython.com/python-exceptions/) · [Real Python — Logging](https://realpython.com/python-logging/)

- [ ] **10. Modules, Packages & Virtual Environments**
  - `import`, `from x import y`, `if __name__ == "__main__":`
  - `venv` (`python3 -m venv .venv`), `pip`, `requirements.txt`, `pyproject.toml`
  - Sources: [Python Docs — Modules](https://docs.python.org/3/tutorial/modules.html) · [Real Python — Virtual Environments](https://realpython.com/python-virtual-environments-a-primer/)

- [ ] **11. Object-Oriented Programming (OOP)**
  - `class`, `__init__`, `self`, instance vs class attributes
  - Encapsulation (`_protected`, `__private` name mangling), `@property`
  - Inheritance, `super()`, polymorphism, composition over inheritance
  - Magic/dunder methods: `__str__`, `__repr__`, `__eq__`, `__hash__`, `__lt__`, `__len__`
  - `@classmethod`, `@staticmethod`, `@dataclass`
  - Sources: [CodeShack Objects & Data](https://codeshack.io/learn/python) · [Corey Schafer — Python OOP Playlist](https://www.youtube.com/playlist?list=PL-osiE80TeTsqhIuOqKhwlXsIBIdSeYtc) · [Real Python — Data Classes](https://realpython.com/python-data-classes/)

- [ ] **12. Essential Standard Library for Interviews**
  - `collections`: `Counter`, `defaultdict`, `deque` ($O(1)$ `popleft()`), `OrderedDict`, `namedtuple`
  - `heapq`: `heappush`, `heappop`, `heapify`, `nlargest`, `nsmallest` (max-heap via `-val`)
  - `bisect`: `bisect_left`, `bisect_right`
  - `itertools`: `accumulate`, `groupby`, `permutations`, `combinations`, `product`, `chain`
  - `functools`: `lru_cache` / `@cache` (instant DP memoization!), `partial`
  - `math`: `gcd`, `lcm`, `isqrt`, `ceil`, `floor`, `inf`
  - `re` (regex basics: `search`, `match`, `findall`, `sub`) & `datetime` / `zoneinfo`
  - Sources: [Python Docs — `collections`](https://docs.python.org/3/library/collections.html) · [`heapq`](https://docs.python.org/3/library/heapq.html) · [`itertools`](https://docs.python.org/3/library/itertools.html) · [`functools`](https://docs.python.org/3/library/functools.html)

---

## Part 3: Advanced Python (Senior/3–4 YoE Depth)

- [ ] **13. Iterators & Generators (`yield`)**
  - Iterator protocol (`__iter__`, `__next__`, `StopIteration`)
  - Generator functions (`yield`), `yield from`, memory-efficient ETL streaming pipelines
  - Sources: [Real Python — Generators](https://realpython.com/introduction-to-python-generators/)

- [ ] **14. Closures, Decorators & Higher-Order Functions**
  - Functions as first-class objects, closures, capturing variables
  - Writing decorators (`@retry`, `@timing`), preserving metadata with `@functools.wraps`
  - Decorators with arguments
  - Sources: [Real Python — Decorators](https://realpython.com/primer-on-python-decorators/)

- [ ] **15. Custom Context Managers**
  - `__enter__` / `__exit__`, `@contextlib.contextmanager`
  - Database transactions, file handles, locks, temporary resources
  - Sources: [Real Python — Context Managers](https://realpython.com/python-with-statement/)

- [ ] **16. Memory Management, Mutability & Internals**
  - Pass-by-object-reference (assignment vs mutation)
  - Shallow copy (`copy.copy`) vs deep copy (`copy.deepcopy`)
  - Reference counting, cyclic garbage collector (`gc`), why `[[0]*m]*n` fails
  - How Python dicts & sets work under the hood (hash tables, load factor, hashable keys)
  - Sources: [Real Python — Memory Management](https://realpython.com/python-memory-management/) · [Real Python — Dictionaries Internals](https://realpython.com/python-dicts/)

- [ ] **17. Type Hints & Testing**
  - Type annotations (`list[int]`, `dict[str, int]`, `int | None`, `Callable`), `mypy`
  - Unit testing with `pytest` (fixtures, `parametrize`, mocking API/DB calls)
  - Sources: [Real Python — Type Checking](https://realpython.com/python-type-checking/) · [Real Python — Pytest](https://realpython.com/pytest-python-testing/)

- [ ] **18. Concurrency & the GIL**
  - **GIL (Global Interpreter Lock):** why Python threads don't speed up CPU-bound work
  - **I/O-bound** (APIs, DB queries, file downloads): `threading`, `concurrent.futures.ThreadPoolExecutor`, `asyncio` (`async`/`await`)
  - **CPU-bound** (heavy parsing, math, transforms): `multiprocessing`, `ProcessPoolExecutor`
  - Sources: [Real Python — Python GIL](https://realpython.com/python-gil/) · [Real Python — Speed Up With Concurrency](https://realpython.com/python-concurrency/) · [Real Python — Async IO](https://realpython.com/async-io-python/)

---

## Part 4: Python for Data Engineering (Your Resume Edge)

- [ ] **19. Working With Data & Pipelines**
  - Chunked CSV/JSON ingestion (`csv.DictReader` + generators, `pandas.read_csv(..., chunksize=...)`)
  - **Pandas / Polars core:** filtering, `groupby().agg()`, `merge()`, `pivot_table()`, handling `NaN`, vectorized operations (avoiding `.iterrows()`)
  - **Apache Beam / Cloud Dataflow (Python):** `PCollection`, `ParDo`, `DoFn`, `GroupByKey`, `CombinePerKey`, windowing & triggers
  - **API & Retry Patterns:** `requests.Session`, pagination, exponential backoff, idempotent writes
  - Sources: [Corey Schafer — Pandas Playlist](https://www.youtube.com/@coreyms/playlists) · [Apache Beam Python Quickstart](https://beam.apache.org/get-started/quickstart-py/) · [Real Python — Requests](https://realpython.com/python-requests/)

---

## Top 10 Python Interview Questions *(Click Any Question for Answer + Analogy + Link)*

1. <details><summary><strong>Difference between <code>list</code>, <code>tuple</code>, <code>set</code>, and <code>dict</code>?</strong></summary>

   - **Answer:** `list` = ordered & mutable ($O(n)$ search). `tuple` = ordered & immutable (hashable, safe as dict keys). `set` = unordered, unique items ($O(1)$ avg lookup). `dict` = key → value map ($O(1)$ avg lookup, preserves insertion order in Python 3.7+).
   - **Analogy:** **Shelf** (`list`) · **sealed glass box** (`tuple`) · **bag of unique marbles** (`set`) · **phonebook** (`dict`).
   - **Learn:** [Real Python: Data Structures](https://realpython.com/python-data-structures/) · [Python Time Complexity](https://wiki.python.org/moin/TimeComplexity)
   </details>

2. <details><summary><strong>Difference between <code>is</code> and <code>==</code>?</strong></summary>

   - **Answer:** `==` checks **value equality** (do these two objects hold the same contents?). `is` checks **identity** (are both names pointing to the exact same object in memory?). Always use `is None` / `is not None` for `None`.
   - **Analogy:** Two identical ₹500 notes are `==` (same value), **not** `is` (not the exact same physical note).
   - **Learn:** [Real Python: `is` vs `==`](https://realpython.com/python-is-identity-vs-equality/)
   </details>

3. <details><summary><strong>What is a generator, and how would you read a 10 GB CSV with 2 GB RAM?</strong></summary>

   - **Answer:** A generator (`yield`) produces **one item at a time lazily** instead of loading everything into RAM — $O(1)$ memory! To read a 10 GB CSV on 2 GB RAM, iterate line-by-line with `with open(...)` + `csv.DictReader` (or `pandas.read_csv(..., chunksize=100_000)`) and yield/aggregate incrementally.
   - **Analogy:** **Netflix streaming** 1 episode at a time instead of downloading all 100 seasons before pressing play.
   - **Learn:** [Real Python: Generators](https://realpython.com/introduction-to-python-generators/)
   </details>

4. <details><summary><strong>Why is <code>def f(items=[])</code> a bug?</strong></summary>

   - **Answer:** Default arguments are evaluated **once when the function is defined**, not on every call — so every call mutates the *same* list! Fix: use `def f(items=None):` and create `items = []` inside the function.
   - **Analogy:** Leaving one **shared shopping basket** at the store door instead of grabbing a fresh basket for each shopper.
   - **Learn:** [Mutable Default Arguments Gotcha](https://docs.python-guide.org/writing/gotchas/#mutable-default-arguments)
   </details>

5. <details><summary><strong>Why is <code>[[0] * 3] * 3</code> a bug?</strong></summary>

   - **Answer:** Multiplying a list of lists copies the **reference** to the *same* inner list 3 times, so changing `grid[0][0] = 1` changes *every* row! Fix: use a list comprehension: `[[0] * 3 for _ in range(3)]`.
   - **Analogy:** Printing **3 copies of the link** to the same Google Doc instead of creating 3 separate Docs — edit one, all 3 change.
   - **Learn:** [Python FAQ: Multidimensional Lists](https://docs.python.org/3/faq/programming.html#how-do-i-create-a-multidimensional-list)
   </details>

6. <details><summary><strong>Shallow copy vs deep copy?</strong></summary>

   - **Answer:** A **shallow copy** (`copy.copy`, `list[:]`) duplicates the outer container only — nested lists/dicts remain *shared references*. A **deep copy** (`copy.deepcopy`) recursively clones everything inside so mutations are completely isolated.
   - **Analogy:** **Shallow** = copying a folder full of **shortcuts**; **Deep** = copying the actual files inside too.
   - **Learn:** [Real Python: Copying Objects](https://realpython.com/copying-python-objects/)
   </details>

7. <details><summary><strong>What are <code>*args</code> and <code>**kwargs</code>?</strong></summary>

   - **Answer:** `*args` collects extra **positional** arguments into a `tuple`. `**kwargs` collects extra **keyword** arguments into a `dict`. Super common in decorators and wrapper functions that forward arbitrary arguments.
   - **Analogy:** `*args` = a **numbered list** of extras; `**kwargs` = **labeled gift tags** (`key=value`).
   - **Learn:** [Real Python: `*args` & `**kwargs`](https://realpython.com/python-kwargs-and-args/)
   </details>

8. <details><summary><strong>What is a decorator? Write a simple <code>@timer</code> decorator.</strong></summary>

   - **Answer:** A decorator is a function that **takes another function, wraps extra behavior around it** (logging, timing, retries, auth), and returns the wrapped function — using `@functools.wraps(fn)` to keep the original name/docstring.
   - **Analogy:** **Gift-wrapping** a box — the gift inside stays untouched, but you added wrapping paper and a tag around it.
   - **Learn:** [Real Python: Decorators](https://realpython.com/primer-on-python-decorators/)
   </details>

9. <details><summary><strong>What is the GIL, and when do you use <code>threading</code> vs <code>asyncio</code> vs <code>multiprocessing</code>?</strong></summary>

   - **Answer:** CPython's **Global Interpreter Lock (GIL)** allows only one thread to execute Python bytecode at a time — so threads don't speed up CPU-heavy math. Use **`asyncio` or `threading`** for **I/O-bound** work (APIs, DB calls, files) and **`multiprocessing`** for **CPU-bound** work (heavy parsing, math, transforms).
   - **Analogy:** **I/O (`threading`/`asyncio`)** = 1 chef waiting on 5 boiling pots; **CPU (`multiprocessing`)** = hiring 4 separate kitchens to chop vegetables in parallel.
   - **Learn:** [Real Python: Python GIL](https://realpython.com/python-gil/) · [Concurrency](https://realpython.com/python-concurrency/)
   </details>

10. <details><summary><strong>How does Python's <code>dict</code> achieve $O(1)$ average lookup, and why can't a <code>list</code> be a dict key?</strong></summary>

    - **Answer:** Python runs `hash(key)` to jump straight to an internal hash-table bucket in $O(1)$ avg time (resolving rare collisions via open addressing). Keys must be **hashable (immutable)** so their hash never changes after insertion — a mutable `list` could change its hash and get lost forever!
    - **Analogy:** Filing mail by a person's **permanent PIN code** — if they could secretly mutate their PIN after filing, you'd never find their letter again.
    - **Learn:** [Real Python: Dictionaries](https://realpython.com/python-dicts/)
    </details>
