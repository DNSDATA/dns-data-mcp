# DNS-DATA Windows 用户端

**独立 Windows 图形客户端** · Windows 10/11（64 位）· **v0.1.85** · 2026 年 12 月 2 日更新

[English](README.md) · **[DNS-DATA 总发布页面](../RELEASES.zh-CN.md)** · [官网 Windows 下载页](https://dns-data.com/zh/download/) · [GitHub Releases 总览](https://github.com/DNSDATA/dns-data-mcp/releases)

这是 DNS-DATA 专门面向 **Windows 用户端**的独立图形程序，用于将用户授权的 Windows 电脑连接至 DNS-DATA Remote MCP 服务。不需要通过命令行安装 npm 启动器。它**不是** MCP 服务端，也不提供另一个独立的公网 MCP 服务地址。

## Windows 用户端的作用

DNS-DATA Windows 用户端让用户通过图形界面，将自己的 Windows 10/11 电脑连接至 DNS-DATA 远程 MCP 服务，无需安装 Node.js 或通过命令行启动。它适合希望直接管理设备连接、并由 AI 在授权范围内操作电脑的 Windows 用户。

主要功能：

- **账号与设备绑定**：登录 DNS-DATA 账号，完成设备绑定和身份验证。
- **连接服务管理**：通过按钮启动、停止或重启 MCP 连接。
- **MCP Services 本机软件管理**：扫描支持的软件、发现 MCP 工具接口、搜索目录，并集中管理快速连接、启用、停用与移除。
- **AI 远程操作**：在获得授权并符合设备权限的前提下，通过兼容的 AI 客户端查看系统信息、操作文件以及执行支持的命令。
- **可选开机自启**：用户自行开启或关闭 Windows 登录后的自动启动，默认关闭。
- **应用内更新**：检测新版本，支持多线程分段下载、断点续传和 SHA-256 校验。
- **安全控制**：保留账号鉴权、设备绑定和访问权限检查。

Windows 图形用户端与 MCP/npm 启动器连接同一 DNS-DATA 远程 MCP 服务，但分别面向图形界面和命令行使用场景，版本号相互独立。


## MCP Services：自动发现和管理 Windows 本机软件的 MCP 连接

![DNS-DATA Windows MCP Services 界面，展示已配置的软件、传输方式及已发现的 MCP 工具数量](images/mcp-services.webp)

*真实 Windows 用户端界面示例。截图显示已配置 18 项服务，不代表每台电脑都有 18 项可用服务。“MCP tools discovered (N)”表示发现了 N 个工具接口，**不等于全部工具已经逐项执行验收或所有软件都处于可用状态**。*

**MCP Services** 将 Windows 本机软件和开发工具的 MCP 接入集中到一个图形窗口，不需要用户逐一手动查找每个服务的配置入口。

- **Scan（扫描）**：重新检测本机支持的软件及 MCP 集成；通过 **Installed locally（本机安装）** 分类与搜索框快速查找。
- **Quick connect（快速连接）**：尝试为选中的集成完成连接配置。部分软件仍需先启动本地服务、调整程序设置或安装所需依赖，按客户端提示操作。
- **Registry search（注册表搜索）**：查找 MCP 目录信息；**Add custom（添加自定义）**：手动添加用户选择的集成。
- **Enable / Disable（启用/停用）**、**Remove（移除）**：集中管理已经配置的集成。
- **Software / service、Source、Transport、Status**：分别展示软件名称、官方/社区/参考来源类别、`stdio`/`http` 连接方式，以及已发现的 MCP 工具数量。

截图中可见的集成包括 **ComfyUI、Blender、DaVinci Resolve Studio、OBS Studio、Chrome DevTools、Playwright、Word、Excel、PowerPoint、Git 与数据库工具** 等。列表出现某项不代表对应软件一定安装完整，也不代表全部功能已通过真实调用验证；应在实际 AI 客户端中执行工具进行验收。

**典型流程：** 打开 **MCP Services** → 选择 **Installed locally** → 点击 **Scan** → 选择软件 → 点击 **Quick connect** → 检查工具发现状态并在 AI 客户端进行实际调用测试。此界面管理的是本机软件集成，DNS-DATA 的账号绑定、远程 MCP 服务和套餐权益仍按原有机制工作。

## 下载
**关联的原有发布：** [MCP/npm 启动器 0.2.7](../docs/SETUP.zh-CN.md) · [npm 发布页面](https://www.npmjs.com/package/@dns-data/remote) · [原有 GitHub v0.2.1 Release](https://github.com/DNSDATA/dns-data-mcp/releases/tag/v0.2.1) · [总发布页面](../RELEASES.zh-CN.md)。它们与 Windows EXE 使用独立版本号。


**[下载当前启用的 Windows 正式版 EXE](https://dns-data.com/console/api/v1/desktop-releases/download/active)** · [查看当前版本 SHA-256](https://dns-data.com/console/api/v1/desktop-releases/checksum/active)

以上地址会自动指向 DNS-DATA 后台**当前启用**的版本。如果启用版本切换，下载内容与校验值随之切换。单独的 [v0.1.85 版本链接](https://dns-data.com/console/api/v1/desktop-releases/download/0.1.85) 仅在该版本处于启用状态时可用，长期分享请使用上面的最新版本链接。

## 使用方法

1. 在 Windows 10/11 64 位电脑上，从官网下载并启动 EXE。
2. 登录 DNS-DATA 账号，完成设备绑定和相关鉴权。
3. 点击 **启动服务**，需要时可以停止或重启服务。
4. 在支持远程 MCP 的 AI 客户端中填写 `https://mcp.dns-data.com/mcp`，按提示完成 OAuth 授权。[详细 MCP 接入教程](../docs/SETUP.zh-CN.md)。

应用连接仍由账号权益、设备绑定和权限控制，不会因安装客户端而跳过鉴权。

## 开机自启设置

**“开机自启：已开启 / 已关闭”**为独立按钮，位于**“退出登录”正下方**，默认关闭。

开启后，用户**登录 Windows 后**客户端在后台启动，并尝试连接 MCP 服务；程序更新后会自动调整开机启动项的 EXE 路径，避免多开。它不属于 Windows 登录前就启动的系统服务。关闭后，每次重启需要用户自行打开客户端并点击启动服务。

## 应用更新与安全

用户端支持应用内检查更新、多线程分段下载、断点续传、SHA-256 完整性校验和按版本命名 EXE。新版成功安装启动后，自动清理旧 EXE、`.previous` 备份及已安装的下载缓存。

**v0.1.85 EXE SHA-256：**

```text
fb24234a9fb320b8327db5a1ddf995e5e26f1d766f4d001bb7a45dd539e13e77
```

在 PowerShell 中可用 `Get-FileHash -Algorithm SHA256 .\DNS-DATA-MCP-Windows-x64-v0.1.85.exe` 校验。下载其他版本时应使用对应版本的校验值。

## Windows 用户端版本记录

| 版本 | 更新内容 |
| --- | --- |
| **v0.1.85** · 2026-12-02 | 当前启用的 Windows 正式版；新增 MCP Services 功能说明，并优化常驻 Agent 的 LAN Direct v3 直连文件复制（TLS 1.3、单文件完整传输、SHA-256 校验、无服务器文件中转）。 |
| **v0.1.27** · 2026-11-27 | 将开机自启按钮移至“退出登录”正下方，修复连接状态文字显示不全。 |
| v0.1.26 | 新增可选 Windows 登录后自启动，默认关闭，保留设备鉴权并适配更新后文件名。 |
| v0.1.25 | 修复检查更新、分段下载的 TLS 兼容问题。 |
| v0.1.24 | 更新成功后自动清理旧 EXE 和下载缓存。 |

**[返回总发布页面](../RELEASES.zh-CN.md)** · [返回 DNS-DATA MCP 首页](../README.zh-CN.md)

*此 GitHub 仓库主要提供集成文档，不托管专有 Windows EXE 源码或安装包；仓库的 MIT 许可不自动适用于单独分发的专有客户端。*
