"""Clean architecture mini app (ek file mein layers): python3 example.py"""

from dataclasses import dataclass, field
from typing import Protocol
import itertools


# ===== DOMAIN (pure Python, koi import nahi framework ka) =====
class DomainError(Exception):
    pass

class OutOfStock(DomainError):
    pass

@dataclass
class Product:
    sku: str
    price: float
    stock: int

    def reserve(self, qty: int) -> None:          # business rule entity ke andar
        if qty <= 0:
            raise DomainError("qty positive honi chahiye")
        if qty > self.stock:
            raise OutOfStock(f"{self.sku}: sirf {self.stock} bache hain")
        self.stock -= qty

@dataclass
class Order:
    id: int
    sku: str
    qty: int
    total: float
    status: str = "PLACED"


# ===== PORTS (interfaces jo use case ko chahiye) =====
class ProductRepository(Protocol):
    def get(self, sku: str) -> Product | None: ...
    def save(self, product: Product) -> None: ...

class OrderRepository(Protocol):
    def add(self, order: Order) -> Order: ...

class PaymentGateway(Protocol):
    def charge(self, amount: float) -> bool: ...

class Notifier(Protocol):
    def notify(self, msg: str) -> None: ...


# ===== USE CASE (application service) =====
@dataclass
class PlaceOrder:
    products: ProductRepository
    orders: OrderRepository
    payments: PaymentGateway
    notifier: Notifier
    _ids: itertools.count = field(default_factory=lambda: itertools.count(1))

    def execute(self, sku: str, qty: int) -> Order:
        product = self.products.get(sku)
        if product is None:
            raise DomainError(f"product {sku} nahi mila")
        product.reserve(qty)
        total = round(product.price * qty, 2)
        if not self.payments.charge(total):
            raise DomainError("payment failed")
        self.products.save(product)
        order = self.orders.add(Order(next(self._ids), sku, qty, total))
        self.notifier.notify(f"Order #{order.id} placed: {qty} x {sku} = ₹{total}")
        return order


# ===== ADAPTERS (asli ya fake implementations) =====
class InMemoryProductRepo:
    def __init__(self, items: list[Product]) -> None:
        self._items = {p.sku: p for p in items}
    def get(self, sku: str) -> Product | None:
        return self._items.get(sku)
    def save(self, product: Product) -> None:
        self._items[product.sku] = product

class InMemoryOrderRepo:
    def __init__(self) -> None:
        self.orders: list[Order] = []
    def add(self, order: Order) -> Order:
        self.orders.append(order)
        return order

class FakePayments:
    def charge(self, amount: float) -> bool:
        return amount < 50_000                     # bada amount decline

class ConsoleNotifier:
    def notify(self, msg: str) -> None:
        print("   [notify]", msg)


# ===== "API" layer (FastAPI route jaisa) =====
def place_order_endpoint(use_case: PlaceOrder, body: dict) -> tuple[int, dict]:
    try:
        order = use_case.execute(body["sku"], int(body["qty"]))
        return 201, {"id": order.id, "total": order.total}
    except OutOfStock as e:
        return 409, {"error": str(e)}
    except DomainError as e:
        return 400, {"error": str(e)}


# ===== COMPOSITION ROOT (wiring) =====
if __name__ == "__main__":
    use_case = PlaceOrder(
        products=InMemoryProductRepo([Product("PEN", 10.0, 5), Product("LAPTOP", 60_000, 2)]),
        orders=InMemoryOrderRepo(),
        payments=FakePayments(),
        notifier=ConsoleNotifier(),
    )
    for body in ({"sku": "PEN", "qty": 3}, {"sku": "PEN", "qty": 5},
                 {"sku": "LAPTOP", "qty": 1}, {"sku": "BOOK", "qty": 1}):
        print(body, "->", place_order_endpoint(use_case, body))
