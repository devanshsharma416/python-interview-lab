"""coding/solutions/*.py se coding/practice/*.py banata hai.

Jis function/method ki docstring "Q:" se shuru hoti hai, uski body hata ke
`raise NotImplementedError` daal deta hai. Helpers (ListNode, build_tree...) aur tests jaise ke taise.

    python3 tools/make_practice.py           # sirf missing practice files banao
    python3 tools/make_practice.py --force   # SAB practice files dobara (tera likha code mit jaayega!)
"""

import ast
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOLUTIONS = ROOT / "coding" / "solutions"
PRACTICE = ROOT / "coding" / "practice"

HEADER = '''"""PRACTICE FILE: har `raise NotImplementedError` ki jagah apna code likh.

Test:      python3 run.py practice {prefix}
Solution:  coding/solutions/{name}   (pehle khud try kar!)
"""

'''


class StubBodies(ast.NodeTransformer):
    def visit_FunctionDef(self, node):
        self.generic_visit(node)
        doc = ast.get_docstring(node)
        if doc and doc.startswith("Q:"):
            node.body = [node.body[0], ast.parse("raise NotImplementedError").body[0]]
        return node


def make(path: Path) -> str:
    tree = ast.parse(path.read_text())
    if ast.get_docstring(tree):
        tree.body = tree.body[1:]            # module docstring header se replace hoga
    tree = StubBodies().visit(tree)
    ast.fix_missing_locations(tree)
    body = ast.unparse(tree)
    return HEADER.format(prefix=path.name[:2], name=path.name) + body + "\n"


def main():
    force = "--force" in sys.argv
    PRACTICE.mkdir(parents=True, exist_ok=True)
    for sol in sorted(SOLUTIONS.glob("[0-9]*.py")):
        target = PRACTICE / sol.name
        if target.exists() and not force:
            print(f"skip   {target.name} (pehle se hai; --force se overwrite)")
            continue
        target.write_text(make(sol))
        print(f"wrote  {target.name}")


if __name__ == "__main__":
    main()
