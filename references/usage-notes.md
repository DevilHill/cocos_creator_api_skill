# Usage Notes

Use these notes as lightweight guardrails when answering Cocos Creator 3.x scripting questions.

## Version stance

- Default version: Cocos Creator 3.0 API, zh locale.
- Prefer official TypeDoc rows from `api-index.jsonl` over memory for symbol names and page URLs.
- Verify externally for "latest", version migration, removed APIs, or APIs introduced after 3.0.

## 3.x TypeScript style

Prefer named imports from `cc`:

```ts
import { _decorator, Component, Node, Vec3 } from 'cc';

const { ccclass, property } = _decorator;

@ccclass('Example')
export class Example extends Component {
  @property(Node)
  target: Node | null = null;

  start () {
    this.target?.setPosition(new Vec3(0, 100, 0));
  }
}
```

When converting legacy snippets, replace broad `cc.*` usage with named imports where possible and explain that the global namespace style belongs to older Creator examples.

## Common lookup targets

Useful starting queries:

```bash
rg -n -F '"name":"Component"' references/api-index.jsonl
rg -n -F '"name":"Node"' references/api-index.jsonl
rg -n -F '"name":"Vec3"' references/api-index.jsonl
rg -n -F '"name":"Prefab"' references/api-index.jsonl
rg -n -F '"name":"instantiate"' references/api-index.jsonl
rg -n -F '"name":"director"' references/api-index.jsonl
```

For member questions, search both the member name and likely parent:

```bash
rg -n -i 'setPosition|getPosition|worldPosition' references/api-index.jsonl
rg -n -i 'addComponent|getComponent|Component' references/api-index.jsonl
```

## Response shape

When answering API questions, include:

- Creator version and API source used.
- Exact symbol path when available, for example `scene-graph.Node` or `core/math.Vec3`.
- Whether the symbol is a class, function, method, property, accessor, enum, or reference.
- A concise code example only after checking the symbol exists in the 3.0 index.
