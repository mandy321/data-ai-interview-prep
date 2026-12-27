# Guide 4: Linux, Bash & Production Support *(Production Ops Focus)*

> **Back to roadmap:** [`../README.md`](../README.md)
> **Jump to:** [0. Analogies](#0-linux--bash-in-plain-english-analogy-cheat-sheet) · [1. Log Parsing](#1-file-text--log-parsing-daily-production-work) · [2. System Health](#2-system-health-cpu-memory--disk-debugging) · [3. Permissions & Cron](#3-permissions-cron--services) · [4. Bash Template](#4-safe-production-bash-script-template) · [8 Flashcards](#5-classic-linux--bash-interview-questions-click-any-question-for-answer--analogy--link)

High-yield commands and scripting patterns for **Data Engineer, Backend, and SRE/Support** interviews (directly aligned with your **production support** automation & MTTR experience).

---

## 0. Linux & Bash in Plain English *(Analogy Cheat Sheet)*

| Concept | Plain-English Analogy | Learn Here |
| --- | --- | --- |
| **Pipe (`\|`)** | **Assembly line** — output of command A flows straight into command B | [Linux Journey](https://linuxjourney.com/) |
| **Redirect (`>`, `>>`, `2>&1`)** | **Overwrite** notebook (`>`) vs **append** (`>>`) vs **combine errors + normal output** (`2>&1`) | [ExplainShell](https://explainshell.com/) |
| **`cron`** | **Alarm clock** that runs your Python/Bash script automatically on schedule | [Crontab Guru](https://crontab.guru/) |
| **Permissions (`chmod 755`)** | Door locks for **Owner / Group / Everyone** (Read=4, Write=2, Execute=1) | [`chmod` Man Page](https://man7.org/linux/man-pages/man1/chmod.1.html) |
| **`set -euo pipefail`** | **Safety seatbelt** — crash loudly on the first error instead of silently running forward | [ExplainShell](https://explainshell.com/explain?cmd=set+-euo+pipefail) |

---

## Best Free Sources
- **Interactive Shell Practice:** [Linux Journey](https://linuxjourney.com/)
- **Bash Scripting Guide:** [Pure Bash Bible](https://github.com/dylanaraps/pure-bash-bible) · [ShellCheck](https://www.shellcheck.net/)
- **Command Reference:** [tldr pages](https://tldr.sh/) · [ExplainShell](https://explainshell.com/) (paste any command to see every flag explained!)

---

## 1. File, Text & Log Parsing (Daily Production Work)
> **Docs:** [`grep`](https://www.gnu.org/software/grep/manual/grep.html) · [`tail`](https://man7.org/linux/man-pages/man1/tail.1.html) · [`sort` / `uniq`](https://man7.org/linux/man-pages/man1/uniq.1.html) · [`awk`](https://www.gnu.org/software/gawk/manual/gawk.html) · [`sed`](https://www.gnu.org/software/sed/manual/sed.html) · [`jq`](https://jqlang.org/manual/) · [`find`](https://man7.org/linux/man-pages/man1/find.1.html)
```bash
# Search logs recursively with line numbers, case-insensitive
grep -rni "ERROR\|timeout" /var/log/app/

# Follow live logs + highlight errors
tail -f app.log | grep --line-buffered -i "error"

# Count unique error messages sorted by frequency (classic interview one-liner!)
grep "ERROR" app.log | sort | uniq -c | sort -rn | head -n 10

# Extract column 3 from CSV/space-delimited log with awk
awk -F',' '$4 == "FAILED" {count++} END {print count}' jobs.csv

# In-place text replacement with sed
sed -i 's/old_host/new_host/g' config.env

# Pretty-print & filter JSON logs with jq
cat events.json | jq '.items[] | select(.status == "error") | .message'

# Find files larger than 500MB or older than 7 days
find /var/log -type f -size +500M
find /tmp/staging -type f -mtime +7 -delete
```

## 2. System Health, CPU, Memory & Disk Debugging
> **Docs:** [`htop`](https://htop.dev/) · [`ps`](https://man7.org/linux/man-pages/man1/ps.1.html) · [`free`](https://man7.org/linux/man-pages/man1/free.1.html) · [`df`](https://man7.org/linux/man-pages/man1/df.1.html) · [`du`](https://man7.org/linux/man-pages/man1/du.1.html) · [`ss`](https://man7.org/linux/man-pages/man8/ss.8.html) · [`curl`](https://curl.se/docs/manpage.html) · [`lsof`](https://man7.org/linux/man-pages/man8/lsof.8.html)
```bash
# CPU & processes
top / htop
ps aux | grep python

# Memory & Disk
free -h                  # RAM & swap
df -h                    # disk space per filesystem
du -sh /var/log/* | sort -hr | head   # biggest folders/files

# Network & ports
ss -tulpn                # listening ports + owning process
curl -I https://example.com           # HTTP response headers only
nc -zv db-host 5432                   # quick TCP port check
```

## 3. Permissions, Cron & Services
> **Docs:** [`chmod`](https://man7.org/linux/man-pages/man1/chmod.1.html) · [`chown`](https://man7.org/linux/man-pages/man1/chown.1.html) · [Crontab Guru](https://crontab.guru/) · [`systemctl`](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html) · [`journalctl`](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
```bash
chmod 755 script.sh      # rwxr-xr-x (executable)
chown user:group file    # change owner

# Cron jobs (minute hour day month weekday command)
crontab -l               # list
crontab -e               # edit
# Example: run daily at 02:30 AM and append stdout+stderr to log
# 30 2 * * * /usr/bin/python3 /opt/etl/run.py >> /var/log/etl.log 2>&1

# Systemd services
systemctl status my-service
journalctl -u my-service -n 100 --no-pager
```

## 4. Safe Production Bash Script Template
> **Check & explain:** [ExplainShell `set -euo pipefail`](https://explainshell.com/explain?cmd=set+-euo+pipefail) · [ShellCheck](https://www.shellcheck.net/) · [QuickRef Bash](https://quickref.me/bash)
```bash
#!/usr/bin/env bash
set -euo pipefail   # exit on error, undefined var, or pipe failure

LOG_FILE="/var/log/health_check.log"
log() { echo "[$(date -Iseconds)] $*" | tee -a "$LOG_FILE"; }

log "Starting health check..."
df -h / | awk 'NR==2 {print "Root disk usage:", $5}'
```

## 5. Classic Linux / Bash Interview Questions *(Click Any Question for Answer + Analogy + Link)*

1. <details><summary><strong>What does <code>set -euo pipefail</code> do in a Bash script?</strong></summary>

   - **Answer:** `-e` exits on any command failure; `-u` errors on undefined variables; `-o pipefail` fails a pipeline if *any* command in the pipe fails (not just the last one). Stops scripts from silently continuing with broken data!
   - **Analogy:** A **safety seatbelt** — slam the brakes immediately at the first problem instead of driving blind.
   - **Learn:** [ExplainShell `set -euo pipefail`](https://explainshell.com/explain?cmd=set+-euo+pipefail)
   </details>

2. <details><summary><strong>Difference between <code>&gt;</code>, <code>&gt;&gt;</code>, <code>2&gt;&amp;1</code>, and <code>|</code>?</strong></summary>

   - **Answer:** `>` overwrites a file; `>>` appends to a file; `2>&1` sends **stderr (2)** into **stdout (1)** so errors get logged too; `|` (pipe) feeds one command's stdout into the next command's stdin.
   - **Analogy:** `>` = **white-out & rewrite**, `>>` = **add to bottom**, `2>&1` = **merge errors into main log**, `|` = **assembly line**.
   - **Learn:** [Linux Journey](https://linuxjourney.com/)
   </details>

3. <details><summary><strong>How do you find what is eating 100% disk when <code>df -h</code> says full?</strong></summary>

   - **Answer:** Check biggest folders with `du -sh /* 2>/dev/null | sort -hr | head`. If `du` doesn't match `df`, a **deleted file is still held open** by a running process — find it with `lsof +L1` and restart/gracefully reload that process to release space!
   - **Analogy:** Emptying the **trash bin** while a program still grips the file — it stays on disk until you close the program.
   - **Learn:** [`df` Man Page](https://man7.org/linux/man-pages/man1/df.1.html) · [`lsof` Man Page](https://man7.org/linux/man-pages/man8/lsof.8.html)
   </details>

4. <details><summary><strong>Hard link vs soft (symbolic) link (<code>ln</code> vs <code>ln -s</code>)?</strong></summary>

   - **Answer:** A **hard link** points straight to the exact same **inode** (file data) — deleting the original keeps data alive. A **soft link (symlink)** stores only the *path* to the original — deleting the original leaves a broken shortcut.
   - **Analogy:** **Hard link** = two doors to the **same room**; **Soft link** = a **signpost** pointing to the door.
   - **Learn:** [Linux Journey](https://linuxjourney.com/)
   </details>

5. <details><summary><strong>How do you find and kill a runaway process cleanly?</strong></summary>

   - **Answer:** Find PID via `ps aux | grep <name>` or `htop`. Always send **`SIGTERM` (`kill <pid>`) first** so it closes files/DB connections cleanly — only use **`SIGKILL` (`kill -9 <pid>`)** as a last resort if it ignores `SIGTERM`.
   - **Analogy:** **`SIGTERM`** = asking someone to save & leave; **`SIGKILL`** = pulling the power plug from the wall.
   - **Learn:** [`ps` Man Page](https://man7.org/linux/man-pages/man1/ps.1.html)
   </details>

6. <details><summary><strong>Explain <code>chmod 755</code> vs <code>644</code> vs <code>600</code>.</strong></summary>

   - **Answer:** Each digit sums `r(4) + w(2) + x(1)` for **Owner · Group · Others**. `755` (`rwxr-xr-x`) = scripts/folders (owner full, others read+run). `644` (`rw-r--r--`) = normal config/text files. `600` (`rw-------`) = **SSH keys & secrets** (owner only!).
   - **Analogy:** **House key permissions** — who can view (`r`), repaint (`w`), or enter/run (`x`).
   - **Learn:** [`chmod` Man Page](https://man7.org/linux/man-pages/man1/chmod.1.html)
   </details>

7. <details><summary><strong>What are <code>stdin</code> (0), <code>stdout</code> (1), and <code>stderr</code> (2)?</strong></summary>

   - **Answer:** The 3 default file descriptors every Linux process opens: **0 = input** (keyboard/pipe), **1 = normal output**, **2 = error output** (kept separate so error messages don't corrupt piped data!).
   - **Analogy:** **Inbox (0)**, **finished-work tray (1)**, and **problem-report tray (2)**.
   - **Learn:** [ExplainShell](https://explainshell.com/)
   </details>

8. <details><summary><strong>How would you diagnose a sudden latency spike on a Linux server?</strong></summary>

   - **Answer:** Check top-to-bottom systematically: **(1) CPU & load** (`htop`), **(2) RAM / OOM kills** (`free -h`, `dmesg`), **(3) Disk space & I/O** (`df -h`, `iostat`), **(4) Network/ports/DNS** (`ss -tulpn`, `curl -I`, `nc -zv`), and **(5) App logs** (`journalctl`, `grep`/`tail`).
   - **Analogy:** A doctor checking **pulse → breathing → temperature → bloodwork** in order instead of guessing.
   - **Learn:** [`htop`](https://htop.dev/) · [`journalctl`](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html)
   </details>
