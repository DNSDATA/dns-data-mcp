# DNS-DATA Remote MCP

[English](README.md) · [使用指南](docs/SETUP.zh-CN.md) · [全部功能](https://dns-data.com/zh/features/) · [官网](https://dns-data.com/zh/) · [npm](https://www.npmjs.com/package/@dns-data/remote)

**Remote MCP：** `https://mcp.dns-data.com/mcp`  
**协议：** Streamable HTTP · **认证：** OAuth 2.0  
**Windows/macOS 启动器：** `@dns-data/remote@latest` — **0.2.63**（2026-12-09）

## 功能

- 账号认证、设备绑定、在线设备管理
- 文件及目录管理、搜索、命令、进程与服务
- 局域网设备直连文件传输
- 本地加密统一记忆、局域网同步、跨 AI 对话上下文接续
- 本地软件及 MCP 集成管理
- Telegram 账号/Bot 连接及 AI 消息操作（设备端集成）

[全部功能](https://dns-data.com/zh/features/) · [Telegram MCP](https://dns-data.com/zh/features/telegram/)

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
