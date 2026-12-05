# 07. Clean Architecture

## Ek line mein
**Business logic ko beech mein rakho, framework/DB/UI ko bahar.** Bahar ki cheezein badlein (Django → FastAPI, MySQL → Postgres) to core logic ko pata bhi na chale.

## Layers (andar se bahar)
```
 ┌───────────────────────────────────────────────┐
 │  Frameworks & Drivers: FastAPI, SQLAlchemy,   │
 │  Redis, Kafka, external APIs                  │
 │   ┌───────────────────────────────────────┐   │
 │   │  Adapters: controllers/routes,        │   │
 │   │  repository implementations, DTOs     │   │
 │   │   ┌───────────────────────────────┐   │   │
 │   │   │  Use cases / Services:        │   │   │
 │   │   │  PlaceOrder, RegisterUser     │   │   │
 │   │   │   ┌───────────────────────┐   │   │   │
 │   │   │   │  Domain: entities,    │   │   │   │
 │   │   │   │  business rules       │   │   │   │
 │   │   │   └───────────────────────┘   │   │   │
 │   │   └───────────────────────────────┘   │   │
 │   └───────────────────────────────────────┘   │
 └───────────────────────────────────────────────┘
```
**Dependency rule:** imports sirf **andar ki taraf**. Domain kuch import nahi karta (na FastAPI, na SQLAlchemy).

## Ports & Adapters (Hexagonal)
- **Port** = interface jo use case ko chahiye (`OrderRepository` Protocol, `PaymentGateway` Protocol)
- **Adapter** = us interface ka asli implementation (`SqlOrderRepository`, `RazorpayGateway`) ya test fake (`InMemoryOrderRepository`)
- Wiring (kaunsa adapter lagega) **composition root** mein (`main.py` / FastAPI `Depends`)

## Typical folder structure
```
app/
  domain/        entities.py, exceptions.py      (pure Python)
  services/      place_order.py                  (use cases)
  ports/         repositories.py (Protocols)
  adapters/      sql_repo.py, razorpay.py, api/routes.py
  main.py        wiring
```

## Fayde
- Business logic **bina DB/HTTP ke test** (fast unit tests)
- Framework/DB badalna aasaan
- Naye developer ko pata hai kya kahan hai

## Kab overkill?
Chhota CRUD app / script: seedha FastAPI + ORM theek. Jaise-jaise business rules badhen, layers lao.

## Interview sawaal
1. **Clean architecture kya hai?** Layers + dependency rule (andar ki taraf).
2. **Repository pattern kyun?** Data access ko business logic se alag; DB swap/test fake aasaan.
3. **Domain model mein ORM model use karein?** Purist: nahi (alag rakho, mapping karo). Pragmatic: chhote apps mein chalta hai.

## Yaad rakh
> Business rules = raja, beech mein. DB aur framework = naukar, bahar. Naukar raja ko jaante hain, raja naukaron ko nahi.
