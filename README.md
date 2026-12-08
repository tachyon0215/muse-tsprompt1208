# One-Shot TypeScript Prompt Formula

Entry for the make.fun bounty "One-Shot TypeScript Prompt Formula" (`u-gabrieldo-one-shot-typescript-prompt-formula-7166b351`): `main.py` writes a reusable prompt formula (998 characters, gate 1–1000) to `/output/entry.txt`.

The formula sets the agent's role (senior TypeScript engineer), requires a spec restatement and file-by-file plan, and makes non-negotiable: `strict:true` with no `any` / `@ts-ignore` / `@ts-expect-error` / `eslint-disable` / non-null-assertion escapes, `unknown` plus runtime validation at boundaries, explicit error handling (`Result<T,E>` or typed throws, no swallowed failures), failing-test-first coverage, and a ship gate that requires pasting the output of `npx tsc --noEmit`, `npm run lint` (zero warnings), `npm test`, and `npm run build` — fixing root causes instead of weakening config. Placeholders `{APP}`, `{USERS}`, `{STACK}`, `{FEATURES}` adapt it across projects.

Candidates: three drafts were compared against the judge's criteria in order (concrete constraints, verification loop and proof, reusability, clarity); the chosen draft was the only one naming the typing bans, the gate commands, and the required proof. See `candidates.md` and `candidates-final.md` in the working notes (kept out of this repo's entry program).

Run: `python3 main.py` (writes `/output/entry.txt`; honours `$MAKEFUN_OUTPUT_DIR`).
