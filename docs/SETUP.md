# DNS-DATA Remote — Setup Guide

[中文说明](../README.zh-CN.md) | [Overview](../README.md)

## Requirements

- DNS-DATA account on https://dns-data.com/
- A Windows x64 or macOS Apple Silicon computer you own or are authorized to access
- Node.js 18 or newer **when using the npm launcher** (not required for the separate Windows desktop EXE)
- A compatible AI client that supports remote MCP over Streamable HTTP and OAuth

## Windows desktop user client
**Release navigation:** [MCP/npm launcher 0.2.7](https://www.npmjs.com/package/@dns-data/remote) · [Original GitHub Release v0.2.1](https://github.com/DNSDATA/dns-data-mcp/releases/tag/v0.2.1) ⇄ [Windows desktop client v0.1.85](../windows-client/README.md) · [All releases](../RELEASES.md).


For Windows 10/11 x64, you can use the standalone graphical [DNS-DATA Windows user client](../windows-client/README.md) instead of the npm launcher. It has separate version numbering, device-pairing controls, an optional Windows logon auto-start toggle (disabled by default), and [MCP Services](../windows-client/README.md#mcp-services--discover-and-connect-windows-software) for scanning and connecting supported local software integrations.

[Windows download](https://dns-data.com/en/download/) · [All releases](../RELEASES.md)

## Connect a computer using the npm launcher

1. Open PowerShell (Windows) or Terminal (macOS).
2. Run:

   ```bash
   npx -y @dns-data/remote@latest
   ```

3. If prompted, sign in with your existing account and complete the browser-based device pairing confirmation.
4. Keep the launcher running to make the computer available. Closing its window takes the device offline.

The `@latest` tag currently resolves to stable release `0.2.7`. When Free quota is exhausted, the running launcher provides a bilingual notification and opens the [official Android app on Google Play](https://play.google.com/store/apps/details?id=com.dnsdata.remote) for optional subscription. The monthly allowance also resets automatically.

The launcher is the **device-side connector**, not the hosted MCP endpoint. No public IP address or incoming port forwarding is required for the standard workflow.

## Connect an AI client

In your AI client's remote MCP connector settings, enter:

- **Name:** `DNS-DATA`
- **URL:** `https://mcp.dns-data.com/mcp`
- **Transport:** Streamable HTTP / HTTP, if selectable
- **Authentication:** OAuth sign-in
- **OAuth client registration:** Automatic/DCR, if offered

When the DNS-DATA sign-in page opens, authenticate using your registered account and approve access. A client OAuth identity is separate from the user's registered device entitlement.

After connecting, start with a device-list request. Confirm the target device is online before asking the AI to perform file or system operations.

### Example remote MCP configuration

```json
{
  "mcpServers": {
    "dns-data": {
      "type": "http",
      "url": "https://mcp.dns-data.com/mcp"
    }
  }
}
```

AI applications differ in the supported connector UI and configuration syntax. Use each client's official instructions when the example is not directly accepted.

## Safety

- Only bind computers you own or have permission to administer.
- Protect your DNS-DATA account and approve OAuth authorization requests deliberately.
- Disconnect the device service when remote access is no longer required.
- Do not paste passwords, bearer tokens, private keys, or pairing codes into public issues.
