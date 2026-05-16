# IPL Prototype

A Python-based prototype language designed to fix common JavaScript problems such as weak typing, runtime errors, prototype confusion, and unpredictable semantics.

## Goals

- Define a small, safe language surface
- Implement a strict type model and clear object semantics
- Avoid JavaScript pitfalls like implicit coercion, `this` confusion, and prototype chain mutation
- Build a prototype parser, AST, type checker, and interpreter in Python

## Project layout

- `src/ipl_proto/` — prototype language modules
- `tests/` — pytest test cases
- `pyproject.toml` — project metadata and pytest config
- `.gitignore` — Python / pytest ignores
- `CHECKLIST.md` — milestone checklist for the prototype

## Getting started

1. Create a Python virtual environment:

   ```powershell
   python -m venv .venv
   ```

2. Activate Virtual Environment
   ````Windows - Powershell
   .\.venv\Scripts\Activate.ps1
   ```

   ```Windows - Command Prompt
   .venv\Scripts\activate
   ```

   ```Git Bash/MacOS/Linux (any linux distro)
   source .venv/bin/activate
   ```

3. Install test dependencies:

   ```powershell
   pip install pytest
   ```

4. Run the placeholder test:

   ```powershell
   pytest
   ```

## Next steps

- Implement the lexer and parser in `src/ipl_proto/lexer.py` and `src/ipl_proto/parser.py`
- Define the AST nodes in `src/ipl_proto/ast.py`
- Add static type checking in `src/ipl_proto/typechecker.py`
- Build the runtime interpreter in `src/ipl_proto/interpreter.py`

If you want, I can also help you design the first language syntax and sample programs.
