# 生成测试用例 Skill（prd-to-testcase）

把需求文档（PRD / 粘贴规格 / PDF）转成结构化测试用例：CSV、OPML、Excel、XMind（逻辑图）。写用例时会自动做增值扫描（一致性、空态、跨入口、时区计数等）。

## 包内有什么

| 目录 | 作用 | 是否必装 |
|------|------|----------|
| `prd-to-testcase/` | 主 skill：读需求 → 按章节出用例 → 合并 CSV / OPML / XMind | **必装** |
| `qa-value-add-scan/` | 写用例时自动加载的增值探针、6 类来源、输出模板 | **必装**（不装则增值步骤找不到文件） |
| `test-plan/feishu-wiki-publish.md` | 用户说「写到飞书」时的挂载规范（01～06） | 要同步飞书时再装 |

**没有打进包里的**（避免带上个人凭证或项目私有知识）：

- Skill Square 用量上报（需要个人 API Key）
- EDM 知识库（`knowledge/edm/` lessons / modules / checklists）
- 账号密码、飞书 token

做 EDM / Bestreach 时，同事本机还要有 EDM-Test 仓库，Agent 才会对照错题集和域清单。

## 同事怎么安装

解压后，把三个目录拷到 Cursor 个人 skills（所有项目都能用）：

```bash
# 1. 解压（假设压缩包在下载目录）
cd ~/Downloads
unzip -o prd-to-testcase-skill-20261023.zip

# 2. 安装到个人 skills
mkdir -p ~/.cursor/skills
cp -R prd-to-testcase-skill/prd-to-testcase ~/.cursor/skills/
cp -R prd-to-testcase-skill/qa-value-add-scan ~/.cursor/skills/
# 可选：写飞书时需要
mkdir -p ~/.cursor/skills/test-plan
cp prd-to-testcase-skill/test-plan/feishu-wiki-publish.md ~/.cursor/skills/test-plan/
```

也可以只拷进某个项目的 `.cursor/skills/`，仅该仓库生效。

装完后**新开一个 Cursor 对话**（或 Reload Window），对 Agent 说：

- 「按这份 PRD 出用例」
- 「根据需求生成测试用例，要 CSV 和 XMind」
- 直接丢飞书需求链接 / PDF / 粘贴规格

不要把本包再嵌进别的 skill 目录里；三个文件夹必须和 `edm-qa`、`test-report` 同级，路径是：

```text
~/.cursor/skills/prd-to-testcase/SKILL.md
~/.cursor/skills/qa-value-add-scan/heuristics.md
~/.cursor/skills/test-plan/feishu-wiki-publish.md   # 可选
```

## 产出约定（给同事对照）

- 默认 **9 列** CSV：`用例名称,所属目录,标签,优先级,用例类型,前置条件,执行步骤,预期结果,描述`
- 冒烟只在 `标签` 写 `SMOKE`，不要把 P0 写进标签
- 步骤用 `→` 连接；预期结果用 `1. 2. 3.`
- XMind **必须逻辑图向右**（`org.xmind.ui.logic.right`），不要鱼骨图
- 写飞书时挂在 **PRD 本节点下** 的「{版本} 测试产出 / 03～06」，改已有文档先问用户

## 本机自检

```bash
test -f ~/.cursor/skills/prd-to-testcase/SKILL.md && echo "prd-to-testcase OK"
test -f ~/.cursor/skills/qa-value-add-scan/heuristics.md && echo "qa-value-add-scan OK"
python3 ~/.cursor/skills/prd-to-testcase/scripts/csv_to_opml.py --help
```

