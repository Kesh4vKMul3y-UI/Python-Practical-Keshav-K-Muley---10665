# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 1  (Python Fundamentals, Strings & Tuples)
#  Question    : 1.1  Menu-Driven Number Theory & Pattern Suite
# ==============================================================


def ReadInt(p):
    # keep asking until a valid whole number is typed (explicit type casting)
    while True:
        s = input(p)
        try:
            n = int(s)
            return n
        except ValueError:
            print("  Invalid input. Please enter a whole number.")


def PrimeFactors(n):
    f = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            f.append(d)
            n = n // d
        d = d + 1
    if n > 1:
        f.append(n)
    return f


def IsPrime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def IsArmstrong(n):
    s = str(n)
    k = len(s)
    t = 0
    for c in s:
        t = t + int(c) ** k
    return t == n


def IsPalindrome(n):
    s = str(n)
    return s == s[::-1]


def Gcd(a, b):
    # Euclid's method using the modulus operator
    while b != 0:
        a, b = b, a % b
    return a


def Pyramid(r):
    # nested loops: outer loop = rows, inner loops = spaces and numbers
    for i in range(1, r + 1):
        print("  " * (r - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        for j in range(i - 1, 0, -1):
            print(j, end=" ")
        print()


while True:
    print()
    print("=" * 45)
    print("       NUMBER THEORY & PATTERN SUITE")
    print("=" * 45)
    print("  1. Prime factors & prime check")
    print("  2. Armstrong & palindrome check")
    print("  3. GCD & LCM")
    print("  4. Numeric pyramid pattern")
    print("  5. Perfect number check (coming soon)")
    print("  0. Exit")
    print("-" * 45)
    c = ReadInt("Enter your choice: ")
    print()

    if c == 0:
        print("Exiting. Goodbye!")
        break

    elif c == 1:
        n = ReadInt("Enter a number (>= 2): ")
        if n < 2:
            print("  Number must be 2 or more.")
            continue
        print(f"  Prime factors of {n} : {PrimeFactors(n)}")
        if IsPrime(n):
            print(f"  {n} is a PRIME number.")
        else:
            print(f"  {n} is NOT a prime number.")

    elif c == 2:
        n = ReadInt("Enter a positive number: ")
        if n < 0:
            print("  Number must be positive.")
            continue
        print(f"  Armstrong number  : {IsArmstrong(n)}")
        print(f"  Palindrome number : {IsPalindrome(n)}")

    elif c == 3:
        a = ReadInt("Enter first number  : ")
        b = ReadInt("Enter second number : ")
        if a <= 0 or b <= 0:
            print("  Both numbers must be greater than 0.")
            continue
        g = Gcd(a, b)
        l = (a * b) // g
        print(f"  GCD of {a} and {b} = {g}")
        print(f"  LCM of {a} and {b} = {l}")

    elif c == 4:
        r = ReadInt("Enter number of rows (1-9): ")
        if r < 1 or r > 9:
            print("  Rows must be between 1 and 9.")
            continue
        print()
        Pyramid(r)

    elif c == 5:
        pass  # placeholder for a future option
        print("  This option will be added in a future version.")

    else:
        print("  Invalid choice. Please choose 0 to 5.")
        continue
