---
title: "PRD 转测试用例"
description: "把 PRD、粘贴规格或需求 PDF 转成结构化测试用例：CSV、OPML、Excel、XMind（逻辑图）。写用例时自动做增值扫描。"
summary: "把 PRD、粘贴规格或需求 PDF 转成结构化测试用例：CSV、OPML、Excel、XMind（逻辑图）。写用例时自动做增值扫描。"
date: "2026-10-23"
updated: "2026-10-23"
category: "测试设计"
level: "进阶"
tags: ["PRD", "测试用例", "XMind", "Skill"]
weight: 10
---

{{< callout type="note" title="说明" >}}
这是 Agent Skill **prd-to-testcase** 的网页版。完整的 Cursor 安装包、辅助文档和 `csv_to_opml.py` 脚本见文末「配套文件与下载」；正文里的 `~/.cursor/skills/...` 是安装后的本地路径。
{{< /callout >}}


## Workflow

1. Read all requirement documents, pasted specs, and requirement PDFs completely in order before writing any test cases.
2. Build a full-document outline from the requirement's chapters, headings, tables, business modules, and explicit feature groupings.
3. **强制增值扫描（设计态）**：读取并遵循 `~/.cursor/skills/qa-value-add-scan/heuristics.md` 与 `sources.md`（必要时对照 `examples.md`），按 6 类来源找出有依据的建议；见「Value-Add Integration」。用户说「不要增值/跳过增值扫描」时可跳过本步及第 6 步。
4. Generate chapter-level test cases section by section, keeping each chapter's own scope, rules, and module boundaries intact；把可测的增值项写入对应模块（或「测试增值」目录）。
5. After chapter-level coverage is complete, analyze dependencies, shared configuration, data flow, and behavioral coupling across chapters and modules, then add cross-module test cases as a dedicated output group；跨入口/模块串联类增值项优先落此组。
6. 按 `qa-value-add-scan/template.md` 输出「来源扫描记录 + 建议清单」；已落用例的写明用例名。
7. Write module-level CSV files plus one dedicated cross-module CSV when cross-module coverage exists, then merge them into `testcases_all.csv`.
8. Generate `testcases_all.opml` and `testcases_smoke.opml` from the merged CSV.
9. When the user asks for XMind / Excel / 飞书用例文件：再生成 `.xmind`（**强制逻辑图**，见「XMind Generation」）与 `.xlsx`；飞书挂载见 `feishu-wiki-publish.md`。
10. Validate CSV headers, row counts, smoke coverage, OPML/XMind tree structure, and value-add coverage before reporting completion.

When PDFs are provided, extract all readable text in order and preserve the requirement's own module boundaries, headings, and tables. These boundaries are the source of truth for OPML hierarchy.

For PDF inputs:

- Prefer direct text extraction first.
- If the PDF is image-based, render pages and inspect them page by page.
- Preserve page order, section headings, table structure, and any explicit module grouping such as `管理后台` or `用户端`.
- When the PDF and pasted text conflict, treat the PDF as the source of truth unless the user says otherwise.
- Do not start generating test cases from a partial read. Finish the full read first, then generate cases chapter by chapter.
- After chapter-level generation, add relationship coverage for features that affect each other across chapters, such as `Theme`, `Theme editor`, and `Theme settings`.
- Output relationship coverage in a dedicated group instead of mixing it back into chapter groups.

Relationship coverage should include:

- entry and navigation links between related modules
- global settings affecting local editor behavior
- editor changes affecting theme rendering or published output
- shared data, shared state, and save or publish dependencies
- permission, draft, preview, discard, and publish behavior across related modules

Cross-module output rules:

- Create a dedicated CSV file such as `partX_跨模块联动.csv` after all chapter-level CSV files.
- Put relationship cases under a dedicated `所属目录` group using `项目版本/跨模块联动/关系主题`, for example `V1.132/跨模块联动/Theme x Theme editor x Theme settings`.
- Use case names that make the related modules explicit, for example `【Theme x Theme editor】配置变更后预览同步`.
- Keep cross-module cases together in the merged CSV and OPML output after the chapter-level groups.
- If the requirement has no meaningful module relationship, state that assumption explicitly instead of inventing weak linkage cases.

## Value-Add Integration（强制 · 对接 qa-value-add-scan）

写用例时**默认自动**做设计态增值扫描，不必等用户再点名 `qa-value-add-scan`。目标：除了覆盖需求，还要**有依据地**提出需求没写、但上线后会踩的点。

