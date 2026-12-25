---
title: "飞书 Wiki：测试产出挂载规范"
description: "把测试精读、方案、用例、XMind 和增值建议按 01～06 结构挂到需求 PRD 下的飞书 Wiki 节点：目录、命名、排版与确认规范。"
summary: "把测试精读、方案、用例、XMind 和增值建议按 01～06 结构挂到需求 PRD 下的飞书 Wiki 节点：目录、命名、排版与确认规范。"
date: "2026-10-23"
updated: "2026-10-23"
category: "测试协作"
level: "进阶"
tags: ["飞书", "测试产出", "Skill"]
weight: 70
---

{{< callout type="note" title="说明" >}}
这是 Skill 包中 `test-plan` 的飞书 Wiki 挂载规范（网页版）。当你要把测试精读、方案、用例、XMind 与增值建议同步到飞书时，按这里的目录、命名与排版约定执行。
{{< /callout >}}


用户说「写到飞书 / 同步飞书 / 挂到需求下面」时，**必须**按本节建目录与文档。  
`prd-test-brief` / `test-plan` / `prd-to-testcase` / `qa-value-add-scan` 共用本规范。

## 改已有文档须确认（强制）

**除非是新建一个飞书文档，否则修改飞书文档之前都要我确认。**

| | 可以 | 不可以 |
|--|------|---------------------------|
| **新建** | 创建 wiki/docx/sheet 节点，并**第一次**写入这份空白新文档 | — |
| **修改** | 仅当用户在本轮**明确确认**改这一份（回复「改」「覆盖」「更新 07」等） | `clear_doc` / 覆盖全文 / 追加 / 改标题 / 搬节点 / 删块 |

- 「写到飞书」「飞书也写一下」「同步飞书」对**已经存在**的 01～07 等文档 **不等于**授权修改；须先列出将改的文档标题 + wiki 链接 + 打算怎么改（清空重写 / 追加一段），等确认后再动。
- 已存在同名节点时：复用，禁止另起副本；要改内容仍须确认。
- 本地 `reports/*.md` 可先改；飞书已有文档未获确认则**只回链接、不调用写入 API**。
- **多人协作文档只增不覆盖**：已发出的文档默认别人也在写（@经办人、备注、新列）。即使用户确认要更新，也禁止 `clear_doc` 后整篇重写；只能新建文档、插入新块，或定点改自己的块。详见 `feishu-doc-write`「多人协作文档：只增不覆盖」。

## 目标树形（强制）

产出目录挂在 **需求 PRD 本节点下**，禁止挂到阶段目录、父迭代目录，或与 PRD 同级。

```text
{PRD 标题}                          ← 父节点 = 用户给的需求 wiki（如 V1.147：Notifications）
└── {版本简称} 测试产出             ← 唯一产出目录（如 V1.147 Notifications 测试产出）
    ├── 01-测试精读
    ├── 02-测试方案
    ├── 03-测试用例索引
    ├── 04-测试用例Excel            ← 用户要 Excel/表格时创建（飞书 sheet）
    ├── 05-测试用例XMind            ← 用户要 XMind 时创建（逻辑图约定见 prd-to-testcase）
    └── 06-测试增值建议            ← 用户要运营/体验增值扫描时创建（qa-value-add-scan）
```

对照示例：

| 错误 | 正确 |
|------|------|
| 挂在「阶段2：SAAS化改造开端」下，与 PRD 并列 | 挂在「V1.147：Notifications」**子级** |
| 目录名随意（「测试文档」「QA」） | `{版本简称} 测试产出` |
| 子文档无编号或英文乱名 | 固定 `01-`～`06-` 中文名（按实际产出；至少 01～03） |

## 命名规则

| 节点 | 命名 |
|------|------|
| 产出目录 | `{版本简称} 测试产出`；版本简称优先取 PRD 标题去掉全角冒号后的可读短名（空格分隔版本号与主题），例：`V1.147：Notifications` → `V1.147 Notifications 测试产出` |
| 精读 | `01-测试精读` |
| 方案 | `02-测试方案` |
| 用例索引 | `03-测试用例索引`（飞书写索引表 + 冒烟摘要；完整 CSV/OPML 仍落本地 `reports/testcases/...`，文内链到本地路径） |
| Excel | `04-测试用例Excel`（飞书电子表格：全量用例 / 冒烟用例；列同 prd-to-testcase 9 列） |
| XMind | `05-测试用例XMind`（说明 + 下载链；**用例 `.xmind` 必须逻辑图向右** `org.xmind.ui.logic.right`，见 `prd-to-testcase`「XMind Generation」；完整文件落本地） |
| 增值建议 | `06-测试增值建议`（`qa-value-add-scan` 产出；仅建议清单，不自动提单） |

已存在同名「测试产出」目录时：**复用**，禁止再建第二个同级产出夹。已存在 `01/02/03`（及 `04/05/06/07`）时：禁止静默另起副本；**覆盖或追加前必须先问用户确认**（见上「改已有文档须确认」）。

