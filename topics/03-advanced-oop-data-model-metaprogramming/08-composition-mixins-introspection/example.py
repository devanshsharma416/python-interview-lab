"""Composition, mixins, introspection: python3 example.py"""

import inspect
import json
from datetime import datetime


# 1. Composition: Notifier "has-a" sender, runtime pe badal sakte hain
class EmailSender:
    def send(self, to, msg):
        return f"EMAIL to {to}: {msg}"

class SmsSender:
    def send(self, to, msg):
        return f"SMS to {to}: {msg[:20]}"

class FakeSender:                                  # testing ke liye
    def __init__(self):
        self.sent = []
    def send(self, to, msg):
        self.sent.append((to, msg))
        return "fake"

class Notifier:
    def __init__(self, sender):
        self.sender = sender                       # dependency andar se nahi, bahar se

    def order_shipped(self, user):
        return self.sender.send(user, "Your order has shipped!")

print("1.", Notifier(EmailSender()).order_shipped("ravi@x.com"))
print("  ", Notifier(SmsSender()).order_shipped("98xxxx"))
fake = FakeSender()
Notifier(fake).order_shipped("test")
print("   test mein fake:", fake.sent)


# 2. Mixins
class JsonMixin:
    def to_json(self):
        return json.dumps(vars(self), default=str)

class TimestampMixin:
    def touch(self):
        self.updated_at = datetime(2026, 12, 6, 10, 0)
        return self

class ReprMixin:
    def __repr__(self):
        return f"{type(self).__name__}({vars(self)})"

class User(JsonMixin, TimestampMixin, ReprMixin):
    def __init__(self, name):
        self.name = name

u = User("Ravi").touch()
print("\n2.", u.to_json())
print("  ", u)
print("   MRO:", [c.__name__ for c in User.__mro__])


# 3. Introspection
print("\n3. Introspection:")
print("   public methods:", [m for m in dir(u) if not m.startswith("_")])
print("   vars:", vars(u))
print("   hasattr/getattr:", hasattr(u, "to_json"), getattr(u, "missing", "default"))
method = getattr(u, "to_json")                    # naam se method
print("   naam se call:", method())

def create_user(name: str, age: int = 18, *, admin: bool = False) -> dict:
    return {}

sig = inspect.signature(create_user)
for p in sig.parameters.values():
    print(f"   param {p.name:<6} default={p.default!r:<28} kind={p.kind.name}")
print("   members of Notifier:", [n for n, _ in inspect.getmembers(Notifier, inspect.isfunction)])
