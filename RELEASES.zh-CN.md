# DNS-DATA 总发布页面

[English](RELEASES.md) · [仓库首页](README.zh-CN.md) · [GitHub Releases](https://github.com/DNSDATA/dns-data-mcp/releases) · [官网软件下载](https://dns-data.com/zh/download/)

DNS-DATA 的 **Windows 图形用户端**、`@dns-data/remote` 命令行启动器与在线 MCP 服务相互独立，**版本号不能混用**。

| 产品 | 当前记录版本 | 下载与发布说明 |
| --- | --- | --- |
| **[Windows 用户端](windows-client/README.zh-CN.md)** | **v0.1.85** · 2026-12-02 | [下载当前启用的 EXE](https://dns-data.com/console/api/v1/desktop-releases/download/active) · [Windows 版本记录](windows-client/README.zh-CN.md#windows-用户端版本记录) |
| **远程 MCP npm 启动器** | **0.2.7** · 2026-12-02 | [npm `@dns-data/remote`](https://www.npmjs.com/package/@dns-data/remote) · [接入教程](docs/SETUP.zh-CN.md) |
| **GitHub 集成文档** | 仓库 Release `v0.2.1` · 2026-10-21 | [GitHub Releases 总览](https://github.com/DNSDATA/dns-data-mcp/releases) |
| **远程 MCP 在线服务** | 独立托管服务（不使用客户端版本号） | `https://mcp.dns-data.com/mcp` · [接入指南](docs/SETUP.zh-CN.md) |

**双向发布链接：** [Windows 用户端 v0.1.85](windows-client/README.zh-CN.md) ⇄ [MCP/npm 启动器 v0.2.7](docs/SETUP.zh-CN.md) ⇄ [原有 GitHub v0.2.1 Release](https://github.com/DNSDATA/dns-data-mcp/releases/tag/v0.2.1)。[npm 发布页面](https://www.npmjs.com/package/@dns-data/remote)。各组件版本号独立。

**Windows MCP Services：** Windows 图形客户端提供本机软件 MCP 集成管理功能，包括扫描、快速连接、目录搜索及集成启用/停用等操作，详情见[带实际界面截图的 Windows 用户端介绍](windows-client/README.zh-CN.md#mcp-services自动发现和管理-windows-本机软件的-mcp-连接)。工具发现数量不等于逐项真实调用验收。

Windows 官网下载地址会跟随后台**当前启用版本**自动变化，EXE 由官网分发。GitHub Releases 目前包含集成文档发布记录，不能把 npm 或 GitHub 集成文档的标签当作 Windows 客户端版本。

[Windows 用户端](windows-client/README.zh-CN.md) · [DNS-DATA 官网](https://dns-data.com/) · [GitHub Releases](https://github.com/DNSDATA/dns-data-mcp/releases)
