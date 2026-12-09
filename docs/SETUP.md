# DNS-DATA — Setup

[中文](SETUP.zh-CN.md) · [Overview](../README.md) · [Official guide](https://dns-data.com/en/guide/)

## 1. Start the device

| Platform | Requirements |
| --- | --- |
| Windows 10/11 x64 | Node.js, npm, npx |
| macOS Apple Silicon | Node.js, npm, npx |

```sh
npx -y @dns-data/remote@latest
```

Sign in → pair the device → open the local management link → keep the launcher running.

## 2. Connect the AI client

| Field | Value |
| --- | --- |
| Name | DNS-DATA |
| URL | `https://mcp.dns-data.com/mcp` |
| Transport | Streamable HTTP |
| Authentication | OAuth 2.0 |

Authorize the **same account** as the device Runtime.

## 3. Verify

- `list_devices`: list online devices
- `device_system_info`: inspect a selected device

## Account switching

1. Sign in to the new account in the device launcher.
2. Reauthorize the new account in the AI client's DNS-DATA connection.
3. Check `platform_status` and `list_devices`.

[Installation](https://dns-data.com/en/install/) · [Features](https://dns-data.com/en/features/) · [Telegram](https://dns-data.com/en/features/telegram/)