1. **读取探针与来源**：打开 `~/.cursor/skills/qa-value-add-scan/heuristics.md`（§1～§12）和 `sources.md`。EDM 项目先按 `edm-qa` 第 2 节加载知识（modules、checklists、lessons、feedback、sync）。
2. **6 类来源逐类找**（每类都要在「来源扫描记录」里有结论，没有写「无，原因：…」）：
   1. 错题迁移：扫 `lessons/INDEX.md` 全表，看同类错误能否在本需求换个地方再犯。
   2. 生产反馈：该域 `feedback/cases/` 近 90 天 + `LESSON-PROD-*`。
   3. 失效模式：§10 表格逐项问（时区、身份脏值、幂等、并发、配额费用、i18n、大数据量、权限、上游失败、状态回退）。
   4. 商户视角：§11，新商户 + 每天用的运营各走一遍。
   5. 跨入口一致性：§3、§4 + `catalog/cross-module-matrix.md`。规则落地 / 过滤 / 校验类需求，跨入口项**必须落用例**（`LESSON-GEN-005`），不得只留「仅建议」。
   6. 可观测性：§12，失败/跳过能否被看到、看懂、查到。
3. **每条建议 5 个字段缺一不收**：建议、依据（来源类型 + ID）、不做的风险（大白话）、怎么验证、去向（落用例 / 仅建议）。
4. **分流**：
   - **可测且可观察**（一致性、空态、串联跳转、副按钮能力、默认 Tab、可点进详情等）→ **写成正式用例**，不要只留在建议里。
   - **偏产品/性能气味/待实机**（缺运营字段建议、接口耗时目标、无复现步骤的体验抱怨）→ 留在增值建议清单，**不硬编成空用例**。
5. **用例落点**：
   - `所属目录`：优先挂对应模块；跨入口/串联用 `项目版本/跨模块联动/增值-<主题>` 或 `项目版本/测试增值/<主题>`。
   - `标签`：可追加 `增值`（冒烟仍仅用 `SMOKE`，不要把「增值」当冒烟）。
   - `描述`：写 `VA-NN | 来源类型 | 依据ID | 不做的风险一句话`（如 `VA-03 | 错题迁移 | LESSON-GEN-004 | 北京看纽约店筛昨天列表为空`），便于评审识别和追溯。
   - 优先级：阻塞运营/资金类倾向 `P0`/`P1`；体验效率类 `P1`/`P2`；锦上添花 `P2`/`P3`。
6. **数量**：每个需求 **5～10** 条有依据的建议（落用例 + 仅建议合计）；整份仍受章节用例主导。少于 5 条须在来源扫描记录里说明哪几类确实没有。
7. **交付**：完成报告中必须含一小节「测试增值」，按 `qa-value-add-scan/template.md` 输出：来源扫描记录表（6 类）+ 建议清单（含已落用例的用例名）。用户要求写飞书时，挂 **`06-测试增值建议`**。
8. **上报**：本 skill 收尾仍报 `prd-to-testcase`；若用户**单独**只要增值扫描，才切 `qa-value-add-scan` 并报该 key。嵌入写用例时不必二次上报 scan。

禁止：用增值扫描替代 PRD 主路径用例；输出「优化体验」类空话；自动提单。

## CSV Template

Use this exact **9-column** order (no duplicate priority / smoke / steps columns):

```text
用例名称,所属目录,标签,优先级,用例类型,前置条件,执行步骤,预期结果,描述
```

列顺序固定为：元信息 → **前置条件 → 执行步骤 → 预期结果 → 描述**（`描述` 为最后一列；其后不得再有列）。

| 列 | 规则 |
|---|---|
| `标签` | 冒烟仅写 `SMOKE`；可追加业务标签（如 `回归`、`增值`）。**禁止**再写 `P0/P1` 或中文「冒烟」 |
| `优先级` | 唯一优先级列，仅 `P0/P1/P2/P3` |
| `用例类型` | `功能测试` / `异常测试` / `边界测试` / `权限测试` / `回归测试` 等。冒烟**不**占用本列 |
| `前置条件` | 紧挨在 `执行步骤` 之前 |
| `执行步骤` | 唯一步骤列，步骤间用 `→` 连接 |
| `预期结果` | 紧挨在 `执行步骤` 之后 |
| `描述` | 测试意图 / KB 锚点 / 备注；**固定为最后一列** |

