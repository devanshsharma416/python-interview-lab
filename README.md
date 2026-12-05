# Python Interview Lab

Python interviews ke liye: concepts (advanced + OOP), most-asked coding questions, aur 30 minute ka revision.

## Kal interview hai? Ye kar

| Time | Kya padhna |
|---|---|
| **30 min** | [REVISION_30MIN.md](REVISION_30MIN.md), poora, upar se neeche |
| **+20 min** | [tricky-outputs.md](tricky-outputs.md): "output kya aayega?" wale sawaal |
| **+1 ghanta** | [interview-qa.md](interview-qa.md) mein khud ko test kar, phir 5-6 coding problems dobara bina dekhe |

## Folder structure

```
python-interview-lab/
├── REVISION_30MIN.md     # ek file, sab kuch. Interview se pehle yahi.
├── interview-qa.md       # 60+ concept sawaal, jawab chhupe hue (self-test)
├── tricky-outputs.md     # "output predict karo" wale sawaal
├── topics/               # Har topic ek RUNNABLE notes file
│   ├── 01_data_types_mutability.py
│   ├── ...
│   └── 11_modern_python.py
├── coding/
│   ├── PROBLEMS.md       # Saare coding problems ki list + progress tracker
│   ├── solutions/        # Solutions + tests + complexity
│   └── practice/         # Same problems, khaali functions: TU yahan likhega
├── tools/make_practice.py  # solutions se practice stubs banata hai
└── run.py                # tests chalata hai
```

## Topics ko "runnable notes" kyun banaya?

Har `topics/*.py` file mein explanation comments mein hai aur har claim ke saath ek `assert` hai.
File chalao: agar sab assert pass, to notes sahi hain. Koi line badal ke dekho kya tootta hai: yahi asli learning hai.

```bash
python3 topics/07_oop_advanced.py
```

## Coding practice ka tareeka

1. [coding/PROBLEMS.md](coding/PROBLEMS.md) se problem chuno
2. `coding/practice/` wali file mein function likho (25 min timer, bol ke solve karo)
3. Tests chalao:

```bash
python3 run.py practice            # saari practice files
python3 run.py practice 05         # sirf 05_ wali file
python3 run.py solutions           # reference solutions (sab pass hone chahiye)
python3 run.py topics              # saare topic notes
python3 run.py tricky              # tricky-outputs.md ke jawab verify
python3 run.py all                 # sab kuch ek saath
```

4. Atke to `coding/solutions/` dekho, samjho, **2 din baad bina dekhe dobara likho**
5. PROBLEMS.md mein tick karo aur galti note karo

Practice files reset karni hon (solutions se dobara banana):

```bash
python3 tools/make_practice.py --force
```

## Progress tracker

| # | Topic | Padha | Khud explain kar sakta hoon |
|---|---|---|---|
| 01 | Data types, mutability, copy | ⬜ | ⬜ |
| 02 | Built-in data structures + complexity | ⬜ | ⬜ |
| 03 | collections, heapq, bisect | ⬜ | ⬜ |
| 04 | Functions, closures, decorators | ⬜ | ⬜ |
| 05 | Iterators, generators, itertools | ⬜ | ⬜ |
| 06 | OOP basics: 4 pillars | ⬜ | ⬜ |
| 07 | OOP advanced: dunders, MRO, dataclass, slots | ⬜ | ⬜ |
| 08 | Context managers, exceptions | ⬜ | ⬜ |
| 09 | Concurrency: GIL, threads, processes, asyncio | ⬜ | ⬜ |
| 10 | Memory & internals | ⬜ | ⬜ |
| 11 | Modern Python: typing, match, walrus | ⬜ | ⬜ |

## 2 hafte ka plan

- **Roz:** 1 topic file (padho + chalao + kuch badal ke dekho) + 3 coding problems
- **Har 3rd din:** pichle problems bina dekhe dobara
- **Weekend:** interview-qa.md se self-test + tricky-outputs.md

Python 3.11+ chahiye (3.12+ best). Koi package install nahi karna.
