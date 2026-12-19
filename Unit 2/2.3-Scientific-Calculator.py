# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 2  (Python Collections, Modules & Functions)
#  Question    : 2.3  Fault-Tolerant Scientific Calculator & Logger
# ==============================================================

import math


class NegativeSqrtError(Exception):
    # custom exception: square root of a negative number
    pass


h = []                    # in-memory history of valid calculations
s = {"ok": 0, "fail": 0}  # audit counters


def Add(a, b):
    return a + b


def Sub(a, b):
    return a - b


def Mul(a, b):
    return a * b


def Div(a, b):
    return a / b             # may raise ZeroDivisionError


def Power(a, b):
    return math.pow(a, b)    # may raise OverflowError


def Sqrt(a):
    if a < 0:
        raise NegativeSqrtError(f"Cannot take square root of negative number {a}")
    return math.sqrt(a)


def Log(a, b):
    if a <= 0 or b <= 0 or b == 1:
        raise ValueError("log needs a positive number and a positive base other than 1")
    return math.log(a, b)


def Trig(f, a):
    r = math.radians(a)
    if f == "sin":
        return math.sin(r)
    elif f == "cos":
        return math.cos(r)
    else:
        if math.isclose(math.cos(r), 0, abs_tol=1e-12):
            raise ValueError(f"tan is undefined at {a} degrees")
        return math.tan(r)


def Num(p):
    return float(input(p))   # may raise ValueError on bad input


def ShowHistory():
    if len(h) == 0:
        print("  No calculations yet.")
    for i in range(len(h)):
        print(f"  {i + 1}. {h[i]}")


while True:
    print()
    print("=" * 50)
    print("            SCIENTIFIC CALCULATOR")
    print("=" * 50)
    print("   1. Add         2. Subtract     3. Multiply")
    print("   4. Divide      5. Power        6. Square root")
    print("   7. Logarithm   8. sin          9. cos")
    print("  10. tan        11. Show history  0. Exit")
    print("-" * 50)
    c = input("Choice: ").strip()
    print()

    if c == "0":
        print("Final history:")
        ShowHistory()
        print("Goodbye!")
        break

    if c == "11":
        ShowHistory()
        continue

    e = ""
    try:
        if c in ("1", "2", "3", "4", "5"):
            a = Num("First number  : ")
            b = Num("Second number : ")
            if c == "1":
                r = Add(a, b)
                e = f"{a} + {b} = {r}"
            elif c == "2":
                r = Sub(a, b)
                e = f"{a} - {b} = {r}"
            elif c == "3":
                r = Mul(a, b)
                e = f"{a} * {b} = {r}"
            elif c == "4":
                r = Div(a, b)
                e = f"{a} / {b} = {r}"
            else:
                r = Power(a, b)
                e = f"{a} ^ {b} = {r}"

        elif c == "6":
            a = Num("Number: ")
            r = Sqrt(a)
            e = f"sqrt({a}) = {r}"

        elif c == "7":
            a = Num("Number         : ")
            b = Num("Base (e.g. 10) : ")
            r = Log(a, b)
            e = f"log base {b} of {a} = {r:.6f}"

        elif c in ("8", "9", "10"):
            f = {"8": "sin", "9": "cos", "10": "tan"}[c]
            a = Num("Angle in degrees: ")
            r = Trig(f, a)
            e = f"{f}({a} deg) = {r:.6f}"

        else:
            raise ValueError("invalid menu choice")

    except ZeroDivisionError:
        s["fail"] = s["fail"] + 1
        print("  Error: division by zero is not allowed.")

    except OverflowError:
        s["fail"] = s["fail"] + 1
        print("  Error: result is too large (overflow).")

    except NegativeSqrtError as x:
        s["fail"] = s["fail"] + 1
        print(f"  Error: {x}")

    except ValueError as x:
        s["fail"] = s["fail"] + 1
        print(f"  Error: invalid value -> {x}")

    else:
        # runs only when no exception occurred
        s["ok"] = s["ok"] + 1
        h.append(e)
        print(f"  Result: {e}")

    finally:
        # always runs: audit status
        print(f"  [AUDIT] successful = {s['ok']}  |  failed = {s['fail']}  |  history size = {len(h)}")
