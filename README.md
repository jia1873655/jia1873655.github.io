# 测试手记 · Hugo + PaperMod 个人博客

这是「测试手记」的个人博客源码。站点用 **Hugo v0.173.1** 构建，主题是 **PaperMod**，通过 GitHub Actions 自动发布到 GitHub Pages。

2026-12-25：仓库已从原来的 Node 自建静态站切换到 Hugo；原来的 4 篇测试文章、7 份技能、技能包下载和图片都保留了下来。

**线上地址：** <https://jia1873655.github.io/>

![测试手记首页预览](docs/preview.png)

## 本地预览

本机已安装 Hugo v0.173.1 和 Git for Windows。在项目目录执行：

```powershell
hugo server -D
```

打开 <http://localhost:1313/>。修改 Markdown、样式或配置后，浏览器会自动刷新。

从 GitHub 新克隆项目时，记得同时拉取 PaperMod 子模块：

```powershell
git clone --recurse-submodules https://github.com/jia1873655/jia1873655.github.io.git
cd jia1873655.github.io
hugo server -D
```

如果克隆时漏了子模块，进入项目目录执行：

```powershell
git submodule update --init --recursive
```

构建静态文件到 `public/`：

```powershell
hugo --gc --minify
```

需要重新安装工具时：

```powershell
winget install -e --id Hugo.Hugo
winget install -e --id Git.Git
```

PaperMod 要求 Hugo ≥ v0.158；本项目固定使用 v0.173.1（与 `.github/workflows/hugo.yaml` 里的 `HUGO_VERSION` 一致）。

## 目录结构

```text
.
├── hugo.toml                         # 站点、菜单、PaperMod、搜索配置
├── archetypes/
│   ├── default.md                    # hugo new content 的文章模板
│   └── skills.md                     # hugo new content 的技能模板
├── content/
│   ├── posts/                        # 测试文章（4 篇）
│   ├── skills/                       # 测试技能（7 份）
│   ├── about.md                      # 关于页
│   ├── search.md                     # 搜索页
│   └── tags/_index.md                # 标签索引页
├── assets/css/extended/custom.css    # 品牌色、首页 Hero、技能卡片、提示框样式
├── layouts/
│   ├── _partials/home_info.html      # 首页 Hero：标题、数据统计、检查清单卡片
│   ├── skills/list.html              # 技能库卡片列表（分类 / 难度 / 更新时间）
│   └── shortcodes/callout.html       # Markdown 里的提示框 shortcode
├── static/
│   ├── favicon.svg
│   └── downloads/                    # 可下载的技能包、脚本、辅助文档
├── themes/PaperMod                   # 主题（Git submodule，不要直接修改）
├── docs/preview.png                  # README 预览图
└── .github/workflows/hugo.yaml       # 自动部署工作流
```

## 写一篇新文章

在项目根目录执行：

```powershell
hugo new content content/posts/my-first-note.md
```

会由 `archetypes/default.md` 生成一个草稿。编辑开头的 front matter：

```yaml
---
title: "新文章标题"
description: "用一两句话说明这篇文章解决什么问题。"
summary: "列表页显示的摘要。"
date: "2026-12-26"
category: "测试设计"
tags: ["测试设计", "用例设计"]
draft: false
---
```

- 把 `draft: true` 改成 `draft: false` 才会发布；本地用 `hugo server -D` 可以预览草稿。
- 文件名使用小写英文、数字和连字符；文件名决定文章地址，例如 `my-first-note.md` → `/posts/my-first-note/`。
- 正文用 `##` / `###` 写小节，HTML 会按 `hugo.toml` 的配置生成目录。
- 图片放到 `static/images/`，正文用 `![说明](/images/example.png)` 引用。
- 站内链接写成 `/posts/.../`、`/skills/.../` 这样的根路径。

### 提示框

旧站使用的 `> [!TIP]` 语法已迁移成下面的 Hugo shortcode；以后写新文章时也使用 shortcode：

```markdown
{{< callout type="tip" title="提示" >}}
这里是提示内容，支持 **加粗**、`行内代码` 和 [链接](/posts/)。
{{< /callout >}}
```

