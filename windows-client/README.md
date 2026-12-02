# DNS-DATA Windows desktop user client

**Standalone Windows user application** · Windows 10/11 (x64) · **v0.1.85** · Updated December 2, 2026

[简体中文](README.zh-CN.md) · **[All DNS-DATA releases](../RELEASES.md)** · [Official Windows download page](https://dns-data.com/en/download/) · [GitHub Releases overview](https://github.com/DNSDATA/dns-data-mcp/releases)

DNS-DATA Windows is a separate graphical **user-side application** for connecting a Windows computer to the DNS-DATA Remote MCP service. You can use it without the command-line npm launcher. It is **not** the MCP server and does not expose an independent public MCP endpoint.

## What the Windows user client does

The DNS-DATA Windows user client provides a graphical way to connect a Windows 10/11 computer to the hosted DNS-DATA Remote MCP service, without installing Node.js or launching a command-line tool. It is intended for Windows users who want straightforward device and connection management and controlled access from compatible AI assistants.

Main capabilities:

- **Account and device pairing:** Sign in and complete device registration and identity verification.
- **Service controls:** Start, stop, or restart the MCP connection using the application interface.
- **MCP Services:** Scan for supported local software, discover tool interfaces, search the registry, and manage Quick connect / Enable / Disable / Remove for integrations.
- **AI-assisted computer access:** With appropriate authorization and device permissions, compatible AI clients can inspect system information, work with files, and execute supported commands.
- **Optional Windows auto-start:** Turn on or off automatic startup after Windows sign-in; disabled by default.
- **In-app updates:** Version checking, parallel HTTP range downloads, resume support, and SHA-256 verification.
- **Access controls:** Existing account authentication, device binding, and permission checks remain in effect.

The Windows graphical client and the MCP/npm command-line launcher connect to the same hosted Remote MCP service, but serve different users and have separate version numbers.


## MCP Services — discover and connect Windows software

![DNS-DATA MCP Services on Windows, showing configured software integrations, transport types, and discovered MCP tools](images/mcp-services.webp)

*Example from an actual Windows client. The screenshot shows 18 configured services. The number of available integrations and tools varies by computer. “MCP tools discovered (N)” means tool interfaces were discovered, **not** that all tools were individually tested or that every application is ready to run.*

The **MCP Services** window centralizes the integrations that let compatible AI assistants work with locally installed applications and developer tools.

- **Scan** to refresh detection of supported local software and MCP integrations. Use the **Installed locally** filter and search field to find an entry.
- **Quick connect** to configure the selected integration. Some applications require a running local service, application-specific settings, or additional dependencies; follow the instructions shown by the client.
- **Registry search** to explore MCP listings; **Add custom** for user-supplied integrations.
- **Enable / Disable** and **Remove** to manage configured entries.
- **Software / service**, **Source**, **Transport**, and **Status** columns show the integration identity, whether it is categorized as Official / Community / Reference, whether it uses `stdio` / `http`, and the number of discovered tool interfaces.

The screenshot includes **ComfyUI, Blender, DaVinci Resolve Studio, OBS Studio, Chrome DevTools, Playwright, Microsoft Word/Excel/PowerPoint, Git, and database tools**, among others. A discovered entry is not a guarantee that the software is installed or that a specific operation succeeds. Run a real tool call in your AI client to verify each integration.

**Suggested workflow:** Open **MCP Services** → select **Installed locally** → **Scan** → choose a software integration → **Quick connect** → confirm discovery and test a real tool in your connected AI client. This feature manages local software integrations; DNS-DATA device binding, hosted MCP access, and account entitlements remain separate.

## Download
**Related releases:** [MCP/npm launcher 0.2.7](../docs/SETUP.md) · [npm package](https://www.npmjs.com/package/@dns-data/remote) · [Original GitHub integration Release v0.2.1](https://github.com/DNSDATA/dns-data-mcp/releases/tag/v0.2.1) · [All DNS-DATA releases](../RELEASES.md). These are separate releases, not Windows EXE versions.


**[Download the latest active Windows EXE](https://dns-data.com/console/api/v1/desktop-releases/download/active)** · [Official checksum (SHA-256)](https://dns-data.com/console/api/v1/desktop-releases/checksum/active)

The links above always follow the version **enabled** in DNS-DATA's official release manager. The version-specific [v0.1.85 download](https://dns-data.com/console/api/v1/desktop-releases/download/0.1.85) works only while that version remains enabled. Use the "active" link for a permanent current-version address.

## How to use it

1. Download the EXE from the official website and start it on Windows 10/11 x64.
2. Sign in to DNS-DATA and complete the required device pairing and verification.
3. Click **Start service**. The application also provides stop and restart controls.
4. Connect your supported AI client to the hosted remote MCP endpoint `https://mcp.dns-data.com/mcp` using its OAuth authorization workflow. [MCP connection guide](../docs/SETUP.md).

Service access is limited by account entitlements, device binding, and permissions; simply installing the Windows app does not bypass authorization.

## Windows startup setting

The independent **Auto-start: Enabled / Disabled** button sits directly **below Sign out**. The default is **disabled**.

When enabled, the app launches and attempts to start the MCP service **after you sign in to Windows**. It uses a per-user Windows startup entry, updates the executable path after app updates, and avoids launching duplicate client instances. It is **not** a Windows service that runs before login. When disabled, start the client and service manually after restarting.

## Downloads and in-app updates

The Windows app supports update detection, multithreaded HTTP range downloads, resume, SHA-256 verification, and versioned executable filenames. After the new version has launched, obsolete executables, `.previous` files, and installed download caches are removed. Device authentication still applies.

**v0.1.85 EXE SHA-256:**

```text
fb24234a9fb320b8327db5a1ddf995e5e26f1d766f4d001bb7a45dd539e13e77
```

Check a downloaded file in PowerShell with `Get-FileHash -Algorithm SHA256 .\DNS-DATA-MCP-Windows-x64-v0.1.85.exe`. Use the version's own checksum when the active release changes.

## Windows desktop release notes

| Version | Change |
| --- | --- |
| **v0.1.85** · 2026-12-02 | Current active Windows release. Documents the MCP Services integration manager; improves resident-Agent LAN Direct v3 transfers (TLS 1.3, single full-file stream, SHA-256 verification, no server file relay). |
| **v0.1.27** · 2026-11-27 | Moves the startup control to a full-width independent button below Sign out; fixes clipped service-status text. |
| v0.1.26 | Adds optional logon auto-start (off by default), retaining device authorization and maintaining the startup path after updates. |
| v0.1.25 | Fixes TLS compatibility for update checks and parallel downloads. |
| v0.1.24 | Uses versioned EXE filenames and cleans old binaries and update caches after successful updates. |

[Back to the all-products release index](../RELEASES.md) · [Back to DNS-DATA Remote MCP](../README.md)

*Windows executable binaries and proprietary application source code are distributed separately from this repository. The repository's MIT license does not grant a license to proprietary Windows client code.*
