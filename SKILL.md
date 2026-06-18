---
name: cocos-creator-api
description: Look up, explain, and apply Cocos Creator 3.x APIs from the official Cocos Creator TypeDoc reference, especially the 3.0 Chinese API documentation. Use when Codex needs to answer questions about Cocos Creator classes, modules, functions, components, decorators, Node/Component usage, asset APIs, migration from legacy cc.* style to 3.x TypeScript imports, or when writing/debugging Cocos Creator scripts that depend on engine API details.
---

# Cocos Creator API

## Core Workflow

Use this skill for Cocos Creator API lookups and implementation help.

1. Identify the requested Creator version. Default to Cocos Creator 3.0 zh API when the user provides no version.
2. Search `references/api-index.jsonl` before relying on memory. Prefer exact symbol matches first, then parent/module matches.
3. Open the official TypeDoc URL from the matching index row when signature, inheritance, overload, or deprecation details matter.
4. Answer with the version context, the relevant import or module path, and a compact TypeScript example when code is useful.
5. If the user asks about "latest", another Creator version, or behavior that may have changed, verify against the relevant official docs before answering.

## Search Patterns

Use `rg` against the JSONL index instead of loading the full file into context:

```bash
rg -n -F '"name":"Node"' references/api-index.jsonl
rg -n -i 'instantiate|Prefab|assetManager' references/api-index.jsonl
rg -n -i '"parent":"scene-graph"|setPosition|getWorldPosition' references/api-index.jsonl
```

Index rows include `name`, `kind`, `parent`, `url`, and flags such as `private`, `protected`, `static`, `inherited`, or `not-exported`.

## Answering Rules

- Prefer Cocos Creator 3.x TypeScript import style:

```ts
import { _decorator, Component, Node } from 'cc';

const { ccclass, property } = _decorator;
```

- Treat old global `cc.*` examples as legacy unless the user explicitly targets a legacy version.
- Do not mix 2.x and 3.x APIs without calling out the version boundary.
- Mention when an indexed symbol is `private`, `protected`, `inherited`, or `not-exported`.
- Cite or link the official Cocos TypeDoc page when giving exact API details.
- If `references/api-index.jsonl` lacks a symbol, search the official docs page or update the index with `scripts/update_api_index.py`.

## References

- `references/api-index.jsonl`: generated searchable TypeDoc symbol index.
- `references/api-sources.md`: source URLs, counts, and update metadata.
- `references/usage-notes.md`: compact conventions for answering Cocos Creator 3.x scripting questions.
- `references/maintenance.md`: update and publishing workflow for maintainers.
- `scripts/update_api_index.py`: refresh the generated index from official Cocos TypeDoc `search.json`.