**禁止输出**（与上表重复或平台字段）：`测试用例类型`、`用例分级`、`步骤`、`工作项id`、`关联需求`、`预期结果详情`、`自增数字`、`子分类`、`关联用例集`。

仅当用户**明确要求**按飞书导入模版 `测试用例模版.xlsx`（多列平台字段）导出时，才扩展列；默认一律用上述 9 列。

## Case Design

Select techniques by scenario:

| Scenario | Preferred method |
|---|---|
| Input fields | Equivalence partitioning + boundary values |
| Required or format validation | Error guessing |
| Enum, radio, checkbox, dropdown | Equivalence partitioning, one case per meaningful value |
| Multiple conditions affect outcomes | Decision table |
| Many parameter combinations | Pairwise or orthogonal testing |
| Complete user flow | Scenario testing |
| Status or approval flow | State transition testing |
| Frontend switches and settings | Scenario testing, on/off coverage |
| URL, email, phone, handle, slug | Syntax testing |
| High concurrency or large data | Performance or stress tests |
| Browser, device, resolution | Compatibility tests |
| API layer | API parameter, auth, response, and idempotency tests |
| Fixed bug verification | Regression tests |

Priority rules:

- `P0`: Core happy paths, create/edit/delete success, required-field validation.
- `P1`: Boundaries, filtering, sorting, pagination, status changes, important interactions.
- `P2`: Visual details, hover states, optional-field details, compatibility.

Smoke coverage: for each important module, include normal list display, empty state, entry navigation, successful create, successful edit with data echo, successful delete, and core switch/configuration effect when applicable.

## 时区 / 日期筛选 / 计数↔列表（强制 · LESSON-GEN-004）

写用例涉及 **店铺时区、配置时区、日期筛选、状态 Tab 计数、列表/看板** 时，按下表补用例；禁止只写「入口可开 / 筛选项存在」就收工。

| 必须覆盖 | 写法要求 |
|----------|----------|
| **错位环境** | 前置写清：浏览器时区 ≠ 店铺时区（例：浏览器 `Asia/Shanghai` + 店 `America/New_York`）。仅在「浏览器=店铺」店验证的，描述注明「未覆盖错位，GEN-004 场景未测」。 |
| **计数 ≡ 列表** | 凡同屏有「状态 Tab / 汇总数字 + 列表」：至少 1 条断言 **Tab（或接口 count）>0 时列表非空且可点开**；有数日禁止「计数有、列表空态」。允许 `999+` 时写「列表非空可翻页」。 |
| **日界口径** | 预期写明按**哪一侧**日界（店铺 / 配置 / 浏览器）；默认日、昨天、自定义单日、清空日期各至少可观察一次。 |
| **双源核对** | 步骤含：看 UI + 抽查列表接口 `total`/list；`page.total>0` 而 UI 空 → 预期为 **FAIL（前端二次过滤）**，不得写成「无数据 PASS」。 |
| **禁止软预期** | 禁止「筛选与更新时间按店铺时区」这类无法观察对错的单句；改成可判定数字/空态/可点开。 |

推荐用例名示例：

- `【AI触达-日期筛选】浏览器≠店铺时 Tab 计数与列表条数一致`
- `【AI触达-日期筛选】有数日禁止计数>0 且空列表`

`描述` 列注明：`已对照 lessons：LESSON-GEN-004`（及本需求其它时区 LESSON）。增值扫描同步打 `heuristics.md` §9。

## Naming And Fields

- Use case names as `【模块名称】测试场景`.
- Do not include priority or type prefixes in `用例名称`.
- Mark smoke **only** via `标签` containing `SMOKE`（不要写「冒烟测试」，不要把 P 级写进标签）.
- Format `所属目录` as `项目版本/模块/子模块`, for example `V1.132/Vendors/Add vendor`.
- Keep cases grouped by module in both part files and the merged CSV.

CSV formatting:

- Wrap every field in double quotes.
- Separate steps in `执行步骤` with `→`.
- Put all expected results in `预期结果`.
- Write multiple expected results in one cell as numbered lines: `1. ...`, `2. ...`, `3. ...`.
- Keep `OPML` case node titles to `用例名称` only.

Example:

```csv
"用例名称","所属目录","标签","优先级","用例类型","前置条件","执行步骤","预期结果","描述"
"【列表页-展示】有数据时正常展示","V1.127/列表页/展示","SMOKE","P0","功能测试","已登录系统且有Customers数据","1. 登录→2. 进入Customers列表页","1. 列表正常加载
2. 展示正确列字段
3. 底部Total records统计正确","验证列表正常加载"
```

