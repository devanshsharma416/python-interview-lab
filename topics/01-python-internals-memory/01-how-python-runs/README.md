# 01. How Python Runs (Source → Bytecode → PVM)

## Ek line mein
Python pehle tumhare code ko **bytecode** mein compile karta hai, phir **Python Virtual Machine (PVM)** us bytecode ko ek-ek instruction chala ke execute karti hai.

## Steps
1. **Source code** (`app.py`)
2. **Tokenize + Parse** → AST (Abstract Syntax Tree), code ka tree-shaped structure
3. **Compile** → bytecode (simple instructions jaise `LOAD_FAST`, `BINARY_OP`, `RETURN_VALUE`)
4. **Cache:** import kiye gaye modules ka bytecode `__pycache__/*.pyc` mein save hota hai, taaki agli baar compile na karna pade
5. **PVM** ek loop mein har instruction chalata hai (stack-based machine)

## "Python interpreted hai ya compiled?"
**Dono.** Compile step hota hai (bytecode tak), par machine code tak nahi; bytecode interpret hota hai.
Isliye C se slow, par portable (same `.pyc` kisi bhi OS pe).

## Implementations
| Naam | Kisme likha | Khaasiyat |
|---|---|---|
| **CPython** | C | Default, sabse common |
| PyPy | RPython | JIT compiler, loops bahut tez |
| Jython / IronPython | Java / .NET | JVM / .NET pe chalta hai |
| MicroPython | C | Microcontrollers ke liye |

(CPython 3.13+ mein experimental JIT bhi aaya hai.)

## Tools jo dekhne ke liye
- `dis.dis(func)` → bytecode dikhata hai
- `ast.parse(code)` → AST
- `func.__code__` → code object (constants, variable names)
- `python -m py_compile file.py` → `.pyc` banata hai

## Interview sawaal
1. **Bytecode kya hai?** Python ka intermediate, platform-independent instruction set jo PVM chalata hai.
2. **`.pyc` files kya hain?** Compiled bytecode cache; source badla to dobara banti hain.
3. **Python slow kyun?** Interpretation overhead, dynamic typing (har operation pe type check), GIL.

## Yaad rakh
> `.py` → (compile) → bytecode → (PVM interpret) → result.
