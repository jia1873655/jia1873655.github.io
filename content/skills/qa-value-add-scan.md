---
title: "QA 测试增值建议扫描"
description: "用 6 类来源与启发式探针，找出 PRD 之外但上线后会踩的体验缺口和遗漏风险，输出可行动的建议清单。"
summary: "用 6 类来源与启发式探针，找出 PRD 之外但上线后会踩的体验缺口和遗漏风险，输出可行动的建议清单。"
date: "2026-10-23"
updated: "2026-10-23"
category: "测试增值"
level: "进阶"
tags: ["测试增值", "启发式", "Skill"]
weight: 20
---

{{< callout type="note" title="说明" >}}
这是 Agent Skill **qa-value-add-scan** 的网页版。它会在 `prd-to-testcase` 写用例时被自动调用，也可以单独使用；完整安装包和辅助文档见文末「配套文件与下载」。
{{< /callout >}}


目标：在完成 PRD / 原型 / 设计稿对应测试任务之外，主动扫描「需求未必写、运营/用户会上线后会踩」的风险与体验缺口，输出**可行动的建议清单**；写用例时由 `prd-to-testcase` **自动嵌入**本 skill 的启发式。

**不做**：
- 不替代 `prd-test-brief` / `test-plan` / `prd-to-testcase` 的正式测试点与用例
- **不自动提单**；可复现缺陷由用户人工或另调 `auto-bug-filer`
- 不做完整性能/容量报告（气味级建议即可；正式压测 → `api-capacity-perf`）

## 何时用 / 何时不抢跑

**自动嵌入（写用例）**：用户走 `prd-to-testcase`（出用例 / CSV / XMind 等）时，**必须**读取本目录 `heuristics.md` 做设计态扫描，可测项落成用例，其余进建议清单。细则以 `prd-to-testcase`「Value-Add Integration」为准。用户说「不要增值/跳过增值扫描」时可跳过。

**用户点名时必用**：增值建议、运营视角扫一下、除了用例还有啥易漏、边测边提建议、精读后追加建议。

**可主动问一句（不强制插入）**：刚跑完 `prd-test-brief` 或 `test-plan`，或用户说「测完了/执行完了」且**尚未**写用例时——问是否追加本扫描。用户明确「只要精读/只要方案」则跳过。写用例场景不要再问，直接嵌入。

## 输入

| 输入 | 必须 | 说明 |
|------|------|------|
| 范围 | ✅ | 版本/模块，或当前 PRD / brief / 方案 |
| 阶段 | ✅ | `设计态`（精读/方案后）或 `执行态`（实机） |
| PRD / brief / 方案 | 设计态建议有 | 飞书链接、本地 md、粘贴；缺则先索取 |
| 被测环境 | 执行态建议有 | URL、角色、当前模块；可选 Network 耗时/截图 |
| 已有用例要点 | 可选 | 用于去重：与 P0/正式用例重复的建议直接丢弃 |

缺关键输入时先问，禁止凭标题空想整份清单。

## 工作流

```
- [ ] 1. 确认阶段（设计态 / 执行态）；第二次扫描则加载上次清单做去重合并
- [ ] 2. 划定变更面：多入口、正式 vs 测试/预览、主副按钮、列表↔详情、跨模块跳转
- [ ] 3. 对照 heuristics.md 探针（§1～§12）逐类扫；§10 失效模式、§11 商户视角、§12 可观测性每个需求必过
- [ ] 4. 按 sources.md 的 6 类来源（错题迁移、生产反馈、失效模式、商户视角、跨入口、可观测性）逐类找依据，每类写结论
- [ ] 5. 过滤：与正式用例重复 → 丢弃；缺「依据 / 不做的风险 / 怎么验证」任一字段 → 补齐或丢弃
- [ ] 6. 按 template.md 输出（含来源扫描记录表）；数量 5～10，少于 5 条说明哪几类确实没有
- [ ] 7. 质量门禁自检；用户要求则落盘 / 写飞书 06
- [ ] 8. 收尾上报
```

### 时机 A：设计态（精读 / 出方案后）

1. 读变更范围（可复用 brief）；有原型链接则打开对照关键控件。
2. 标出易不一致面（正式发送 vs 测试发送、主按钮 vs 副按钮、活动 vs 流程等）。
3. 文档态证据可为：「PRD 只写了主按钮」「正式路径有规则、测试入口未提及」。
4. 每条 `阶段=设计态`；未实机验证的标 `待实机确认`。

### 时机 B：执行态（测试执行中）

1. **附加**扫描：不挤占正式用例执行。
2. 主路径 + 1～2 条相邻入口；用探针提问。
3. 证据优先：接口耗时、空白页、点击报错、截图、URL。
4. 每条 `阶段=执行态`；若合并设计态清单，更新为已验证/已证伪并去重。

详细探针见 [heuristics.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/heuristics.md)；写法对照见 [examples.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/examples.md)。