## 解析父节点

1. 从用户给的需求链接取 wiki `node_token`（URL 中 `/wiki/` 后一段）。
2. `wiki_v2_space_getNode`（`useUAT: true`）确认标题与 `space_id`。
3. 创建产出目录时：`parent_node_token` = **该 PRD 的 `node_token`**（不是其 `parent_node_token`）。

## 写入步骤（摘要）

```
- [ ] 1. 解析 PRD node_token / space_id
- [ ] 2. 列出 PRD 子节点；若无「…测试产出」则创建（obj_type=docx，作目录页）
- [ ] 3. 在产出目录下创建或复用 01 / 02 / 03（用户要 Excel/XMind/增值建议时再加 04 / 05 / 06）
- [ ] 4. **新文档**：可立刻用 scripts/md_to_feishu_docx.py 写入。**已有文档**：先列出链接与改法，等用户确认后只插入/定点修改，不 clear；Excel/XMind 同此规则
- [ ] 5. 回复用户：产出目录链接 + 子文档链接；并确认父节点标题 = PRD 标题
```

鉴权：wiki 创建/移动优先 **用户 UAT**（`lark-mcp` / `useUAT: true`）。应用 `tenant_access_token` 常只能读、不能在业务知识库下建节点——失败时改 UAT，勿把节点建到应用私有空间交差。

UAT 可从 `~/Library/Application Support/lark-mcp-nodejs/` 经 lark-mcp `authStore` 导出到临时文件；**禁止**把 token 写进仓库。

## 排版（强制 · 禁止假表格）

飞书 docx **不会**把 Markdown 表格/加粗自动渲染好。禁止再把 `|...|` 表格塞进「代码块」，也禁止原文保留 `**加粗**` / `` `code` `` 字面量。

| 元素 | 正确做法 |
|------|----------|
| 表格 | 原生 Table 块（`block_type=31`）；单元格用文本块 + `update_text_elements` |
| 加粗 / 行内代码 / 链接 | `text_element_style.bold` / `inline_code` / `link` |
| mermaid 思维导图/流程图 | **文本绘图** Add-on（`block_type=40`，`blk_631fefbbae02400430b8f9f4`）；禁止 PlainText 代码块 |
| 其它代码 | 代码块（`block_type=14`） |
| 超长表 | OpenAPI **单次创建最多 9 行**；先建 ≤9 行再用 `insert_table_row` 扩行，或拆成多表（重复表头） |

推荐脚本：`~/.cursor/skills/test-plan/scripts/md_to_feishu_docx.py`（清文档 → md 分段 → 原生表 + 样式文本）。

## 内容映射

| 飞书文档 | 本地来源（典型） |
|----------|------------------|
| 01-测试精读 | `reports/prd-test-brief-*.md` |
| 02-测试方案 | `reports/test-plan-*.md` |
| 03-测试用例索引 | 由 `reports/testcases/<slug>/` 生成：统计 + 冒烟表 + 全量索引 + 04/05 链接；勿把整份巨型 CSV 无结构贴进一篇 |
| 04-测试用例Excel | 自 `testcases_all.csv` 写入飞书 sheet（全量 + 冒烟两工作表） |
| 05-测试用例XMind | 逻辑图 `.xmind` 下载/预览说明；生成规则见 `prd-to-testcase` SKILL「XMind Generation」 |
| 06-测试增值建议 | `reports/qa-value-add-*.md`（`qa-value-add-scan`） |

mermaid：写入飞书时用 **文本绘图 Add-on**（`block_type=40`，`component_type_id=blk_631fefbbae02400430b8f9f4`，`record.view=codeChart`），禁止把 mermaid 当 Plain Text 代码块。本地 md 仍保留 `mermaid` 代码块。  
**表格与加粗必须用原生块**（见上「排版」），禁止代码块假表格。

## 完成后自检

- [ ] 产出目录的 `parent_node_token` == PRD `node_token`
- [ ] 子文档标题恰为 `01-测试精读` / `02-测试方案` / `03-测试用例索引`
- [ ] 用户回复中给出可点开的 wiki 链接
- [ ] 未把产出挂到阶段父目录或与 PRD 同级
- [ ] 抽检：表格为飞书原生表（非「代码块」）；正文无字面量 `**` / 裸 `|---|`
- [ ] 抽检：思维导图/流程图为「文本绘图」组件（可看到图），不是 Plain Text 代码块

## 配套文件与下载

- [下载完整技能包（ZIP）](/downloads/prd-to-testcase-skill-20261023.zip)
- [主技能：PRD 转测试用例](/skills/prd-to-testcase/)
- [qa-value-add-scan 技能页](/skills/qa-value-add-scan/)
- [原始规范文件](/downloads/prd-to-testcase-skill-20261023/test-plan/feishu-wiki-publish.md)
