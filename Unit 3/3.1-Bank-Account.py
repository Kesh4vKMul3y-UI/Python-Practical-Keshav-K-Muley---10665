# ==============================================================
#  Name        : Keshav K Muley
#  Roll Number : 10665
#  Unit        : 3  (Object-Oriented Programming in Python)
#  Question    : 3.1  Multi-Account Banking Application
# ==============================================================

from datetime import datetime


class BankAccount:

    totalAccounts = 0      # class variable: number of accounts opened
    interestRate = 4.0     # class variable: interest % per year

    def __init__(self, n, m, b=0.0, o=0.0):
        self._accNo = n              # protected account number
        self.name = m
        self.__balance = float(b)    # private balance
        self.overdraft = float(o)
        self.history = []
        BankAccount.totalAccounts = BankAccount.totalAccounts + 1
        self.Record("OPEN", b)

    def Record(self, t, a):
        d = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{d} | {t:<12} | {a:>10.2f} | Bal: {self.__balance:.2f}")

    def GetBalance(self):
        return self.__balance

    def GetAccNo(self):
        return self._accNo

    def deposit(self, a, t="DEPOSIT"):
        if a <= 0:
            print("  Deposit amount must be positive.")
            return False
        self.__balance = self.__balance + a
        self.Record(t, a)
        return True

    def withdraw(self, a, t="WITHDRAW"):
        if a <= 0:
            print("  Withdrawal amount must be positive.")
            return False
        if self.__balance - a < -self.overdraft:
            print(f"  Denied: overdraft limit of {self.overdraft:.2f} would be crossed.")
            return False
        self.__balance = self.__balance - a
        self.Record(t, a)
        return True

    def transfer(self, o, a):
        if o is self:
            print("  Cannot transfer to the same account.")
            return False
        if self.withdraw(a, "TRANSFER OUT"):
            o.deposit(a, "TRANSFER IN")
            return True
        return False

    @classmethod
    def SetInterestRate(cls, r):
        if r < 0:
            print("  Interest rate cannot be negative.")
            return
        cls.interestRate = r

    @staticmethod
    def ValidateAccNo(n):
        # a valid account number has exactly 8 digits
        return n.isdigit() and len(n) == 8

    def Show(self):
        print(f"  A/C {self._accNo} | {self.name:<12} | Balance: {self.__balance:>10.2f} | Overdraft: {self.overdraft:.2f}")


def ReadAmount(p):
    while True:
        try:
            return float(input(p))
        except ValueError:
            print("  Invalid amount. Enter a number.")


def Find(d, p):
    n = input(p).strip()
    if n not in d:
        print("  Account not found.")
        return None
    return d[n]


d = {}   # account number -> BankAccount object

while True:
    print()
    print("=" * 55)
    print("                  BANK MENU")
    print("=" * 55)
    print("  1. Open account         2. Deposit")
    print("  3. Withdraw             4. Transfer")
    print("  5. Show account         6. Transaction history")
    print("  7. List all accounts    8. Set interest rate")
    print("  0. Exit")
    print("-" * 55)
    c = input("Choice: ").strip()
    print()

    if c == "0":
        print(f"Total accounts opened: {BankAccount.totalAccounts}")
        print("Goodbye!")
        break

    elif c == "1":
        n = input("New 8-digit account number : ").strip()
        if not BankAccount.ValidateAccNo(n):
            print("  Invalid account number. It must be exactly 8 digits.")
            continue
        if n in d:
            print("  Account number already exists.")
            continue
        m = input("Holder name                : ").strip()
        b = ReadAmount("Opening balance            : ")
        if b < 0:
            print("  Opening balance cannot be negative.")
            continue
        o = ReadAmount("Overdraft limit            : ")
        if o < 0:
            print("  Overdraft limit cannot be negative.")
            continue
        d[n] = BankAccount(n, m, b, o)
        print("  Account opened successfully.")

    elif c == "2":
        a = Find(d, "Account number : ")
        if a:
            if a.deposit(ReadAmount("Amount         : ")):
                print(f"  Deposited. New balance: {a.GetBalance():.2f}")

    elif c == "3":
        a = Find(d, "Account number : ")
        if a:
            if a.withdraw(ReadAmount("Amount         : ")):
                print(f"  Withdrawn. New balance: {a.GetBalance():.2f}")

    elif c == "4":
        a = Find(d, "From account : ")
        if a:
            b = Find(d, "To account   : ")
            if b:
                if a.transfer(b, ReadAmount("Amount       : ")):
                    print("  Transfer successful.")
                    a.Show()
                    b.Show()

    elif c == "5":
        a = Find(d, "Account number : ")
        if a:
            a.Show()

    elif c == "6":
        a = Find(d, "Account number : ")
        if a:
            print(f"  History of {a.GetAccNo()}:")
            for e in a.history:
                print("    " + e)

    elif c == "7":
        if len(d) == 0:
            print("  No accounts yet.")
        for a in d.values():
            a.Show()
        print(f"  Total accounts: {BankAccount.totalAccounts}  |  Interest rate: {BankAccount.interestRate}%")

    elif c == "8":
        BankAccount.SetInterestRate(ReadAmount("New interest rate % : "))
        print(f"  Interest rate is now {BankAccount.interestRate}%")

    else:
        print("  Invalid choice.")
