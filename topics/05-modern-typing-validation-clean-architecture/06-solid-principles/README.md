# 06. SOLID Principles

## Ek line mein
SOLID = 5 rules jo code ko **badalne mein aasaan, test karne mein aasaan** banate hain.

| Letter | Principle | Simple matlab | Galti ki nishani |
|---|---|---|---|
| **S** | Single Responsibility | Ek class = ek kaam = badalne ki ek wajah | `UserManager` jo validate bhi kare, DB bhi, email bhi |
| **O** | Open/Closed | Naya feature = **naya code jodo**, purana mat chhedo | Har naye payment type pe `if/elif` badhana |
| **L** | Liskov Substitution | Child ko parent ki jagah lagao to sab waise hi chale | `Square(Rectangle)` jo width set karne pe height bhi badle; child jo `NotImplementedError` phenke |
| **I** | Interface Segregation | Chhote focused interfaces; kisi ko wo method implement na karna pade jo use nahi chahiye | `Worker` interface mein `eat()` jo `Robot` ko bhi implement karna pade |
| **D** | Dependency Inversion | High-level code **abstraction pe** depend kare, concrete class pe nahi; dependency bahar se do | `OrderService` ke andar `self.db = MySQLDatabase()` |

## Practical tips
- **S:** Class ka naam "and" ke bina describe na ho paye to tod do.
- **O:** Strategy pattern / registry / polymorphism use karo.
- **L:** Child pre-conditions strict na kare, post-conditions weak na kare.
- **I:** Python mein chhote `Protocol`s.
- **D:** Constructor mein dependency inject karo (Dependency Injection). Testing mein fake bhejo.

## Interview sawaal
1. **SOLID explain karo with example.** Har letter ka ek "bad vs good" example (example.py).
2. **Dependency Inversion vs Dependency Injection?** DIP = principle (abstraction pe depend), DI = technique (bahar se pass karna).
3. **Liskov violation ka example?** Square-Rectangle, ya `ReadOnlyList(list)` jo `append` pe error de.

## Yaad rakh
> S: ek kaam. O: jodo, todo mat. L: beta baap ki jagah le sake. I: chhote contracts. D: bahar se do.