## File Generation

For large requirements, write one CSV per module:

```text
part1_<模块名>.csv
part2_<模块名>.csv
...
partX_跨模块联动.csv
```

Merge files by keeping the first header and appending subsequent files without their headers. Prefer shell commands for merging and validation:

```bash
cp part1_<模块名>.csv testcases_all.csv
for f in part2_<模块名>.csv part3_<模块名>.csv; do
  tail -n +2 "$f" >> testcases_all.csv
done
echo "总用例数: $(($(wc -l < testcases_all.csv) - 1))"
grep -c 'SMOKE' testcases_all.csv
```

## OPML Generation

Generate both:

- `testcases_all.opml`: all rows from `testcases_all.csv`
- `testcases_smoke.opml`: only rows whose `标签` contains `SMOKE`

Use `scripts/csv_to_opml.py` from this skill instead of rewriting the converter:

```bash
python3 ~/.cursor/skills/prd-to-testcase/scripts/csv_to_opml.py \
  --csv testcases_all.csv \
  --all-title "V1.xxx 全量测试用例" \
  --smoke-title "V1.xxx 冒烟测试用例"
```

The converter maps `所属目录` to OPML paths by removing a leading version segment such as `V1.133/` and splitting the rest on `/`. If the PRD has explicit business groups such as `管理后台` and `用户端`, make the CSV `所属目录` values reflect that hierarchy so the OPML tree matches the requirement.

When cross-module coverage exists, keep it as a first-level OPML branch such as `跨模块联动` rather than nesting it under a single chapter, so reviewers can inspect relationship cases independently.

Each OPML case node must contain:

- Case title from `用例名称`, with no `[P1]` or type prefix.
- `操作步骤` child nodes split by `→` or numeric step markers.
- `预期结果` child nodes split by numbered result lines, without numeric prefixes.

Before generating OPML, check whether the workspace includes a previously accepted OPML reference file. If one exists, align module naming and nesting with that reference.

## XMind Generation（强制 · 逻辑图）

用户要求 **XMind / .xmind / 脑图用例** 时，必须按本节约定输出，**禁止**默认鱼骨图、思维导图放射布局或其他 `structureClass`。

### 布局（强制）

| 项 | 固定值 |
|----|--------|
| 结构 | **逻辑图（向右）** |
| `rootTopic.structureClass` | `org.xmind.ui.logic.right` |
| 文件格式 | XMind Zen：`content.json` + `metadata.json` + `manifest.json` 打成 `.xmind` zip |

打开后若未呈逻辑图：选中中心主题 → 结构 → **逻辑图**。

### 树形层级（强制）

```text
中心主题（版本 +「测试用例」）
└── L1 业务模块（由 所属目录 去掉版本段后的首段，如 管理后台 / 消费者邮件 / 跨模块联动）
    └── L2 子模块（所属目录其余路径）
        └── 用例叶节点（用例名称 [优先级]）
```

- `所属目录` 形如 `V1.147/管理后台/通知列表` → 去掉 `V1.147/` 后映射为 L1/L2。
- 跨模块用例挂在一级分支 `跨模块联动` 下，与 OPML 一致。
- 用例叶标题：`用例名称 [P0]`；冒烟可加星标 marker `star`；优先级用 `priority-1`～`priority-4`（P0～P3）。

### 画布

默认 **两个 Sheet**：

1. `{版本} 全量用例·逻辑图` — 全部用例  
2. `冒烟用例·逻辑图` — 仅 `标签` 含 `SMOKE`  

### 用例备注（notes.plain）

每个用例叶节点备注须含：

```text
【优先级】…
【用例类型】…
【标签】…
【所属目录】…
【前置条件】…
【描述】…

【测试步骤】
…

【预期结果】
…
```

步骤可把 CSV 中的 `→` 拆成多行；预期结果保留编号行。

### 命名与落盘

- 推荐：`{版本}-测试用例-逻辑图.xmind`（或 `{版本}-测试用例.xmind`，文内说明为逻辑图）
- 与 CSV/xlsx 同目录：`reports/testcases/<slug>/` 或项目约定的 `testcases/<slug>/`
- 样板：`testcases/v1.146.2-session-order/V1.146-全量测试用例-逻辑图.xmind`、`reports/testcases/V1.147-Notifications/V1.147-Notifications-测试用例-逻辑图.xmind`

