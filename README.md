# Cocos Creator API Skill

一个用于查询、解释和应用 Cocos Creator 3.x API 的 Codex Skill。默认面向 Cocos Creator 3.0 中文 API 文档，内置官方 TypeDoc `search.json` 生成的轻量索引，适合回答类、模块、组件、装饰器、节点、资源、Prefab、数学类型和 3.x TypeScript 写法相关问题。

## 功能

- 查询 Cocos Creator 3.0 API 符号、父模块和官方文档链接。
- 辅助把旧版 `cc.*` 风格示例改写成 3.x `import { ... } from 'cc'` 写法。
- 在回答 API 问题时优先检索本地索引，减少凭记忆混用 2.x/3.x API 的风险。
- 提供维护脚本，可从官方 TypeDoc `search.json` 重新生成索引。

## 安装

把仓库克隆到 Codex 的 skills 目录：

```powershell
git clone git@github.com:DevilHill/cocos_creator_api_skill.git C:\Users\Azu19\.codex\skills\cocos-creator-api
```

如果你的 SSH config 使用了 GitHub personal key 别名，例如 `github-personal`，则使用：

```powershell
git clone git@github-personal:DevilHill/cocos_creator_api_skill.git C:\Users\Azu19\.codex\skills\cocos-creator-api
```

安装后可在 Codex 中显式调用：

```text
Use $cocos-creator-api to explain how to instantiate a Prefab in Cocos Creator 3.0.
```

## 使用方式

常见触发场景：

- 查询 `Node`、`Component`、`Vec3`、`Prefab`、`instantiate`、`director` 等 API。
- 编写或调试 Cocos Creator 3.x TypeScript 脚本。
- 确认某个符号属于哪个模块、是否是 class/function/method/property。
- 处理 Cocos Creator 2.x 到 3.x API 风格迁移。

技能会优先检索：

```text
references/api-index.jsonl
```

索引条目包含 `name`、`kind`、`parent`、`url` 和可选 `flags`，其中 `url` 指向官方 Cocos TypeDoc 页面。

## 更新 API 索引

在仓库根目录运行：

```powershell
python scripts\update_api_index.py --version 3.0 --locale zh
```

这会重新生成：

- `references/api-index.jsonl`
- `references/api-sources.md`

如果已经下载了官方 TypeDoc 搜索文件，也可以离线生成：

```powershell
python scripts\update_api_index.py --search-json path\to\search.json
```

## 校验

修改后建议运行 Codex 官方 skill 校验器：

```powershell
python C:\Users\Azu19\.codex\skills\.system\skill-creator\scripts\quick_validate.py .
```

看到下面输出即可：

```text
Skill is valid!
```

## 仓库结构

```text
.
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   ├── api-index.jsonl
│   ├── api-sources.md
│   ├── maintenance.md
│   └── usage-notes.md
└── scripts/
    └── update_api_index.py
```

## 数据来源

- Cocos Creator 3.0 API: https://docs.cocos.com/creator/3.0/api/zh/
- TypeDoc search index: https://docs.cocos.com/creator/3.0/api/zh/assets/js/search.json

本仓库只保存由官方 TypeDoc 搜索索引生成的符号索引和链接，不内置完整官方文档页面。
