# DNS-DATA — 接入指南

[English](SETUP.md) · [功能介绍](../README.zh-CN.md) · [官网使用说明](https://dns-data.com/zh/guide/)

## 1. 启动设备

| 平台 | 环境 |
| --- | --- |
| Windows 10/11 x64 | Node.js、npm、npx |
| macOS Apple Silicon | Node.js、npm、npx |

```sh
npx -y @dns-data/remote@latest
```

登录账号 → 绑定设备 → 打开本地管理链接 → 保持启动器运行。

## 2. 连接 AI

| 配置项 | 内容 |
| --- | --- |
| 名称 | DNS-DATA |
| 地址 | `https://mcp.dns-data.com/mcp` |
| 传输 | Streamable HTTP |
| 认证 | OAuth 2.0 |

AI 端授权账号与设备端保持一致。

## 3. 验证连接

- `list_devices`：查看在线设备
- `device_system_info`：读取选定设备信息

## 切换账号

1. 在设备启动器登录新账号。
2. 在 AI 客户端重新授权新账号的 DNS-DATA 连接。
3. 使用 `platform_status`、`list_devices` 核对。

[安装指南](https://dns-data.com/zh/install/) · [全部功能](https://dns-data.com/zh/features/) · [Telegram](https://dns-data.com/zh/features/telegram/)
