# Security Policy

## 范围

本 monorepo 为 **文档型 Agent Skill 集合**，不含服务端运行时。主要风险是 **误提交机密** 或在 Issue/PR 中粘贴真实令牌与未脱敏业务数据。

## 请勿提交或公开分享

| 类别 | 说明 |
|------|------|
| API / 模型 / 数据库密钥 | 见 [prd-to-dev-spec/SECURITY.md](prd-to-dev-spec/SECURITY.md)、[engineering-delivery/SECURITY.md](engineering-delivery/SECURITY.md) |
| 业务与客户机密 | 见 [requirements-to-prd/SECURITY.md](requirements-to-prd/SECURITY.md) |
| 原型截图、测试账号与内部链接 | 见 [interactive-prototyping/SECURITY.md](interactive-prototyping/SECURITY.md) |
| 本地覆盖 | `*.local.md`、`.env*` — 已在 [.gitignore](.gitignore) 忽略 |

## 各技能细则

- [requirements-to-prd/SECURITY.md](requirements-to-prd/SECURITY.md) — 需求/PRD 阶段
- [interactive-prototyping/SECURITY.md](interactive-prototyping/SECURITY.md) — 原型、截图、测试账号与内部链接
- [prd-to-dev-spec/SECURITY.md](prd-to-dev-spec/SECURITY.md) — 开发说明与脚本草案
- [engineering-delivery/SECURITY.md](engineering-delivery/SECURITY.md) — 分工、DB 脚本、AI 任务卡边界

## 报告安全问题

若仓库历史中含有效密钥，或技能说明鼓励不安全做法，请 **不要** 在公开 Issue 粘贴完整机密。优先使用 GitHub 的 [Private vulnerability reporting](https://github.com/Lucky2024-pllove/product-to-delivery-lifecycle-skills/security/advisories/new)；若该入口不可用，请通过维护者的 GitHub 资料页私下联系。报告中只提供复现所需的最少信息，并先对令牌、客户数据和内部地址脱敏。
