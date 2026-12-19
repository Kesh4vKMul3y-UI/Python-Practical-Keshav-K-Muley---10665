# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 3  (Object-Oriented Programming in Python)
#  Question    : 3.3  OOP Library Management Capstone
# ==============================================================

from datetime import date, timedelta


class Book:

    def __init__(self, i, t, a):
        if not Book.ValidateIsbn(i):
            raise ValueError(f"Invalid ISBN: {i}")
        self.isbn = i
        self.title = t
        self.author = a
        self.available = True

    @staticmethod
    def ValidateIsbn(s):
        # ISBN-13 check: weights 1, 3, 1, 3 ... total must be divisible by 10
        s = s.replace("-", "")
        if len(s) != 13 or not s.isdigit():
            return False
        t = 0
        for i in range(13):
            if i % 2 == 0:
                t = t + int(s[i])
            else:
                t = t + 3 * int(s[i])
        return t % 10 == 0

    def __str__(self):
        if self.available:
            a = "Available"
        else:
            a = "Issued"
        return f"  {self.isbn} | {self.title:<28} | {self.author:<18} | {a}"


class Member:

    LIMIT = 3   # maximum books a member can hold at a time

    def __init__(self, i, n):
        self.mid = i
        self.name = n
        self.borrowed = {}    # isbn -> due date
        self.fine = 0.0

    def CanBorrow(self):
        return len(self.borrowed) < Member.LIMIT

    def __str__(self):
        return f"  {self.mid} | {self.name:<12} | Books held: {len(self.borrowed)} | Fine due: Rs.{self.fine:.2f}"


class Library:

    loanDays = 14        # class variable: default loan period
    finePerDay = 5.0     # class variable: fine in Rs. per late day

    def __init__(self, n):
        self.name = n
        self.catalog = {}    # isbn -> Book      (composition)
        self.members = {}    # member id -> Member (composition)
        self.log = []        # transaction log

    @classmethod
    def SetLoanDays(cls, n):
        if n <= 0:
            raise ValueError("Loan days must be positive.")
        cls.loanDays = n

    def AddBook(self, b):
        if b.isbn in self.catalog:
            raise ValueError("A book with this ISBN already exists.")
        self.catalog[b.isbn] = b
        self.log.append(f"ADD BOOK   | {b.isbn} | {b.title}")

    def AddMember(self, m):
        if m.mid in self.members:
            raise ValueError("Member ID already exists.")
        self.members[m.mid] = m
        self.log.append(f"ADD MEMBER | {m.mid} | {m.name}")

    def GetBook(self, i):
        if i not in self.catalog:
            raise LookupError(f"No book with ISBN {i}.")
        return self.catalog[i]

    def GetMember(self, i):
        if i not in self.members:
            raise LookupError(f"No member with ID {i}.")
        return self.members[i]

    def Issue(self, i, k, d):
        m = self.GetMember(i)
        b = self.GetBook(k)
        if not b.available:
            raise RuntimeError(f"'{b.title}' is already issued.")
        if not m.CanBorrow():
            raise RuntimeError(f"{m.name} has reached the limit of {Member.LIMIT} books.")
        u = d + timedelta(days=Library.loanDays)
        b.available = False
        m.borrowed[k] = u
        self.log.append(f"ISSUE      | {k} -> {i} | due {u}")
        return u

    def ReturnBook(self, i, k, d):
        m = self.GetMember(i)
        b = self.GetBook(k)
        if k not in m.borrowed:
            raise RuntimeError(f"{m.name} has not borrowed '{b.title}'.")
        u = m.borrowed.pop(k)
        b.available = True
        l = (d - u).days
        f = 0.0
        if l > 0:
            f = l * Library.finePerDay
            m.fine = m.fine + f
        self.log.append(f"RETURN     | {k} <- {i} | late {max(l, 0)} days | fine Rs.{f:.2f}")
        return l, f

    def Search(self, k):
        k = k.lower()
        r = []
        for b in self.catalog.values():
            if k in b.title.lower() or k in b.author.lower():
                r.append(b)
        return r


def ReadDate(p):
    s = input(f"{p} (YYYY-MM-DD, blank = today) : ").strip()
    if s == "":
        return date.today()
    return date.fromisoformat(s)


# ---------------- sample data ----------------
L = Library("City Central Library")

for i, t, a in [
    ("9781593279288", "Python Crash Course", "Eric Matthes"),
    ("9780134685991", "Effective Java", "Joshua Bloch"),
    ("9780132350884", "Clean Code", "Robert C. Martin"),
    ("9781449355739", "Learning Python", "Mark Lutz"),
    ("9780262033848", "Introduction to Algorithms", "Thomas H. Cormen"),
]:
    L.AddBook(Book(i, t, a))

L.AddMember(Member("M01", "Keshav"))
L.AddMember(Member("M02", "Riya"))

# ---------------- menu ----------------
while True:
    print()
    print("=" * 55)
    print(f"{L.name.upper():^55}")
    print("=" * 55)
    print("  1. Show catalog          2. Search by title/author")
    print("  3. Issue book            4. Return book")
    print("  5. Show members          6. Set default loan days")
    print("  7. Transaction log       0. Exit")
    print("-" * 55)
    c = input("Choice: ").strip()
    print()

    try:
        if c == "0":
            print("Goodbye!")
            break

        elif c == "1":
            for b in L.catalog.values():
                print(b)

        elif c == "2":
            r = L.Search(input("Search text: "))
            if len(r) == 0:
                print("  No matching books.")
            for b in r:
                print(b)

        elif c == "3":
            m = input("Member ID : ").strip()
            i = input("ISBN      : ").strip()
            u = L.Issue(m, i, ReadDate("Issue date"))
            print(f"  Issued. Due date: {u}")

        elif c == "4":
            m = input("Member ID : ").strip()
            i = input("ISBN      : ").strip()
            l, f = L.ReturnBook(m, i, ReadDate("Return date"))
            if l > 0:
                print(f"  Returned {l} days late. Fine: Rs.{f:.2f}")
            else:
                print("  Returned on time. No fine.")

        elif c == "5":
            for m in L.members.values():
                print(m)

        elif c == "6":
            Library.SetLoanDays(int(input("New default loan days: ")))
            print(f"  Default loan period is now {Library.loanDays} days.")

        elif c == "7":
            for e in L.log:
                print("  " + e)

        else:
            print("  Invalid choice.")

    except (ValueError, LookupError, RuntimeError) as x:
        print(f"  Error: {x}")
