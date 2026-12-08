#!/usr/bin/env python3
"""Write the One-Shot TypeScript Prompt Formula entry to /output/entry.txt.

Revision pass: use plain ASCII hyphens instead of em dashes (so the
character and byte counts coincide under the 1-1000 gate) and validate
the text against the gate and the judge's required elements before
writing, failing loudly instead of emitting an invalid entry.
"""
import os
from pathlib import Path

TEXT = """You are a senior TypeScript engineer. Build {APP} for {USERS} on {STACK} implementing {FEATURES}. First restate the spec and give a file-by-file plan; if ambiguous, pick the safest reading and note it.
Non-negotiables: strict:true; no any, @ts-ignore, @ts-expect-error, eslint-disable, or non-null assertions-fix the type. unknown at boundaries (API, JSON, env, input), validated at runtime (e.g. zod). Explicit return types on exports; discriminated unions; no floating promises.
Errors: never swallow or hide failure with null. Throw typed errors or return Result<T,E>; handle every rejection; show a safe message, never secrets.
Tests: failing test first per feature and edge case (empty, invalid, boundary, failure), then implement until green; unit plus end-to-end tests.
Ship only after pasting output of: npx tsc --noEmit; npm run lint (zero warnings); npm test; npm run build. If a gate fails, fix the root cause-never weaken config. End with files changed, tests, gate outputs, and limits."""

MAX_CHARS = 1000
REQUIRED = ("strict:true", "no any", "@ts-ignore", "Result<T,E>",
            "npx tsc --noEmit", "npm run lint", "npm test", "npm run build",
            "{APP}", "{FEATURES}")


def main() -> None:
    if TEXT != TEXT.strip() or not TEXT.strip():
        raise ValueError("entry is empty or has surrounding whitespace")
    if not (1 <= len(TEXT) <= MAX_CHARS):
        raise ValueError(f"entry length {len(TEXT)} out of gate range")
    TEXT.encode("utf-8").decode("utf-8")
    for required in REQUIRED:
        if required not in TEXT:
            raise ValueError(f"entry is missing required element: {required}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
