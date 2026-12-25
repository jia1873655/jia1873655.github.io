---
title: "Playwright UI 自动化"
description: "用可维护的定位器和可靠的等待方式，把脆弱的脚本变成稳定的回归资产。"
summary: "用可维护的定位器和可靠的等待方式，把脆弱的脚本变成稳定的回归资产。"
date: "2026-12-02"
updated: "2026-12-02"
category: "自动化"
level: "进阶"
tags: ["UI 自动化", "Playwright"]
weight: 50
---

UI 自动化最昂贵的成本，不是第一次写，而是之后维护。这份手册把稳定性的几个关键动作集中在一起：选对路径、找对元素、等对信号、隔离数据。

## 适用场景

- 核心用户旅程的重复回归，例如登录、下单、提交审批
- 需求相对稳定、环境与数据可以重复准备的功能
- 需要在浏览器层面验证跨页面、跨服务协作的场景

不适合优先自动化的场景：正在频繁改版的界面、只做一次的视觉核对、需要人工判断的探索性测试。

## 开始前准备

- 一个可重复访问的测试环境，以及专用的测试账号
- Node.js LTS
- 已有的项目安装：`npm install -D @playwright/test`，然后 `npx playwright install chromium`
- 新项目也可以从 `npm init playwright@latest` 开始

环境地址和账号信息放进环境变量或本地配置，不要提交到仓库。

## 操作步骤

1. **挑一条值得自动化的路径。** 优先高频回归、高业务价值、需求相对稳定的用户旅程。
2. **按用户看到的语义找元素。** 优先使用 `getByRole`、`getByLabel`、`getByPlaceholder`；文本不稳定时再和开发约定 `data-testid`。避免长 CSS、XPath 和 `nth-child`。
3. **让断言等待。** 使用 Playwright 的自动等待和 Web-first 断言（如 `toBeVisible`、`toHaveText`），不使用固定的 `waitForTimeout`。需要监听特定响应时，先创建 `waitForResponse`，再执行触发动作。
4. **隔离数据和登录态。** 每条用例自己创建所需数据，用唯一后缀区分；用完清理。通过 `storageState` 复用登录态，避免每条用例都从登录页开始。
5. **让失败留下证据。** 开启失败截图、trace，以及需要时的录屏；用有意义的测试名描述用户动作和结果。
6. **管理不稳定用例。** 需要重试才能通过的用例要记录原因并修复，不能让自动重试默默掩盖问题。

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

## 检查清单

- [ ] 验证的是稳定的核心路径，不是一次性细节
- [ ] 定位器优先使用角色、标签或约定的测试属性
- [ ] 没有用固定 `waitForTimeout` 猜加载时间
- [ ] 断言验证了用户可见的结果或业务状态
- [ ] 每条用例都能独立运行、重复运行
- [ ] 登录态和数据准备不会污染其他用例
- [ ] 失败时有 trace、截图或日志用于定位
- [ ] 对不稳定用例有记录、跟进和修复

## 常见坑

- 用层级很深的 CSS 或 XPath 定位，页面一调整层级就全红
- 把 `waitForTimeout` 当作通用等待方案
- 用 `networkidle` 等待带有长轮询的页面，导致超时
- 用例共享账号、订单或开关，执行顺序一变就失败
- 自动重试掩盖真实缺陷；看报告时只看最终有没有变绿
- 只断言元素出现，不断言业务结果或数据是否正确

## 相关阅读

- [让 UI 自动化更稳：从定位器和等待开始](/posts/stable-playwright-tests/)
- 相关技能：[缺陷报告](/skills/bug-report/)
