# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 4  (File Handling & Introduction to NumPy)
#  Question    : 4.1  Multi-File Log Analyzer & Report Generator
# ==============================================================

import random
from datetime import datetime, timedelta

M = {
    "INFO": [
        "User login successful from web portal",
        "Database connection established",
        "Cache refreshed for product catalog",
        "Scheduled backup completed",
        "User logout from web portal",
        "Payment request received from user",
    ],
    "WARNING": [
        "High memory usage detected on server",
        "Slow database response time",
        "Disk usage above 80 percent",
        "Retrying payment gateway connection",
    ],
    "ERROR": [
        "Database connection timeout",
        "Payment gateway connection failed",
        "File not found on server",
        "Unauthorized login attempt from unknown user",
    ],
}

# ---------------- 1. generate a sample log file (mode "w") ----------------
random.seed(10665)
t = datetime(2026, 12, 18, 9, 0, 0)

with open("server.log", "w") as f:
    for i in range(25):
        l = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
        m = random.choice(M[l])
        f.write(f"{t.strftime('%Y-%m-%d %H:%M:%S')} [{l}] {m}\n")
        t = t + timedelta(minutes=random.randint(1, 15), seconds=random.randint(0, 59))

print("Created server.log")

# ---------------- 2. read and analyse the log (mode "r") ----------------
n = 0                                       # lines
w = 0                                       # words
c = 0                                       # characters
s = {"INFO": 0, "WARNING": 0, "ERROR": 0}   # severity counts
q = {}                                      # word frequencies

with open("Server.log", "r") as f:
    for x in f:
        n = n + 1
        w = w + len(x.split())
        c = c + len(x)
        for k in s:
            if f"[{k}]" in x:
                s[k] = s[k] + 1
        g = x.split("] ", 1)[1]             # message part only
        for y in g.lower().split():
            if y.isalpha() and len(y) > 3:  # skip numbers and short words
                q[y] = q.get(y, 0) + 1

p = sorted(q.items(), key=lambda e: (-e[1], e[0]))[:5]

# ---------------- 3. write the formatted report (mode "w") ----------------
with open("Report.txt", "w") as f:
    f.write("=" * 45 + "\n")
    f.write("        SERVER LOG ANALYSIS REPORT\n")
    f.write("=" * 45 + "\n")
    f.write("Log file         : Server.log\n")
    f.write(f"Total lines      : {n}\n")
    f.write(f"Total words      : {w}\n")
    f.write(f"Total characters : {c}\n")
    f.write("-" * 45 + "\n")
    f.write("Severity counts:\n")
    for k in s:
        f.write(f"  {k:<8} : {s[k]:>3}  ({s[k] / n * 100:.1f}%)\n")
    f.write("-" * 45 + "\n")
    f.write("Top 5 most frequent words (in messages):\n")
    for i in range(len(p)):
        f.write(f"  {i + 1}. {p[i][0]:<12} {p[i][1]} times\n")
    f.write("=" * 45 + "\n")

print("Report written to Report.txt")

# ---------------- 4. append an execution timestamp (mode "a") ----------------
with open("Audit.txt", "a") as f:
    d = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    f.write(f"{d} | log analyzer run | lines = {n} | errors = {s['ERROR']}\n")

print("Audit entry appended to Audit.txt")

# ---------------- show the report on screen ----------------
with open("Report.txt", "r") as f:
    print()
    print(f.read())
