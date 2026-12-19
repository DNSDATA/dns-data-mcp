# DNS-DATA — Releases

[简体中文](RELEASES.zh-CN.md) · [Repository](README.md)

## Per-account MCP usage analytics — 2026-12-19

- Account-level MCP call counts, estimated MCP token usage, and data-filtering efficiency in the local management page (`127.0.0.1:18761`).
- AI-client breakdown (where attributable) and 5-hour, 24-hour, 7-day views.
- Automatic deletion of usage records after 7 days.
- MCP token values are estimates; unavailable AI-model token counts are not shown.

## MCP tool discovery upgrade — 2026-12-10

![DNS-DATA MCP upgrade comparison](assets/dns-data-mcp-token-optimization-20261210-en.png)

- **Tool loading:** 63 direct tool definitions → 3 dynamic dispatchers (`tool_discover`, `tool_schema`, `tool_invoke`).
- **Production catalog:** 68 on-demand tools; 6 retired knowledge-base tools removed; 11 Telegram tools added.
- **AI clients verified:** ChatGPT, Gemini and Claude — discovery, schema and read-only invocation.
- **Initialization tokens (`o200k_base`):** 11,062 → 554 (−94.99%).
- **Same-task conversation comparison (`o200k_base`, pre-upgrade schema replay → post-upgrade observed sample):** ChatGPT 13,850 → 7,772 (−43.88%); Gemini 14,240 → 8,330 (−41.50%); Claude 13,581 → 7,333 (−46.01%).

| Component | Current release | Link |
| --- | --- | --- |
| Windows x64 / macOS Apple Silicon npm launcher | **0.2.93** · 2026-12-19 | [@dns-data/remote](https://www.npmjs.com/package/@dns-data/remote) |
| Hosted Remote MCP | Streamable HTTP + OAuth 2.0 | `https://mcp.dns-data.com/mcp` |
| GitHub integration metadata | v0.2.1 | [GitHub Releases](https://github.com/DNSDATA/dns-data-mcp/releases) |

```sh
npx -y @dns-data/remote@latest
```

[Installation](https://dns-data.com/en/install/) · [Setup](docs/SETUP.md) · [Features](https://dns-data.com/en/features/)