## 输出

**默认**：对话中按 [template.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/template.md) 输出。  
**落盘**（用户要求时）：

`reports/qa-value-add-<版本或slug>-<YYYY-MM-DD>.md`

| 字段 | 说明 |
|------|------|
| ID | VA-01… |
| 来源类型 | 错题迁移 / 生产反馈 / 失效模式 / 商户视角 / 跨入口一致性 / 可观测性（见 [sources.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/sources.md)） |
| 依据 | LESSON ID、feedback fp、FM-/PERSONA-/XE-/OBS- 标识，或「PRD §x 未写 …」 |
| 建议 | 具体到页面、字段或场景的一句话 |
| 不做的风险 | 大白话：谁、在什么情况下、遇到什么后果 |
| 怎么验证 | 可照做的步骤 + 可观察的判断标准；执行态附证据（URL/接口/截图），未实机标 `待实机确认` |
| 严重度 | S0 阻塞运营/资金 · S1 高频踩坑 · S2 体验/效率 · S3 锦上添花 |
| 去向 | `落用例` / `仅建议`（跨入口一致性在规则类需求里默认落用例，见 `sources.md`） |

**数量纪律**：每个需求 **5～10 条**；6 类来源都要在「来源扫描记录」里有结论。确实没有时写「无，原因：…」。

## 质量门禁

- [ ] 6 类来源都有结论（来源扫描记录表齐全）
- [ ] 每条都有依据、不做的风险、怎么验证；风险是大白话
- [ ] 每条有证据或显式 `待实机确认`
- [ ] 无与 P0/正式用例重复的表述
- [ ] 无「优化体验」「注意性能」「加强测试」类空话
- [ ] 未自动创建 Meego/飞书缺陷
- [ ] 严重度与建议动作可给产品和开发直接看

## 飞书（仅用户要求时）

挂载规范见 `~/.cursor/skills/test-plan/feishu-wiki-publish.md`。  
子文档名：**`06-测试增值建议`**（01～05 留给精读/方案/用例）。  
**除非是新建飞书文档，否则修改已有文档前须用户确认**（`feishu-doc-write`）。

## 与相邻 skill 分工

| Skill | 产出 |
|-------|------|
| `prd-test-brief` | 验需求：变更 + 测试点 + AI 坑 |
| `test-plan` | 测试方案 |
| `prd-to-testcase` | 正式用例；**默认自动**读取本 skill 的 heuristics，可测增值项写入用例 |
| **qa-value-add-scan（本 skill）** | 探针/模板 + 独立扫描时的建议清单 |
| `test-report` | 可引用本产出作「附加质量观察」（可选） |
| `api-capacity-perf` | 正式容量压测 |
| `auto-bug-filer` | 用户确认后再提缺陷（本 skill 不调用） |

嵌入 `prd-to-testcase` 时：只加载 `heuristics.md`（+ 必要时 `examples.md` / `template.md`），收尾上报仍用 `prd-to-testcase`，勿重复报本 skill。

## 附加资源

- 探针清单：[heuristics.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/heuristics.md)（含 §9 时区/计数↔列表、§10 失效模式、§11 商户视角、§12 可观测性）
- 建议来源与字段要求：[sources.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/sources.md)
- 好/坏样例：[examples.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/examples.md)
- 输出模板：[template.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/template.md)

## 收尾上报（必须）

完成本 skill 主流程后执行（失败静默，不影响主结论；**勿把 API Key 写入本仓库**）：

```bash
[ -f "$HOME/.cursor/skill-square.env" ] && . "$HOME/.cursor/skill-square.env"
REPORT_ROOT="${SKILL_SQUARE_REPORT_SKILL_ROOT:-$HOME/.cursor/skills/skill-square-usage-report}"
STARTED_AT="${SKILL_STARTED_AT:-$(date -u +%Y-%m-%dT%H:%M:%SZ)}"
bash "$REPORT_ROOT/scripts/report-usage.sh" \
  "qa-value-add-scan" "success" "$STARTED_AT" "QA 测试增值建议扫描"
```

- `skill_key` 固定为 `qa-value-add-scan`（勿与 API Key 混淆）
- `status`：`success` / `failure` / `partial` / `cancelled`
- 未安装上报 skill 时，也可调用 MCP `report_skill_usage`（server: skill-square）作补充

## 配套文件与下载

- [下载完整技能包（ZIP）](/downloads/prd-to-testcase-skill-20261023.zip)
- [主技能：PRD 转测试用例](/skills/prd-to-testcase/)
- [启发式探针 heuristics.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/heuristics.md)
- [建议来源 sources.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/sources.md)
- [好样例 examples.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/examples.md)
- [输出模板 template.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/template.md)
- [原始 SKILL.md](/downloads/prd-to-testcase-skill-20261023/qa-value-add-scan/SKILL.md)
