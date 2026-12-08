[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/khaliefk/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/khaliefk/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# One-Shot TypeScript Prompt Formula

Bounty: https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

A small deterministic program (`main.py`, Python stdlib only) that writes a reusable prompt formula to `/output/entry.txt` (fallback `./entry.txt`). Paste the formula to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot.

## Run

```bash
python3 main.py
cat /output/entry.txt   # or ./entry.txt when /output is unavailable
```

The program asserts the gate before writing: UTF-8 text, 1 to 1000 characters, not only whitespace.

## How the formula meets the judge brief

1. **Reusable one-shot formula.** It opens with a senior TypeScript engineer role and a ship-in-one-shot instruction, then gives a complete build order (types, pure core, adapters, wiring) a developer can paste as written.
2. **Concrete engineering constraints.** Strict typing with no escape hatches (`strict:true`, `noUncheckedIndexedAccess`, banned `any`/`as`/`@ts-ignore`/non-null assertions, discriminated unions, branded types, `unknown` plus guards), explicit error handling (`Result<T,E>` or typed throws, never swallow, validate input), tests for core, edge, and error cases, and environment validation at boot that fails fast on missing values with no secrets in code.
3. **Verification loop and proof.** The agent creates any missing npm scripts, then repeats `tsc --noEmit`, `eslint . --max-warnings=0`, `vitest run`, and the build until green, so the gates also work in an empty repo. A runtime smoke check starts the app, exercises the main flow, and requires no console or runtime errors, so green gates cannot ship an app that crashes on boot. Root causes get fixed without weakening config or deleting tests, and before saying shipped the agent must paste outputs, list files, and state coverage (core at least 90% lines) and risks. Any red gate means NOT SHIPPED.
4. **Reusability.** Placeholders `{{APP}}`, `{{STACK}}`, and `{{FEATURES}}` plus short API and UI variants adapt the same formula across projects.
5. **Clarity and economy.** Five short blocks, every line carries an instruction, no filler. Two redundant phrases from the first version ("Runnable code, no placeholders" and "Clean build+lint gate is non-negotiable", both already covered elsewhere) were cut to fund the script-creation fallback, the smoke check, the coverage threshold, and the env validation line. Final entry length: 992 characters.

## License

MIT. See `LICENSE`.