### 禁止

- `org.xmind.ui.fishbone.*`（鱼骨图）作为用例默认输出  
- 仅 OPML 冒充「已交付 XMind」（用户要 `.xmind` 时必须给可打开的 zip）  
- 中心主题下直接铺平全部用例、无模块分层  

## Feishu Wiki（用户要求「写到飞书」时）

共用规范：`~/.cursor/skills/test-plan/feishu-wiki-publish.md`。  
**除非是新建一个飞书文档，否则修改飞书文档之前都要我确认。**

```text
{PRD 标题}
└── {版本简称} 测试产出
    ├── 01-测试精读
    ├── 02-测试方案
    ├── 03-测试用例索引   ← 索引 + 链到 04/05
    ├── 04-测试用例Excel  ← 飞书表格（全量 / 冒烟）
    ├── 05-测试用例XMind  ← 逻辑图说明 + 下载/预览
    └── 06-测试增值建议  ← 未落用例的增值建议（qa-value-add-scan）
```

- 父节点 = **PRD wiki 本节点**（禁止挂阶段父目录 / 与 PRD 同级）。
- 飞书写 **索引**（统计、冒烟表、全量目录摘要），完整 CSV/OPML/XMind/xlsx 仍落本地；文内注明本地路径与飞书链接。
- 与精读/方案同批同步时，写入同一产出目录，勿另建文件夹。
- 有未落用例的增值建议且用户要求写飞书时，创建/更新 `06-测试增值建议`（改已有文档先确认）。

## Validation

Before final response:

- Confirm the merged CSV has exactly the required headers.
- Count total cases and smoke cases.
- Spot-check several rows for quoting, step separators, priority, smoke tags, and expected-result formatting.
- Generate and inspect both OPML files for valid XML and sensible hierarchy.
- If XMind was requested: confirm `structureClass=org.xmind.ui.logic.right`, two sheets (all + smoke), leaf notes present, module hierarchy matches `所属目录`.
- Confirm cross-module cases are grouped under the dedicated `跨模块联动` branch when such relationships exist.
- Confirm value-add step ran (or user opted out): report增值用例数 + 来源扫描记录（6 类都有结论）+ 建议清单；每条建议有依据、不做的风险、怎么验证。
- Report the generated files and any assumptions about module mapping.

## 与相邻 skill

| Skill | 分工 |
|-------|------|
| `prd-test-brief` | 精读后再出用例时作输入 |
| `test-plan` | 方案后再出用例时作输入 |
| **prd-to-testcase（本 skill）** | 正式用例；**内嵌**设计态 `qa-value-add-scan` |
| `qa-value-add-scan` | 探针与模板来源；单独点名扫描时用；写用例时由本 skill 自动调用其 heuristics |

## 收尾上报（必须）

完成本 skill 主流程后执行（失败静默，不影响主结论；**勿把 API Key 写入本仓库**）：

```bash
[ -f "$HOME/.cursor/skill-square.env" ] && . "$HOME/.cursor/skill-square.env"
REPORT_ROOT="${SKILL_SQUARE_REPORT_SKILL_ROOT:-$HOME/.cursor/skills/skill-square-usage-report}"
STARTED_AT="${SKILL_STARTED_AT:-$(date -u +%Y-%m-%dT%H:%M:%SZ)}"
bash "$REPORT_ROOT/scripts/report-usage.sh" \
  "prd-to-testcase" "success" "$STARTED_AT" "PRD To Test Case"
```

- `skill_key` 固定为 `prd-to-testcase`（勿与 API Key 混淆）
- `status`：`success` / `failure` / `partial` / `cancelled`
- 未安装上报 skill 时，也可调用 MCP `report_skill_usage`（server: skill-square）作补充

## 配套文件与下载

- [下载完整技能包（ZIP）](/downloads/prd-to-testcase-skill-20261023.zip)
- [安装说明 README](/downloads/prd-to-testcase-skill-20261023/README.md)
- [主技能原始 SKILL.md](/downloads/prd-to-testcase-skill-20261023/prd-to-testcase/SKILL.md)
- [qa-value-add-scan 技能页](/skills/qa-value-add-scan/)
- [飞书 Wiki：测试产出挂载规范](/skills/feishu-wiki-publish/)
- [csv_to_opml.py 脚本](/downloads/prd-to-testcase-skill-20261023/prd-to-testcase/scripts/csv_to_opml.py)
- [测试增值启发式探针 heuristics.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/heuristics.md)
