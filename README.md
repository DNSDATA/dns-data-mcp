# DNS-DATA Remote MCP
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-dnsdata-dns-data-mcp-e8716375/badge.svg)](https://www.tensorblock.co/mcp/servers/github-dnsdata-dns-data-mcp-e8716375)


[简体中文](README.zh-CN.md) · [Setup](docs/SETUP.md) · [Features](https://dns-data.com/en/features/) · [Website](https://dns-data.com/en/) · [npm](https://www.npmjs.com/package/@dns-data/remote)

**Remote MCP:** `https://mcp.dns-data.com/mcp`  
**Transport:** Streamable HTTP · **Authentication:** OAuth 2.0  
**Windows/macOS launcher:** `@dns-data/remote@latest` — **0.2.93** (December 19, 2026)

## Features

- Account authentication, device pairing, online device management
- File and directory operations, searching, commands, processes and services
- LAN direct device-to-device transfers
- Encrypted local unified memory, LAN memory synchronization and AI conversation context continuation
- Local software and MCP integration management
- Per-account MCP usage analytics with 7-day automatic data retention
- Telegram account/Bot connection and AI messaging operations (device-side integration)

[Browse all features](https://dns-data.com/en/features/) · [Telegram integration](https://dns-data.com/en/features/telegram/)

## Per-account MCP usage analytics — 2026-12-19

- **Local dashboard:** View account-level MCP call counts, estimated MCP token usage, and MCP data-filtering efficiency at `http://127.0.0.1:18761/`.
- **Breakdowns:** View usage by AI client (ChatGPT, Gemini, Claude where identifiable) and by time range (5 hours, 24 hours, 7 days).
- **Retention:** Usage records are automatically deleted after 7 days.
- **Measurement:** MCP token counts are estimates derived from MCP traffic, **not** official AI-provider billing totals. AI-model token consumption is not displayed.

## MCP tool discovery upgrade — 2026-12-10

![DNS-DATA MCP upgrade comparison](assets/dns-data-mcp-token-optimization-20261210-en.png)

- **Tool loading:** 63 direct tool definitions → 3 dynamic dispatchers (`tool_discover`, `tool_schema`, `tool_invoke`).
- **Production catalog:** 68 on-demand tools; 6 retired knowledge-base tools removed; 11 Telegram tools added.
- **AI clients verified:** ChatGPT, Gemini and Claude — discovery, schema and read-only invocation.
- **Initialization tokens (`o200k_base`):** 11,062 → 554 (−94.99%).
- **Same-task conversation comparison (`o200k_base`, pre-upgrade schema replay → post-upgrade observed sample):** ChatGPT 13,850 → 7,772 (−43.88%); Gemini 14,240 → 8,330 (−41.50%); Claude 13,581 → 7,333 (−46.01%).

## Install — Windows & macOS

**Supported:** Windows 10/11 x64; macOS Apple Silicon (ARM64). Install Node.js with npm and npx.

```sh
npx -y @dns-data/remote@latest
```

Sign in, pair the device if prompted, and open the local management URL displayed by the launcher. Keep the launcher running.

## Connect AI

In a compatible AI client, add the following Remote MCP address and complete OAuth authorization using the same DNS-DATA account:

```text
https://mcp.dns-data.com/mcp
```

Ask AI: **Use DNS-DATA to list my online devices.**

[Full setup guide](docs/SETUP.md) · [Official installation guide](https://dns-data.com/en/install/)

## Releases and support

- [npm launcher](https://www.npmjs.com/package/@dns-data/remote) · [Release index](RELEASES.md)
- [Security](SECURITY.md) · [Support](https://dns-data.com/en/contact/) · [Issues](https://github.com/DNSDATA/dns-data-mcp/issues)

## License

The published repository documents, examples and integration metadata are licensed under [MIT](LICENSE). DNS-DATA's hosted backend, unpublished source code, device software, credentials and user data are not licensed by this repository.

© 2026 Shenyang Youyida Network Technology Information Co., Ltd.
