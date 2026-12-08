#!/usr/bin/env python3
"""Writes the reusable one-shot TypeScript prompt formula to /output/entry.txt."""
from pathlib import Path

ENTRY = """Senior TS engineer: ship {{APP}} in one shot, clean zero-bug: {{FEATURES}} on {{STACK}}.
NON-NEGOTIABLES: strict typing, no escape hatches. tsconfig strict:true+noUncheckedIndexedAccess. Ban any/as/@ts-ignore/non-null !; use discriminated unions, branded types, unknown+guards at boundaries. Errors: Result<T,E>/typed throws, never swallow; validate input. No TODO/stub.
BUILD: 1 types+schemas 2 pure core 3 IO/adapters 4 wiring; small single-purpose files. Test core, edge, errors. Validate env at boot; fail fast if missing; no secrets in code.
VERIFY LOOP until green: create missing npm scripts; tsc --noEmit && eslint . --max-warnings=0 && vitest run && npm run build. Smoke: start app, exercise main flow, no console/runtime errors. Fix root cause; never weaken config or delete tests.
PROOF BEFORE 'SHIPPED': paste outputs, files, coverage (core >=90% lines)+risks. Any gate red = NOT SHIPPED. Reuse: {{APP}}/{{STACK}}/{{FEATURES}}. API: contract tests; UI: a11y, loading/error states."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
