"""Python code andar kaise dikhta hai: python3 example.py"""

import ast
import dis


def add_tax(price, rate=0.18):
    total = price + price * rate
    return round(total, 2)


# 1. AST: code ka tree
tree = ast.parse("total = price + price * rate")
print("AST:", ast.dump(tree.body[0].value, indent=None)[:90], "...")

# 2. Bytecode instructions
print("\nBytecode of add_tax:")
dis.dis(add_tax)

# 3. Code object ke andar
code = add_tax.__code__
print("\nVariable names:", code.co_varnames)
print("Constants:", code.co_consts)
print("Arguments:", code.co_argcount)

# 4. Khud compile karke chalana
compiled = compile("x * 2 + 1", "<string>", "eval")
print("\ncompile() + eval():", eval(compiled, {"x": 20}))
