# Maintenance

This skill is designed for publication and later updates without bundling full official documentation pages.

## Refresh the API index

From the skill root:

```bash
python scripts/update_api_index.py --version 3.0 --locale zh
```

For offline regeneration from a previously downloaded TypeDoc search file:

```bash
python scripts/update_api_index.py --search-json path/to/search.json
```

The script rewrites:

- `references/api-index.jsonl`
- `references/api-sources.md`

## Validate after edits

Run the skill creator validator:

```bash
python C:/Users/Azu19/.codex/skills/.system/skill-creator/scripts/quick_validate.py C:/Users/Azu19/.codex/skills/cocos-creator-api
```

For a repository release, validate the repository copy instead of the installed copy.

## Publishing notes

- Publish the skill folder with `SKILL.md`, `agents/openai.yaml`, `references/`, and `scripts/`.
- Keep the generated index as symbol metadata and official links; avoid vendoring full Cocos documentation pages.
- Update `description` in `SKILL.md` when expanding to more Cocos Creator versions so invocation remains accurate.
- Regenerate `agents/openai.yaml` if the skill name, purpose, or default prompt changes.
