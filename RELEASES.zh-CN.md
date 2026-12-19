# DNS-DATA — 发布版本

[English](RELEASES.md) · [仓库首页](README.zh-CN.md)

## 用户级 MCP Token 用量统计 — 2026-12-19

- 本地管理页（`127.0.0.1:18761`）新增账号级 MCP 调用次数、Token 估算量和数据筛选效率。
- 按可识别的 AI 客户端分类，支持最近 5 小时、24 小时及 7 天查看。
- 统计记录保留 7 天，到期自动删除。
- MCP Token 属估算数据；无法获取的 AI 模型 Token 不显示。

## MCP 工具发现升级 — 2026-12-10

![DNS-DATA MCP 升级对比图](assets/dns-data-mcp-token-optimization-20261210-zh.png)

- **工具加载：** 63 个直接工具定义 → 3 个动态调度入口（`tool_discover`、`tool_schema`、`tool_invoke`）。
- **正式目录：** 68 项工具按需发现；移除 6 个旧知识库入口，新增 11 项 Telegram 工具。
- **AI 验收：** ChatGPT、Gemini、Claude 的工具发现、Schema 和只读调用已验证。
- **初始化 Token（`o200k_base`）：** 11,062 → 554，减少 94.99%。
- **同任务对话对比（`o200k_base`，升级前 Schema 回放估算 → 升级后实际对话样本）：** ChatGPT 13,850 → 7,772（减少 43.88%）；Gemini 14,240 → 8,330（减少 41.50%）；Claude 13,581 → 7,333（减少 46.01%）。

| 组件 | 当前版本 | 地址 |
| --- | --- | --- |
| Windows x64 / macOS Apple Silicon npm 启动器 | **0.2.93** · 2026-12-19 | [@dns-data/remote](https://www.npmjs.com/package/@dns-data/remote) |
| 托管 Remote MCP 服务 | Streamable HTTP + OAuth 2.0 | `https://mcp.dns-data.com/mcp` |
| GitHub 集成元数据 | v0.2.1 | [GitHub Releases](https://github.com/DNSDATA/dns-data-mcp/releases) |

```sh
npx -y @dns-data/remote@latest
```

[安装](https://dns-data.com/zh/install/) · [接入指南](docs/SETUP.zh-CN.md) · [全部功能](https://dns-data.com/zh/features/)
