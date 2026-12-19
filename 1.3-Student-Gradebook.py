# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 1  (Python Fundamentals, Strings & Tuples)
#  Question    : 1.3  Immutable Student Gradebook Analytics
# ==============================================================

P = 40                                            # pass mark in each subject
S = ("Maths", "Physics", "Chemistry", "English")  # subject names


def ReadInt(p, a, b):
    while True:
        try:
            n = int(input(p))
            if n < a or n > b:
                print(f"  Enter a value between {a} and {b}.")
                continue
            return n
        except ValueError:
            print("  Invalid input. Enter a whole number.")


def Grade(p):
    if p >= 80:
        return "A"
    elif p >= 65:
        return "B"
    elif p >= 50:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"


print("=" * 45)
print("      IMMUTABLE STUDENT GRADEBOOK")
print("=" * 45)
n = ReadInt("Enter number of students: ", 1, 100)

# ---------- build the gradebook: tuple of (rollNo, name, (m1, m2, m3, m4)) ----------
g = ()
for i in range(n):
    print(f"\nStudent {i + 1}")
    r = ReadInt("  Roll no : ", 1, 99999)
    a = input("  Name    : ").strip()
    m = ()
    for s in S:
        k = ReadInt(f"  {s:<9} marks (0-100): ", 0, 100)
        m = m + (k,)
    t = (r, a, m)            # packing
    g = g + (t,)

# ---------- total, percentage and grade for each student ----------
x = ()
for r, a, m in g:            # unpacking
    t = sum(m)
    p = t / len(m)
    x = x + ((r, a, m, t, p, Grade(p)),)

# ---------- report table ----------
print()
print("=" * 78)
print(f"{'Roll':<6}{'Name':<14}", end="")
for s in S:
    print(f"{s:>10}", end="")
print(f"{'Total':>8}{'%':>8}{'Grade':>7}")
print("-" * 78)
for r, a, m, t, p, d in x:
    print(f"{r:<6}{a:<14}", end="")
    for k in m:
        print(f"{k:>10}", end="")
    print(f"{t:>8}{p:>8.2f}{d:>7}")
print("=" * 78)

# ---------- topper and lowest scorer ----------
h = x[0]
l = x[0]
for e in x:
    if e[4] > h[4]:
        h = e
    if e[4] < l[4]:
        l = e

print()
print(f"Class topper  : {h[1]} (Roll {h[0]}) with {h[4]:.2f}%")
print(f"Lowest scorer : {l[1]} (Roll {l[0]}) with {l[4]:.2f}%")

# ---------- subject-wise averages (nested loops) ----------
print()
print("Subject-wise averages:")
for j in range(len(S)):
    t = 0
    for e in x:
        t = t + e[2][j]
    print(f"  {S[j]:<10}: {t / n:.2f}")

# ---------- students passing all subjects ----------
c = 0
for e in x:
    f = True
    for k in e[2]:
        if k < P:
            f = False
    if f:
        c = c + 1

print()
print(f"Students passing all subjects (>= {P} each): {c} of {n}")

# ---------- ranked tuple of names, highest percentage first ----------
y = tuple(e[1] for e in sorted(x, key=lambda e: e[4], reverse=True))

print()
print("Ranked names:", y)
for i in range(len(y)):
    print(f"  Rank {i + 1}: {y[i]}")
