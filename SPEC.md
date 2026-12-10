---
id: data-ini-to-json
title: A converter from INI files to JSON with typed values
stack: python
priority: 3
status: draft
acceptance:
  - sections map to nested JSON objects and comments/blank lines are ignored
  - numeric, boolean and null-looking values are emitted with JSON types, everything else stays a string
  - an `--indent N` flag controls pretty-printing; malformed input exits non-zero with a line-numbered error
  - `python3 -m pytest` covers section nesting, value typing, indent handling and malformed-input errors
---

## What it is

A CLI that reads an INI file and writes equivalent JSON: sections become nested objects, and values that look like ints, floats, booleans or null are emitted as typed JSON values instead of strings.

## Prove

Prove: `python3 -m pytest` passes; include a README section with usage examples.
