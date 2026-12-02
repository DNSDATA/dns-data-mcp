# DNS-DATA Remote MCP

**Let your AI assistant work with your own Windows or macOS computer—not just answer questions.**

[![AllMCPs Verified](https://allmcps.com/api/badge/dns-data-remote-mcp)](https://allmcps.com/mcp/dns-data-remote-mcp?verify=3e4e5da3-d2b9-4826-8216-96d432a869f6)
[![Listed on mcpservers.org](https://mcpservers.org/badge.svg)](https://mcpservers.org/servers/dnsdata/dns-data-mcp)

[简体中文](README.zh-CN.md) · **[Windows desktop client](windows-client/README.md)** · [All releases](RELEASES.md) · [Official website](https://dns-data.com/) · [Monthly Free allowance](#free-monthly-allowance) · [Setup guide](docs/SETUP.md) · [npm launcher](https://www.npmjs.com/package/@dns-data/remote)

DNS-DATA is a hosted **remote Model Context Protocol (MCP)** service. Connect a compatible AI client to computers you have registered and authorized. From your AI conversation, you can inspect systems, work with files, run supported commands, and automate your own workflows.

**Remote MCP URL:** `https://mcp.dns-data.com/mcp`  
**Transport:** Streamable HTTP · **Sign-in:** OAuth 2.0  
**Device launcher:** `@dns-data/remote@latest` (current stable release: `0.2.7`)

**Latest npm launcher (2026-12-02):** Run `npx -y @dns-data/remote@latest` to use version `0.2.7`. The supported Windows/macOS launchers can create or update a desktop shortcut during a normal start. Existing device pairings are preserved. The internal Runtime identifier `dnsdata-native-0.2.1` is independent of the npm launcher version.

**Directory / integration note:** DNS-DATA is a **hosted Streamable HTTP MCP service** with **OAuth 2.0**. This public repository provides integration documentation and metadata; the hosted backend is proprietary. The `npx` launcher connects a user's explicitly paired computer to DNS-DATA—it is **not** the MCP URL entered in an AI client. **Directory verification:** The device launcher only supports Windows x64 and macOS Apple Silicon; attempting `npx -y @dns-data/remote@latest` on a Linux-based directory checker will return an unsupported-platform error. Verify this hosted service via its Streamable HTTP MCP endpoint and OAuth flow instead of treating a Linux launcher failure as MCP downtime. Review [setup](docs/SETUP.md), [security](SECURITY.md), and the [official website](https://dns-data.com/) for configuration and access requirements.


> **Free monthly allowance:** 1 registered computer and **10,000 DNS-DATA MCP tool calls each month**. The allowance automatically resets for the next month (00:00 UTC on the 1st). [Set up DNS-DATA →](docs/SETUP.md)

## Product downloads
**Related releases:** [Windows desktop v0.1.85](windows-client/README.md) ⇄ [MCP/npm launcher 0.2.7](docs/SETUP.md) · [npm package](https://www.npmjs.com/package/@dns-data/remote) · [Original GitHub integration Release v0.2.1](https://github.com/DNSDATA/dns-data-mcp/releases/tag/v0.2.1) · [All releases](RELEASES.md).


DNS-DATA's **Windows desktop user client** has its own installation guide, version history, and download link. It is separate from the hosted Remote MCP endpoint and the `@dns-data/remote` npm launcher.

| Product | Release line | Where to get it |
| --- | --- | --- |
| **[Windows desktop user client](windows-client/README.md)** (Windows 10/11 x64) | **v0.1.85** | [Official Windows download](https://dns-data.com/en/download/) · [Direct latest EXE](https://dns-data.com/console/api/v1/desktop-releases/download/active) |
| Remote MCP / npm launcher | `@dns-data/remote` **0.2.7** | [npm package](https://www.npmjs.com/package/@dns-data/remote) · [MCP setup](docs/SETUP.md) |

**Windows MCP Services:** The desktop client includes a graphical manager for detecting and connecting local MCP-capable software (for example ComfyUI, Blender, DaVinci Resolve, OBS and Office). **Scan**, **Quick connect**, registry search and per-integration controls are described with an actual screenshot in the [Windows client guide](windows-client/README.md#mcp-services--discover-and-connect-windows-software).

**[All DNS-DATA release lines](RELEASES.md)** · [GitHub Releases](https://github.com/DNSDATA/dns-data-mcp/releases). Windows app builds are hosted on the official DNS-DATA website, not in this documentation repository.

## See what your AI can do

| Use case | Example request |
| --- | --- |
| Inspect your computer | “List my connected computers and check which ones are online.” |
| Work with files | “Show me the files in my project folder and summarize the README.” |
| Troubleshoot | “Check the running services and help diagnose why my development app stopped.” |
| Develop and automate | “Inspect the project, propose a change, and run the approved build command.” |
| Inspect your registered device | “On my connected computer, check running processes and report any unexpected errors.” |

Commands, file access, and privileged operations depend on the connected client's capabilities and the permissions granted on the selected device. **Review AI-proposed commands before allowing destructive or sensitive changes.** See [more practical examples](docs/USE-CASES.md).

## Connect in three steps

**1. Start DNS-DATA on the computer you want to use.** Install Node.js 18+ on a supported **Windows x64** or **macOS Apple Silicon** device, then run:

```bash
npx -y @dns-data/remote@latest
```

Sign in or register, follow the device pairing instructions, and confirm that the pairing code and computer details match. Keep the launcher window open while working; closing it disconnects the device.

**2. Add DNS-DATA to a compatible AI client.** In the client's remote MCP / Streamable HTTP settings, use:

```text
https://mcp.dns-data.com/mcp
```

Approve DNS-DATA OAuth authorization. The client may support automatic OAuth registration; setup details differ between ChatGPT, Claude, Gemini and other MCP-capable applications.

**3. Try a safe first request:**

> Use DNS-DATA to list my registered devices and tell me which are online.

Then select an online device before asking the AI to perform an authorized operation. [Full setup instructions →](docs/SETUP.md)

## Free monthly allowance

The **Free** tier includes:

- **1 registered Windows or macOS computer**.
- **10,000 DNS-DATA MCP tool calls each calendar month**.
- **Automatic allowance reset next month**, at 00:00 UTC on the 1st.

With launcher version `0.2.4` or newer, exhausted Free quota triggers a bilingual notice in the running device launcher and opens the official [DNS-DATA Android app on Google Play](https://play.google.com/store/apps/details?id=com.dnsdata.remote) for an optional subscription. Quota-limited calls can also resume after the next month's reset. Your DNS-DATA tool-call allowance does not increase the message, token or billing limits imposed by an AI provider.

[Try the Free tier: setup guide →](docs/SETUP.md)

## How access is controlled

- You sign in to your own DNS-DATA account and authorize the AI client through OAuth.
- Each target computer must be separately paired and registered to that account; an OAuth connection alone does not grant device access.
- The device-side runtime initiates the connection, so the standard workflow does not require exposing an inbound port on the computer.
- Operations are available only when the authorized device is online and the account's entitlements permit them.
- You can disconnect the runtime or unbind a registered device through the user console.

**Important:** An AI with terminal or file-writing access can make consequential changes. Only use computers you own or are authorized to administer; protect account credentials; verify commands and tool access. See [Security](SECURITY.md).

## Docs, integrations, and help

- [Detailed setup](docs/SETUP.md) · [中文接入教程](docs/SETUP.zh-CN.md)
- [Use cases](docs/USE-CASES.md) · [中文实例](docs/USE-CASES.zh-CN.md)
- [Troubleshooting and FAQ](docs/FAQ.md)
- [Verified Glama remote connector](https://glama.ai/mcp/connectors/com.dns-data.mcp/dns-data-remote) · [Glama GitHub repository listing](https://glama.ai/mcp/servers/DNSDATA/dns-data-mcp). Both directory entries refer to the same hosted DNS-DATA MCP endpoint.
- [MCP server metadata](server.json) · [Remote MCP example](.mcp.json) · [Gemini extension manifest](gemini-extension.json)
- [Official website](https://dns-data.com/) · [Contact/support](https://dns-data.com/en/contact/) · [Report a documentation issue](https://github.com/DNSDATA/dns-data-mcp/issues)

Publishing a manifest in this repository **does not automatically publish DNS-DATA to an MCP Registry or AI marketplace**.

## License and source availability

**Files published in this public repository**—documentation, configuration examples, and integration metadata—are made available under the [MIT License](LICENSE). Reuse of these files is permitted under that license, including its requirement to preserve the copyright and permission notice.

**Not covered by this repository's license:** the hosted DNS-DATA service, its proprietary backend and unpublished source code, private server configuration, user data, and any software or packages distributed separately from this repository. Those components remain subject to their own terms and are not released by licensing the files here. The DNS-DATA name and logos are not granted as trademarks under the MIT License.

Never share passwords, access tokens, pairing codes, private device information, or sensitive logs in issues.

© 2026 Shenyang Youyida Network Technology Information Co., Ltd. Public repository materials licensed as stated above; all rights reserved in proprietary components.
