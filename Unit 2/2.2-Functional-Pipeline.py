# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 2  (Python Collections, Modules & Functions)
#  Question    : 2.2  Functional Data Pipeline & Recursive Toolkit
# ==============================================================

z = 0  # GLOBAL counter of total operations executed


def Count():
    global z            # change the global variable from inside a function
    z = z + 1


# ---------------- (a) recursive functions ----------------

def Fib(n):
    if n <= 1:
        return n
    return Fib(n - 1) + Fib(n - 2)


def Fact(n):
    if n <= 1:
        return 1
    return n * Fact(n - 1)


def ListSum(l):
    if len(l) == 0:
        return 0
    return l[0] + ListSum(l[1:])


def BinarySearch(l, k, a, b):
    if a > b:
        return -1
    m = (a + b) // 2
    if l[m] == k:
        return m
    elif l[m] < k:
        return BinarySearch(l, k, m + 1, b)
    else:
        return BinarySearch(l, k, a, m - 1)


# ---------------- (b) default args, keyword args, scope ----------------

def Greet(n, m="Welcome to the toolkit"):
    # m is a DEFAULT argument
    Count()
    print(f"  {m}, {n}!")


def Price(a, t=18, d=0):
    # a = amount, t = tax %, d = discount %
    # called with KEYWORD arguments, e.g. price(a=1000, d=10, t=5)
    Count()
    p = a - a * d / 100
    p = p + p * t / 100
    return round(p, 2)


def ScopeDemo():
    z = "local value"   # LOCAL variable, hides the global z inside this function
    print(f"  Inside function,  local z  = {z}")
    print(f"  Inside function,  global z = {globals()['z']}")


# ---------------- (c) lambda / filter / map pipeline ----------------

def Pipeline(l, d):
    Count()
    p = list(filter(lambda x: x >= 0, l))                  # remove negatives
    e = list(filter(lambda x: x % 2 == 0, p))              # keep evens
    s = list(map(lambda x: x * x, e))                      # square the evens
    q = list(map(lambda x: round(x - x * d / 100, 2), p))  # apply discount
    print(f"  {'Original list':<22}: {l}")
    print(f"  {'Negatives removed':<22}: {p}")
    print(f"  {'Even numbers':<22}: {e}")
    print(f"  {'Squares of evens':<22}: {s}")
    print(f"  {'After ' + str(d) + '% discount':<22}: {q}")


def ReadList(p):
    while True:
        try:
            s = input(p)
            return [int(x) for x in s.replace(",", " ").split()]
        except ValueError:
            print("  Enter whole numbers separated by spaces.")


def ReadInt(p):
    while True:
        try:
            return int(input(p))
        except ValueError:
            print("  Invalid input. Enter a whole number.")


while True:
    print()
    print("=" * 45)
    print("     FUNCTIONAL & RECURSIVE TOOLKIT")
    print("=" * 45)
    print("  1. Fibonacci series (recursive)")
    print("  2. Factorial (recursive)")
    print("  3. Recursive list sum")
    print("  4. Recursive binary search")
    print("  5. Default & keyword arguments demo")
    print("  6. Local vs global scope demo")
    print("  7. Lambda / filter / map data pipeline")
    print("  0. Exit")
    print("-" * 45)
    c = ReadInt("Enter choice: ")
    print()

    if c == 0:
        print(f"Total operations executed: {z}")
        print("Goodbye!")
        break

    elif c == 1:
        n = ReadInt("How many terms (1-25)? ")
        if n < 1 or n > 25:
            print("  Choose between 1 and 25.")
            continue
        Count()
        print(f"  Fibonacci: {[Fib(i) for i in range(n)]}")

    elif c == 2:
        n = ReadInt("Enter n (0-20): ")
        if n < 0 or n > 20:
            print("  Choose between 0 and 20.")
            continue
        Count()
        print(f"  {n}! = {Fact(n)}")

    elif c == 3:
        l = ReadList("Enter numbers: ")
        Count()
        print(f"  Sum = {ListSum(l)}")

    elif c == 4:
        l = sorted(ReadList("Enter numbers: "))
        k = ReadInt("Number to search: ")
        Count()
        i = BinarySearch(l, k, 0, len(l) - 1)
        print(f"  Sorted list: {l}")
        if i == -1:
            print(f"  {k} not found.")
        else:
            print(f"  {k} found at index {i}")

    elif c == 5:
        Greet("Student")                          # default argument used
        Greet("Keshav", m="Good morning")         # keyword argument
        print(f"  Price (defaults)     : {Price(1000)}")
        print(f"  Price (keyword args) : {Price(a=1000, d=10, t=5)}")

    elif c == 6:
        Count()
        ScopeDemo()
        print(f"  Outside function, global z = {z}")

    elif c == 7:
        l = ReadList("Enter numbers (negatives allowed): ")
        d = ReadInt("Discount % to apply: ")
        print()
        Pipeline(l, d)

    else:
        print("  Invalid choice.")

    print(f"\nOperations executed so far: {z}")
