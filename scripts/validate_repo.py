#!/usr/bin/env python3
"""Validate the public DNS-DATA MCP documentation and integration metadata.

This repository contains documentation and manifests, not the proprietary hosted
server. Checks intentionally avoid accessing credentials or running the service.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []
MANIFESTS = [
    ".mcp.json",
    "server.json",
    "glama.json",
    "plugin.json",
    "gemini-extension.json",
]
MCP_URL = "https://mcp.dns-data.com/mcp"


def check(condition: bool, message: str) -> None:
    if not condition:
        ERRORS.append(message)


def read(path: str) -> str:
    target = ROOT / path
    if not target.is_file():
        ERRORS.append(f"Missing file: {path}")
        return ""
    return target.read_text(encoding="utf-8")


def verify_json() -> None:
    parsed: dict[str, object] = {}
    for name in MANIFESTS:
        try:
            obj = json.loads(read(name))
        except (json.JSONDecodeError, OSError) as exc:
            ERRORS.append(f"Invalid JSON in {name}: {exc}")
            continue
        check(isinstance(obj, dict), f"{name}: expected a JSON object")
        parsed[name] = obj

    server = parsed.get("server.json", {})
    if isinstance(server, dict):
        check(server.get("name") == "com.dns-data/remote", "server.json: wrong MCP server identifier")
        check(
            any(item.get("url") == MCP_URL and item.get("type") == "streamable-http"
                for item in server.get("remotes", []) if isinstance(item, dict)),
            "server.json: expected the production Streamable HTTP endpoint",
        )
    glama = parsed.get("glama.json", {})
    if isinstance(glama, dict):
        check("DNSDATA" in glama.get("maintainers", []), "glama.json: missing project maintainer")
    config = parsed.get(".mcp.json", {})
    if isinstance(config, dict):
        check(
            config.get("mcpServers", {}).get("dns-data", {}).get("url") == MCP_URL,
            ".mcp.json: unexpected MCP endpoint",
        )


def verify_local_markdown_links() -> None:
    docs = [
        *ROOT.glob("*.md"),
        *ROOT.glob("docs/*.md"),
        *ROOT.glob("windows-client/*.md"),
    ]
    # Check only repository-relative destinations. External services may require
    # authentication, block CI probes, or rate-limit HEAD requests.
    pattern = re.compile(r"!?\[[^\]\n]*\]\(([^)\s]+)(?:\s+[\"'][^\"']*[\"'])?\)")
    for doc in docs:
        for hit in pattern.finditer(doc.read_text(encoding="utf-8")):
            address = hit.group(1)
            if address.startswith(("#", "/", "http://", "https://", "mailto:", "data:")):
                continue
            relative = unquote(address.split("#", 1)[0].split("?", 1)[0])
            if not relative:
                continue
            target = (doc.parent / relative).resolve()
            check(
                target.is_relative_to(ROOT) and target.exists(),
                f"{doc.relative_to(ROOT)}: broken relative link: {address}",
            )


def verify_release_references() -> None:
    en_windows = read("windows-client/README.md")
    match = re.search(r"^\*\*Standalone Windows user application\*\*.*\*\*v(\d+\.\d+\.\d+)\*\*", en_windows, re.M)
    check(match is not None, "Windows client README: cannot determine documented version")
    if match:
        version = match.group(1)
        for name in ("README.md", "README.zh-CN.md", "RELEASES.md", "RELEASES.zh-CN.md",
                     "docs/SETUP.md", "docs/SETUP.zh-CN.md", "windows-client/README.zh-CN.md"):
            check(f"v{version}" in read(name), f"{name}: Windows version is not v{version}")

    en_home = read("README.md")
    match = re.search(r"current stable release: \`(\d+\.\d+\.\d+)\`", en_home)
    check(match is not None, "Main README: cannot determine npm launcher release")
    if match:
        version = match.group(1)
        for name in ("README.zh-CN.md", "RELEASES.md", "RELEASES.zh-CN.md",
                     "docs/SETUP.md", "docs/SETUP.zh-CN.md",
                     "windows-client/README.md", "windows-client/README.zh-CN.md"):
            check(version in read(name), f"{name}: npm launcher release {version} missing")


def verify_screenshot() -> None:
    image = ROOT / "windows-client/images/mcp-services.webp"
    check(image.is_file(), "MCP Services screenshot missing")
    if image.is_file():
        content = image.read_bytes()
        check(len(content) > 1000, "MCP Services screenshot appears empty")
        check(content[:4] == b"RIFF" and content[8:12] == b"WEBP",
              "MCP Services screenshot is not a WebP image")


def main() -> int:
    verify_json()
    verify_local_markdown_links()
    verify_release_references()
    verify_screenshot()
    if ERRORS:
        for item in ERRORS:
            print(f"FAIL: {item}", file=sys.stderr)
        print(f"{len(ERRORS)} validation issue(s).", file=sys.stderr)
        return 1
    print("PASS: MCP manifests, local Markdown links, release references, and screenshot")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
