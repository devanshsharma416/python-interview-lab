"""Test runner.

    python3 run.py practice          # tera code (coding/practice)
    python3 run.py practice 03       # sirf 03_ wali file
    python3 run.py solutions         # reference solutions
    python3 run.py topics            # topic notes (asserts)
    python3 run.py tricky            # tricky-outputs.md ke jawab verify
    python3 run.py all               # solutions + topics + tricky
"""

import importlib.util
import subprocess
import sys
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent
GREEN, RED, YELLOW, DIM, RESET = "\033[32m", "\033[31m", "\033[33m", "\033[2m", "\033[0m"
if not sys.stdout.isatty():
    GREEN = RED = YELLOW = DIM = RESET = ""


def load(path):
    spec = importlib.util.spec_from_file_location(f"m_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run_coding(folder, prefix):
    totals = {"pass": 0, "todo": 0, "fail": 0}
    for path in sorted((ROOT / "coding" / folder).glob(f"{prefix}*.py")):
        print(f"\n{path.name}")
        try:
            module = load(path)
        except Exception:
            print(f"  {RED}IMPORT ERROR{RESET}")
            traceback.print_exc(limit=2)
            totals["fail"] += 1
            continue
        tests = [(n, f) for n, f in vars(module).items() if n.startswith("test_") and callable(f)]
        for name, fn in tests:
            label = name.removeprefix("test_")
            try:
                fn()
                totals["pass"] += 1
                print(f"  {GREEN}PASS{RESET}  {label}")
            except NotImplementedError:
                totals["todo"] += 1
                print(f"  {YELLOW}TODO{RESET}  {label}")
            except AssertionError as e:
                totals["fail"] += 1
                tb = traceback.extract_tb(e.__traceback__)[-1]
                print(f"  {RED}FAIL{RESET}  {label}  {DIM}(line {tb.lineno}: {tb.line}){RESET}")
            except Exception as e:
                totals["fail"] += 1
                print(f"  {RED}ERROR{RESET} {label}  {DIM}{type(e).__name__}: {e}{RESET}")
    print(f"\n{GREEN}{totals['pass']} pass{RESET}, {YELLOW}{totals['todo']} todo{RESET}, {RED}{totals['fail']} fail{RESET}")
    return totals["fail"] == 0


def run_topics(prefix):
    ok = True
    for path in sorted((ROOT / "topics").glob(f"{prefix}*.py")):
        result = subprocess.run([sys.executable, str(path)], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"  {GREEN}PASS{RESET}  {path.name}")
        else:
            ok = False
            print(f"  {RED}FAIL{RESET}  {path.name}\n{result.stderr[-800:]}")
    return ok


def run_tricky():
    return subprocess.run([sys.executable, str(ROOT / "tools" / "check_tricky.py")]).returncode == 0


def main():
    what = sys.argv[1] if len(sys.argv) > 1 else "practice"
    prefix = sys.argv[2] if len(sys.argv) > 2 else ""
    if what in ("practice", "solutions"):
        ok = run_coding(what, prefix)
    elif what == "topics":
        ok = run_topics(prefix)
    elif what == "tricky":
        ok = run_tricky()
    elif what == "all":
        print("== solutions"); a = run_coding("solutions", "")
        print("\n== topics"); b = run_topics("")
        print("\n== tricky"); c = run_tricky()
        ok = a and b and c
    else:
        print(__doc__)
        ok = False
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
