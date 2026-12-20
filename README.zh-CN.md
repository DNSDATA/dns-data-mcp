# DNS-DATA Remote MCP
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-dnsdata-dns-data-mcp-e8716375/badge.svg)](https://www.tensorblock.co/mcp/servers/github-dnsdata-dns-data-mcp-e8716375)


[English](README.md) · [使用指南](docs/SETUP.zh-CN.md) · [全部功能](https://dns-data.com/zh/features/) · [官网](https://dns-data.com/zh/) · [npm](https://www.npmjs.com/package/@dns-data/remote)

**Remote MCP：** `https://mcp.dns-data.com/mcp`  
**协议：** Streamable HTTP · **认证：** OAuth 2.0  
**Windows/macOS 启动器：** `@dns-data/remote@latest` — **0.2.93**（2026-12-19）

## 功能

- 账号认证、设备绑定、在线设备管理
- 文件及目录管理、搜索、命令、进程与服务
- 局域网设备直连文件传输
- 本地加密统一记忆、局域网同步、跨 AI 对话上下文接续
- 本地软件及 MCP 集成管理
- 用户级 MCP 用量统计（统计记录保留 7 天并自动清理）
- Telegram 账号/Bot 连接及 AI 消息操作（设备端集成）

[全部功能](https://dns-data.com/zh/features/) · [Telegram MCP](https://dns-data.com/zh/features/telegram/)

## 用户级 MCP Token 用量统计 — 2026-12-19

- **本地统计页：** 在 `http://127.0.0.1:18761/` 查看账号级 MCP 调用次数、MCP Token 估算量以及 MCP 数据筛选效率。
- **分类与时间范围：** 按可识别的 AI 客户端（ChatGPT、Gemini、Claude）及最近 5 小时、24 小时、7 天查看。
- **保留期限：** 统计记录仅保留 7 天，逾期自动删除。
- **统计口径：** MCP Token 数量根据 MCP 请求和响应数据估算，**不是** AI 平台官方计费 Token；页面不显示无法获取的 AI 模型 Token 消耗。

## MCP 工具发现升级 — 2026-12-10

![DNS-DATA MCP 升级对比图](assets/dns-data-mcp-token-optimization-20261210-zh.png)

- **工具加载：** 63 个直接工具定义 → 3 个动态调度入口（`tool_discover`、`tool_schema`、`tool_invoke`）。
- **正式目录：** 68 项工具按需发现；移除 6 个旧知识库入口，新增 11 项 Telegram 工具。
- **AI 验收：** ChatGPT、Gemini、Claude 的工具发现、Schema 和只读调用已验证。
- **初始化 Token（`o200k_base`）：** 11,062 → 554，减少 94.99%。
- **同任务对话对比（`o200k_base`，升级前 Schema 回放估算 → 升级后实际对话样本）：** ChatGPT 13,850 → 7,772（减少 43.88%）；Gemini 14,240 → 8,330（减少 41.50%）；Claude 13,581 → 7,333（减少 46.01%）。

## 安装 — Windows / macOS

**支持：** Windows 10/11 x64、macOS Apple Silicon (ARM64)。先安装 Node.js（含 npm、npx）。

```sh
npx -y @dns-data/remote@latest
```

登录账号、绑定设备，并打开启动器显示的本地管理链接；保持启动器运行。

## 连接 AI

在兼容的 AI 客户端添加 Remote MCP 地址，使用相同的 DNS-DATA 账号完成 OAuth 授权：

```text
https://mcp.dns-data.com/mcp
```

示例：**使用 DNS-DATA 列出我的在线设备。**

[接入指南](docs/SETUP.zh-CN.md) · [官网安装教程](https://dns-data.com/zh/install/)

## 发布与支持

- [npm 启动器](https://www.npmjs.com/package/@dns-data/remote) · [发布记录](RELEASES.zh-CN.md)
- [安全说明](SECURITY.md) · [联系我们](https://dns-data.com/zh/contact/) · [问题反馈](https://github.com/DNSDATA/dns-data-mcp/issues)

## 许可

本仓库公开的文档、配置示例及集成元数据采用 [MIT](LICENSE) 许可；不包含托管服务、未公开源码、单独分发的软件及用户数据的授权。

© 2026 Shenyang Youyida Network Technology Information Co., Ltd.
