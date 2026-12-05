"""tricky-outputs.md ke har snippet ko chala ke uska output jawab se match karta hai.

    python3 tools/check_tricky.py
"""

import contextlib
import io
import re
import sys
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
text = (ROOT / "tricky-outputs.md").read_text()

# Har sawaal: ```python ... ``` ke baad pehla ```text ... ``` uska expected output
pattern = re.compile(r"### (.+?)\n.*?```python\n(.*?)```.*?```text\n(.*?)```", re.S)

passed = failed = 0
for title, code, expected in pattern.findall(text):
    expected = "\n".join("" if line == "(empty line)" else line for line in expected.rstrip("\n").split("\n"))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        exec(compile(code, title, "exec"), {"__name__": "__tricky__"})
    actual = buf.getvalue().rstrip("\n")
    if actual == expected:
        passed += 1
    else:
        failed += 1
        print(f"MISMATCH: {title}\n--- expected\n{expected}\n--- actual\n{actual}\n")

print(f"{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
