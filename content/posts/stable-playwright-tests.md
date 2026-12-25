---
title: "让 UI 自动化更稳：从定位器和等待开始"
description: "UI 自动化脚本总是莫名其妙变红？大部分“不稳定”都来自定位方式、等待策略和共享数据。"
summary: "UI 自动化脚本总是莫名其妙变红？大部分“不稳定”都来自定位方式、等待策略和共享数据。"
date: "2026-12-02"
category: "自动化"
tags: ["UI 自动化", "Playwright", "工程实践"]
---

UI 自动化最让人失去耐心的，不是写第一支用例，而是第二天它莫名其妙地红了。大多数“不稳定”并非浏览器随机出错，而是脚本依赖了容易变化的页面结构、动画时序或共享数据。

先接受一个现实：我们不追求“永远不失败”，而是让失败**有原因、可复现、值得修**。下面三件事，是把脚本变稳的起点。

## 先挑值得自动化的路径

不是所有检查都适合 UI 自动化。优先挑高频回归、业务价值高、需求相对稳定的用户旅程，例如登录、提交订单、创建核心记录。一次性的视觉检查、正在快速改版的页面，先交给手动探索更划算。

当一条路径被自动化以后，它就应该成为团队的回归资产：能被任何人重复运行，也能在失败时给出清楚的现象。

## 定位器：按用户看到的方式找元素

选择定位器时，我会按这个顺序考虑：

1. `getByRole`：按钮、链接、标题、对话框，配合可访问名称定位
2. `getByLabel`、`getByPlaceholder`：表单字段
3. `getByText`：稳定、唯一的可见文本
4. `data-testid`：当语义与文本都不够稳定时，和开发约定使用

尽量避免长串 CSS、XPath，以及依赖 `nth-child` 的层级选择。它们描述的是“元素长在哪里”，而不是“用户看到了什么”。

```js
// 不推荐：层级稍变就失效
await page.locator('.form > div:nth-child(3) > button').click();

// 推荐：可访问角色 + 名称
await page.getByRole('button', { name: '保存' }).click();
```

## 等待：让框架等，而不是你猜

Playwright 的定位器操作会自动等待元素可操作；Web-first 断言会反复检查直到超时。所以第一选择是它自带的等待和断言，而不是自己猜一个 `waitForTimeout(2000)`。

```js
// 让断言等到条件成立
await expect(page.getByText('已保存')).toBeVisible();
await expect(page.getByRole('link', { name: '登录：密码错误提示' })).toBeVisible();
```

遇到需要等待接口结果的场景，可以先建立具体的响应等待，再点击按钮：

```js
const responsePromise = page.waitForResponse(
  (response) => response.url().endsWith('/api/cases') && response.request().method() === 'POST',
);
await page.getByRole('button', { name: '保存' }).click();
const response = await responsePromise;
expect(response.status()).toBe(201);
```

弹出新窗口或下载文件时，用 `Promise.all` 同时等待事件和触发动作。不要等 `networkidle` 作为通用方案，长轮询和实时连接会让它一直不空闲。

## 隔离数据和登录态

测试之间互相依赖，是 flaky 的常见来源。与其调试“为什么单独跑能过”，不如一开始就让每条用例自己准备所需数据。

- 用专门的测试账号，通过 API 或夹具准备账号和数据
- 给每次运行的数据加唯一后缀，结束后清理
- 每条用例能单独运行、重复运行，也能和其他用例并行
- 用 `storageState` 保存并复用登录态，不需要每条用例都从登录页开始
- 敏感 token 通过环境变量或本地配置注入，不提交到仓库

## 让失败可诊断

稳定的测试不只是少失败，还要在失败时留下足够的信息。先开启失败截图、视频和 trace；在本地重跑一条失败用例，查看失败前后的动作、请求和页面快照。

```js
// playwright.config.js 的 use 示例
use: {
  baseURL: process.env.BASE_URL || 'http://localhost:3000',
  trace: 'on-first-retry',
  screenshot: 'only-on-failure',
  video: 'retain-on-failure',
}
```

如果一条用例需要靠自动重试才能通过，把它当成待调查的信号，而不是“已经修好了”。重试可以防止公告牌式的假红，但不应该掩盖问题。

## 一个最小示例

```js
import { test, expect } from '@playwright/test';

test('创建一条测试用例', async ({ page }) => {
  await page.goto('/projects/demo');
  await page.getByRole('button', { name: '新建用例' }).click();
  await page.getByLabel('用例标题').fill('登录：密码错误提示');
  await page.getByRole('button', { name: '保存' }).click();

  await expect(page.getByText('已保存')).toBeVisible();
  await expect(page.getByRole('link', { name: '登录：密码错误提示' })).toBeVisible();
});
```

这里的步骤只是示意，真实项目里还要处理测试数据、清理和页面差异。重要的是结构：用用户可理解的方式定位，用可观察的状态断言，不把等待写死。

## 稳定性的检查清单

- [ ] 这条用例验证的是稳定的核心用户路径
- [ ] 定位器优先使用角色、标签或稳定的测试属性
- [ ] 没有用固定 `waitForTimeout` 等待页面状态
- [ ] 断言检查了用户可见的结果或业务状态
- [ ] 用例数据和登录态不依赖其他用例
- [ ] 失败时有截图、trace、日志等可诊断信息
- [ ] 对需要重试才能通过的用例有记录和跟进

{{< callout type="tip" title="提示" >}}
每次想加一个固定等待前，先问自己：我到底在等什么信号？这个信号能不能用页面状态、网络响应或断言来表达？
{{< /callout >}}


把操作步骤整理成随时可翻的手册：[Playwright UI 自动化](/skills/playwright-ui-automation/)。
