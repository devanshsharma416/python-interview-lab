"""Design patterns (Pythonic): python3 example.py"""

from abc import ABC, abstractmethod
from collections import defaultdict
from collections.abc import Callable
from dataclasses import dataclass


# 1. Factory (registry)
class Notifier(ABC):
    @abstractmethod
    def send(self, msg: str) -> str: ...

class EmailNotifier(Notifier):
    def send(self, msg: str) -> str: return f"EMAIL: {msg}"

class SmsNotifier(Notifier):
    def send(self, msg: str) -> str: return f"SMS: {msg}"

NOTIFIERS: dict[str, type[Notifier]] = {"email": EmailNotifier, "sms": SmsNotifier}

def notifier_factory(kind: str) -> Notifier:
    try:
        return NOTIFIERS[kind]()
    except KeyError:
        raise ValueError(f"unknown notifier {kind!r}") from None

print("1. Factory:", notifier_factory("sms").send("OTP 1234"))


# 2. Strategy (functions as strategies)
def standard_shipping(weight: float) -> float: return 40 + 10 * weight
def express_shipping(weight: float) -> float: return 100 + 20 * weight
def free_shipping(weight: float) -> float: return 0.0

@dataclass
class Cart:
    weight: float
    shipping: Callable[[float], float] = standard_shipping

    def shipping_cost(self) -> float:
        return self.shipping(self.weight)

print("2. Strategy:", [Cart(2, s).shipping_cost() for s in (standard_shipping, express_shipping, free_shipping)])


# 3. Observer (event bus)
class EventBus:
    def __init__(self) -> None:
        self._subs: dict[str, list[Callable[[dict], None]]] = defaultdict(list)

    def subscribe(self, event: str, handler: Callable[[dict], None]) -> None:
        self._subs[event].append(handler)

    def publish(self, event: str, data: dict) -> None:
        for handler in self._subs[event]:
            handler(data)

bus = EventBus()
bus.subscribe("order_placed", lambda d: print(f"   email bheja order #{d['id']}"))
bus.subscribe("order_placed", lambda d: print(f"   inventory update {d['sku']}"))
bus.subscribe("order_placed", lambda d: print(f"   analytics event ₹{d['amount']}"))
print("3. Observer:")
bus.publish("order_placed", {"id": 42, "sku": "PEN", "amount": 30})


# 4. Adapter (third-party ka alag interface)
class LegacyPaymentSDK:                          # badal nahi sakte
    def make_txn(self, paise: int, currency_code: str) -> dict:
        return {"ok": True, "paise": paise, "cur": currency_code}

class PaymentAdapter:                            # hamara interface: pay(rupees)
    def __init__(self, sdk: LegacyPaymentSDK) -> None:
        self.sdk = sdk
    def pay(self, rupees: float) -> bool:
        return self.sdk.make_txn(int(rupees * 100), "INR")["ok"]

print("4. Adapter:", PaymentAdapter(LegacyPaymentSDK()).pay(99.5))


# 5. Template Method
class DataExporter(ABC):
    def export(self, rows: list[dict]) -> str:          # steps fixed
        return self.header(rows) + "\n" + "\n".join(self.row(r) for r in rows)
    @abstractmethod
    def header(self, rows: list[dict]) -> str: ...
    @abstractmethod
    def row(self, r: dict) -> str: ...

class CsvExporter(DataExporter):
    def header(self, rows): return ",".join(rows[0])
    def row(self, r): return ",".join(map(str, r.values()))

print("5. Template:\n" + CsvExporter().export([{"id": 1, "name": "a"}, {"id": 2, "name": "b"}]))


# 6. Chain of Responsibility (middleware)
Handler = Callable[[dict], dict]

def auth_middleware(next_h: Handler) -> Handler:
    def h(req: dict) -> dict:
        if not req.get("token"):
            return {"status": 401}
        return next_h(req)
    return h

def logging_middleware(next_h: Handler) -> Handler:
    def h(req: dict) -> dict:
        resp = next_h(req)
        print(f"   {req['path']} -> {resp['status']}")
        return resp
    return h

def view(req: dict) -> dict:
    return {"status": 200, "body": "dashboard"}

app = logging_middleware(auth_middleware(view))
print("6. Chain:")
app({"path": "/dash", "token": "abc"}); app({"path": "/dash"})


# 7. Command (undo support)
@dataclass
class TextEditor:
    text: str = ""

@dataclass
class AppendCommand:
    editor: TextEditor
    value: str
    def execute(self) -> None: self.editor.text += self.value
    def undo(self) -> None: self.editor.text = self.editor.text[: -len(self.value)]

ed, history = TextEditor(), []
for word in ("Hello", " World"):
    cmd = AppendCommand(ed, word); cmd.execute(); history.append(cmd)
history.pop().undo()
print("7. Command (undo ke baad):", repr(ed.text))


# 8. Singleton (module-level) + Facade idea
class _Settings:
    def __init__(self) -> None:
        self.debug = False
settings = _Settings()                          # import karo, har jagah yahi object
print("8. Singleton via module object:", settings is settings, settings.debug)
