"""Encapsulation: python3 example.py"""


class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner              # public
        self._transactions = []         # protected (convention)
        self.__balance = balance        # "private" -> _BankAccount__balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount positive hona chahiye")
        self.__balance += amount
        self._transactions.append(("deposit", amount))

    def withdraw(self, amount):
        if amount > self.__balance:
            raise ValueError("Balance kam hai")
        self.__balance -= amount
        self._transactions.append(("withdraw", amount))

    def get_balance(self):              # controlled read access
        return self.__balance


acc = BankAccount("Ravi", 1000)
acc.deposit(500)
acc.withdraw(200)
print("Balance:", acc.get_balance())          # 1300

try:
    acc.withdraw(10_000)
except ValueError as e:
    print("Rok diya:", e)

try:
    print(acc.__balance)                      # AttributeError
except AttributeError:
    print("acc.__balance bahar se nahi milta (name mangling)")

print("Par mangled naam se mil jaata hai:", acc._BankAccount__balance)
print("Object ke andar asli naam:", list(vars(acc)))

# Name mangling ka asli kaam: subclass ke saath naam ka takraav rokna
class SavingsAccount(BankAccount):
    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)
        self.__balance = "subclass ka alag variable"   # _SavingsAccount__balance

s = SavingsAccount("Neha", 100)
print("Parent ka balance safe:", s.get_balance())      # 100, overwrite nahi hua
