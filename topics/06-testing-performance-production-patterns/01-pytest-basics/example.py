"""Testing basics: python3 example.py
Ye file test nahi hai; ye dikhati hai ki 'testable code' kaisa dikhta hai aur kaunse cases sochne chahiye.
"""

# Code under test: pure function = test karna sabse aasaan
def apply_discount(price: float, percent: float) -> float:
    if price < 0:
        raise ValueError("price negative nahi ho sakta")
    if not 0 <= percent <= 100:
        raise ValueError("percent 0-100 ke beech")
    return round(price * (1 - percent / 100), 2)


# Kaunse cases test karne chahiye (happy, edge, error)
cases = [
    ("happy path", (100, 10)),
    ("zero discount (boundary)", (100, 0)),
    ("full discount (boundary)", (100, 100)),
    ("zero price (edge)", (0, 50)),
    ("float rounding", (19.99, 15)),
    ("negative price (error)", (-1, 10)),
    ("percent > 100 (error)", (100, 150)),
]

print("Case                       -> result")
for name, args in cases:
    try:
        result = apply_discount(*args)
    except ValueError as e:
        result = f"ValueError: {e}"
    print(f"{name:<26} -> {result}")


# Hard-to-test vs easy-to-test
import datetime

def greeting_hard() -> str:                      # time andar se leta hai -> test mushkil
    return "Good morning" if datetime.datetime.now().hour < 12 else "Good evening"

def greeting_easy(now: datetime.datetime) -> str:  # dependency bahar se -> test aasaan
    return "Good morning" if now.hour < 12 else "Good evening"

print("\nTestable design:", greeting_easy(datetime.datetime(2026, 1, 1, 9)), "|",
      greeting_easy(datetime.datetime(2026, 1, 1, 20)))
print("(greeting_hard ko test karne ke liye time mock karna padega -> 03-mocking dekho)")