`type` 可用 `note`、`tip`、`important`、`warning`、`caution`；`title` 是提示框左上角文字。样式在 `assets/css/extended/custom.css`。

## 添加一份测试技能

```powershell
hugo new content content/skills/my-skill.md
```

会由 `archetypes/skills.md` 生成模板。技能页使用这些字段：

| 字段 | 说明 |
| --- | --- |
| `title` | 技能名称 |
| `description` / `summary` | 简介；分别用于详情页和列表卡片 |
| `date` / `updated` | 日期，格式 `YYYY-MM-DD` |
| `category` | 分类，例如 `测试设计`、`自动化` |
| `level` | 难度，例如 `基础`、`进阶` |
| `tags` | 标签数组 |
| `weight` | 排序权重，数字越小越靠前（可选） |
| `draft` | `true` 为草稿 |

技能自动出现在 `/skills/` 并在 `/index.json` 中进入站内搜索，不需要手动改菜单或列表。

推荐正文结构：适用场景 → 操作步骤 → 检查清单 → 最小模板 → 常见坑 → 相关阅读。任务清单可以直接写 `- [ ] 检查项`。

### 已有技能包

`static/downloads/prd-to-testcase-skill-20261023.zip` 是完整可安装的 Agent Skill 包；解压后的原始文件也放在 `static/downloads/prd-to-testcase-skill-20261023/`。相关页面：

- `/skills/prd-to-testcase/`
- `/skills/qa-value-add-scan/`
- `/skills/feishu-wiki-publish/`

## 修改、删除与发布

文章和技能都是 `content/` 下的普通 Markdown 文件：

- **编辑**：改本地文件，或在文章页点「在 GitHub 编辑」（会自动打开 GitHub 上对应文件的编辑页）。
- **新增**：在 GitHub 的 `content/posts/` 或 `content/skills/` 目录里点 **Add file → Create new file**，或本地用 `hugo new content` 生成。
- **删除**：在 GitHub 上打开对应 `.md` 文件 → 右上角 `…` → **Delete file** → Commit changes。

推送到 `main` 分支后，`.github/workflows/hugo.yaml` 会自动构建并部署，通常一两分钟生效。首次使用前，仓库 **Settings → Pages → Source** 需要选择 **GitHub Actions**（当前仓库已经设置好）。

工作流来自 [Hugo 官方文档](https://gohugo.io/host-and-deploy/deploy-to-github-pages/) 的 GitHub Pages 模板，已把 `TZ` 改为 `Asia/Shanghai`，并包含 `submodules: recursive` 和完整构建缓存步骤。

## 自定义外观

- 站点名称、简介、菜单、作者、搜索、编辑链接：`hugo.toml`
- 品牌色、字体、提示框样式：`assets/css/extended/custom.css`
- 首页 Hero / 检查清单卡片：`layouts/_partials/home_info.html`
- 技能库卡片模板：`layouts/skills/list.html`
- 提示框渲染：`layouts/shortcodes/callout.html`
- PaperMod 的模板和主题文件在 `themes/PaperMod`，属于 Git submodule；升级主题时用 `git submodule update --remote themes/PaperMod`，不要直接改它，以免更新时被覆盖。

## 常见问题

- **文章在线上不显示**：检查 `draft` 是不是 `true`，以及是否推送到了 `main` 分支。
- **`themes/PaperMod` 是空的**：执行 `git submodule update --init --recursive`。
- **GitHub Actions 没触发**：确认本地分支叫 `main`，且推送的是这个分支。
- **页面样式丢失或 URL 不对**：检查 `hugo.toml` 的 `baseURL` 是否是 `https://jia1873655.github.io/`。
- **拉取或访问慢**：先排查本机网络/代理；`github.io` 在国内的连通性也可能波动。
- **使用 `hugo new content` 后文件是草稿**：这是正常行为；把生成的 `draft: true` 改成 `false` 再发布。

## 许可

文章和技能内容归作者所有；PaperMod 主题使用其自身的 MIT 许可。
