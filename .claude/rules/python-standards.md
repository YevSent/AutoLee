---
paths:
  - "**/*.py"
---

# Python Standards

Baseline: PEP 8 (style), PEP 257 (docstrings), PEP 484/585/604 (types), written for Python 3.12. These apply to new and changed code. Do not reformat or re-annotate untouched code in the same change.

## Where each script runs

| Files | Interpreter | May import |
|---|---|---|
| `manual/src/components.py`, `manual/tools/build_*.py` | Python 3.12, `uv run --no-project python -I` (see `Makefile`) | Standard library only |
| `manual/tools/export_freecad.py`, `model/freecad/*.py` | Python bundled with the FreeCAD flatpak | Standard library, `numpy`, FreeCAD modules (`FreeCAD`, `Part`, `Mesh`, …) |

- Adding a dependency, `pyproject.toml` or venv is a design decision: put it in the plan, do not slip it in.
- `-I` leaves the script's folder off `sys.path`. A script that imports a sibling module adds its own folder first: `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`.
- `manual/tools/*.py` are byte-identical copies of the Maestro `interactive-manual` skill templates. Do not restyle them here. A real fix goes into the template too, and must stay free of AutoLee specifics.

## Types

- Annotate every parameter and return value, including `-> None`. FreeCAD objects have no type stubs: leave those parameters bare rather than inventing a type.
- Use built-in generics and unions: `list[float]`, `dict[str, int]`, `str | None`. Do not import `List`, `Dict`, `Optional` or `Union` from `typing`.
- Give element types (`list[list[float]]`, not `list`). Name a repeated shape once with a `type` alias.
- Use a `@dataclass` or `NamedTuple` for a record with fixed fields used in several places. Plain dicts are right for data that is written straight to JSON.
- No mutable default arguments. Default to `None` and create the value inside.

## Naming and layout

- `snake_case` functions and variables, `PascalCase` classes, `UPPER_SNAKE_CASE` module constants, leading `_` for private helpers.
- Short maths names (`x`, `r`, `V`/`T`/`S` for vertices, triangles and segments) are fine inside geometry code. Everything else gets a descriptive name.
- Order: module docstring, imports (standard library, third party, FreeCAD; one blank line between groups), constants, functions, `main()`, entry point.
- Imports go at the top, one module per line, with no wildcards. Import inside a function only for a module that is optional or slow to load.
- Keep files under 350 lines. Split by extracting utilities, constants, types or logical components, one responsibility per file. If a change would add to a file already over the limit, put the new code in its own module. The template copies in `manual/tools/` are split only in the template.
- Lines up to 120 characters. Coordinate tables may run longer when wrapping would hide their structure.
- One job per function. Split one that no longer fits on a screen (about 50 lines), except for flat geometry data.
- Put work in `main() -> None` behind `if __name__ == "__main__":`. Scripts run by FreeCAD call `main()` directly: `FreeCADCmd` imports the script as a module, so `__name__` is the file name and the guard would skip everything.

## Docstrings and comments

- Every script starts with a docstring: what it does, how to run it, what it reads and writes.
- A function gets a docstring when its name and types do not say everything: units, frame, side effects, return shape. One imperative line is usually enough. Do not repeat the types.
- Comments explain *why*, or give the source of a number (datasheet, measured part, `docs/` page).

## Geometry and units

- Millimetres and degrees. Mark constants with a suffix (`EDGE_DEFLECTION_MM`, `CREASE_DEG`) or a comment, and convert to radians only at the `math` call.
- State the coordinate frame wherever two are in play (3MF, FreeCAD Z up, component origin).
- Compare floats with a tolerance (`math.isclose` or an explicit epsilon), never `==`.
- Name dimensions that are used twice or came from a datasheet. No unexplained magic numbers.

## Files, configuration and errors

- Always pass `encoding="utf-8"` when opening text. Open files in a `with` block.
- Build paths from arguments, environment variables or `__file__`. Never hard-code an absolute path. `pathlib` is preferred in new scripts; stay with `os.path` in files that use it.
- Command-line tools take arguments (`argparse` once there is more than one or two). FreeCAD scripts take environment variables (`AUTOLEE_*`, `MANUAL_*`), read once at the top and listed in the module docstring.
- Generated files must be deterministic: no timestamps, no set-order output, `mtime=0` for gzip. `make manual-check` compares them with a fresh build.
- Catch the narrowest exception that can happen. `except Exception` is only for FreeCAD kernel calls with a real fallback, and needs a comment or log line saying what the fallback is. Never use a bare `except:`.
- Fail with a message that names the bad input (`raise SystemExit(f"unsupported input: {path}")`) and a non-zero exit code. Do not use `assert` to validate input.
- Print a short summary with the key counts. Progress and errors in `build_assembly.py` go through its `log()`.

## Checks

No linter, formatter or type checker is configured, so do not claim one passed. After a change:

- `manual/`: `make manual`, then `make manual-check`. It must end with `0 problems, 0 warnings`.
- `model/freecad/build_assembly.py`: run it headless, then read `build_assembly.log` for `ERROR` and for the overlap and gap values. It always exits with 0, so the exit code proves nothing.
