# Endos MCP

<p align="center">
  <a href="https://endos.io"><img src="https://img.shields.io/badge/Official-Endos-0e7490" alt="Official: Endos"></a>
  <a href="#copyright"><img src="https://img.shields.io/badge/License-Proprietary-555555" alt="License: Proprietary"></a>
  <a href="https://registry.modelcontextprotocol.io/v0/servers?search=io.endos/endos-mcp"><img src="https://img.shields.io/badge/MCP%20Registry-io.endos%2Fendos--mcp-000000" alt="MCP Registry: io.endos/endos-mcp"></a>
</p>
<p align="center">
  <a href="https://modelcontextprotocol.io/docs/2026-07-28/getting-started/intro"><img src="https://img.shields.io/badge/Model%20Context%20Protocol-compatible-000000?logo=modelcontextprotocol&logoColor=white" alt="Model Context Protocol: compatible"></a>
  <a href="https://endos.io/llms.txt"><img src="https://img.shields.io/badge/Transport-Streamable%20HTTP-000000" alt="Transport: Streamable HTTP"></a>
  <a href="https://endos.io/llms.txt"><img src="https://img.shields.io/badge/Auth-OAuth%20%2B%20PKCE%20S256-2ea44f" alt="Auth: OAuth with PKCE (S256)"></a>
  <a href="https://endos.io"><img src="https://img.shields.io/badge/Hosting-Endos%20Cloud-0e7490" alt="Hosting: Endos Cloud"></a>
</p>
<p align="center">
  <a href="#claude-web-desktop--mobile"><img src="https://img.shields.io/badge/Works%20with-Claude-d97757" alt="Works with Claude"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-Claude%20Code-d97757" alt="Works with Claude Code"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-Cursor-000000" alt="Works with Cursor"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-VS%20Code-007ACC" alt="Works with VS Code"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-Gemini%20CLI-4285F4" alt="Works with Gemini CLI"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-Codex-10a37f" alt="Works with Codex"></a>
  <a href="#supported-apps"><img src="https://img.shields.io/badge/Works%20with-ChatGPT-10a37f" alt="Works with ChatGPT"></a>
</p>
<p align="center">
  <a href="guides/amazon-ergo/"><img src="https://img.shields.io/badge/Tested%20with-Amazon%20Ergo%20in%20Codex%20%7C%20Claude%20Code-FF9900" alt="Tested with Amazon Ergo in Codex and Claude Code"></a>
</p>
<p align="center">
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper-macOS%20%7C%20Linux%20%7C%20Windows-6b7280" alt="Local Helper: macOS, Linux and Windows"></a>
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper%20apps-Claude%20Desktop%20%7C%20Claude%20Code%20%7C%20Cursor%20%7C%20ChatGPT%20desktop%20%7C%20Codex-6b7280" alt="Local Helper apps: Claude Desktop, Claude Code, Cursor, ChatGPT desktop, Codex"></a>
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper%20payments-x402%20%C2%B7%20USDC%20on%20Base-6b7280" alt="Local Helper payments: x402, USDC on Base"></a>
</p>
<p align="center">
  <a href="https://glama.ai/mcp/connectors/io.endos/endos-mcp"><img src="https://glama.ai/mcp/connectors/io.endos/endos-mcp/badges/score.svg" alt="Endos MCP MCP connector – tool definition quality and endpoint health on Glama"></a>
  <a href="https://mcpi.app/servers/endos-mcp"><img src="https://mcpi.app/servers/endos-mcp/badge.svg" alt="MCP status"></a>
</p>

> [!NOTE]
> **Tested with Amazon Ergo.** Endos MCP checks the MCP tool calls of an agent running Amazon
> Ergo in Codex and in Claude Code. Tested through OpenRouter on 2 and 3 December 2026.
> [Set-up guide and test results](guides/amazon-ergo/)

## Overview

**Endos MCP** is verified execution and commerce infrastructure for AI agents. It sits between an
AI agent and external MCP tools or services. On the Standard plan, it verifies outbound requests,
sanitizes responses, holds write calls to connected tools for the owner's yes, holds changed tools
for the owner's approval, and, when the owner turns on the destination allow-list, holds calls to
destinations not on it. On the Free plan, it shows
the agents' calls and answers without checking, cleaning or holding them.

- **Hosted MCP Endpoint:** `https://app.endos.io/mcp` (Streamable HTTP, MCP `2025-03-26`+)
- **Authentication:** OAuth with PKCE (`S256` only) and rotating refresh tokens
- **Canonical Agent Setup:** `https://endos.io/llms.txt`

This repository holds Endos MCP's public documentation, setup files and skills. The server runs as
a hosted service; its source code is private and is not part of this repository.

> [!IMPORTANT]
> On the Free plan, Endos MCP does not check or stop what your agents send. Checks, cleaning and
> holds are on the Standard plan. See [Pricing](#pricing).

## One-click setup

Pick your app below. Most buttons open your app's own install or connector screen; you then sign
in, and the owner approves the agent.

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://claude.ai/customize/connectors"><img src="https://img.shields.io/badge/Claude-d97757?style=for-the-badge&logo=claude&logoColor=white" alt="Add to Claude"><br><b>Add to Claude</b></a><br>
      <sub>Opens Claude's connectors: <b>Add</b> → <b>Add custom connector</b>, then paste <code>https://app.endos.io/mcp</code>.</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://cursor.com/en/install-mcp?name=endos-mcp&config=eyJ1cmwiOiJodHRwczovL2FwcC5lbmRvcy5pby9tY3AifQ=="><img src="https://img.shields.io/badge/Cursor-000000?style=for-the-badge&logo=cursor&logoColor=white" alt="Add to Cursor"><br><b>Add to Cursor</b></a><br>
      <sub>Adds the online connection to Cursor.</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522endos-mcp%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fapp.endos.io%252Fmcp%2522%257D"><img src="https://img.shields.io/badge/VS%20Code-007ACC?style=for-the-badge" alt="Add to VS Code"><br><b>Add to VS Code</b></a><br>
      <sub>Opens VS Code's MCP install review screen.</sub>
    </td>
  </tr>
  <tr>
    <td align="center" width="33%">
      <a href="https://chatgpt.com"><img src="https://img.shields.io/badge/ChatGPT-10a37f?style=for-the-badge" alt="Add to ChatGPT"><br><b>Add to ChatGPT</b></a><br>
      <sub>Opens ChatGPT: <b>Plugins</b> → <b>+</b> → <b>Add custom MCP server</b>, then paste <code>https://app.endos.io/mcp</code>. Full MCP needs a Business or Enterprise/Edu plan.</sub>
    </td>
    <td align="center" width="33%">
      <a href="#supported-apps"><img src="https://img.shields.io/badge/Codex-000000?style=for-the-badge" alt="Add to Codex"><br><b>Add to Codex</b></a><br>
      <sub>Add <code>[mcp_servers.endos]</code> with <code>url = "https://app.endos.io/mcp"</code> to <code>~/.codex/config.toml</code>, then run <code>codex mcp login endos</code>.</sub>
    </td>
    <td align="center" width="33%">
      <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper-6b7280?style=for-the-badge" alt="Install the Local Helper"><br><b>Install the Local Helper</b></a><br>
      <sub>For tools on your own computer (macOS, Linux, Windows).</sub>
    </td>
  </tr>
  <tr>
    <td align="center" colspan="3">
      <a href="guides/amazon-ergo/"><img src="https://img.shields.io/badge/Amazon%20Ergo-FF9900?style=for-the-badge" alt="Use with Amazon Ergo"><br><b>Use with Amazon Ergo</b></a><br>
      <sub>Running Amazon Ergo in Codex or Claude Code? The guide has ready settings for both, tested through OpenRouter.</sub>
    </td>
  </tr>
</table>

### Let your agent do the setup

Most AI agents can set up the connection themselves. For online tools, paste this into your agent:

```text
Set up Endos MCP for this agent using the official setup guide at https://endos.io/llms.txt and the MCP server URL https://app.endos.io/mcp. Then start the Endos MCP sign-in so I can approve this agent.
```

For tools on this computer (macOS, Linux or Windows):

```text
Install the Endos MCP Local Helper on this device using the official agent guide at https://endos.io/install-agent.md. Ask me before running anything, then start the approval so I can approve this agent.
```

The agent cannot approve itself: the owner approves it on the sign-in page.

## Contents

- [Supported apps](#supported-apps)
- [Before you connect](#before-you-connect)
- [Built-In Tools](#built-in-tools-endos_)
- [How it works](#how-it-works)
- [Human-in-the-Loop & Commerce Controls](#human-in-the-loop--commerce-controls)
- [Data and security](#data-and-security)
- [Local Helper](#local-helper)
- [Skills](#skills)
- [Troubleshooting](#troubleshooting)
- [Pricing](#pricing) · [Limits](#limits) · [Support](#support) · [Links](#links)

## Supported apps

Endos MCP works with apps that support remote MCP servers with OAuth sign-in. The address is
`https://app.endos.io/mcp`.

| App | How to connect |
| :--- | :--- |
| Claude (web, desktop, mobile) | **Customize → Connectors → Add → Add custom connector**, paste the address, then **Add** and **Connect** |
| Claude Code | `claude mcp add --transport http endos https://app.endos.io/mcp`, then `/mcp` to sign in |
| Cursor | The **Add to Cursor** button above |
| VS Code | The **Add to VS Code** button above |
| Gemini CLI | `gemini mcp add --transport http endos https://app.endos.io/mcp`; sign-in starts on first use, or with `/mcp auth endos` |
| Codex | Add `[mcp_servers.endos]` with `url = "https://app.endos.io/mcp"` to its config, then `codex mcp login endos` |
| ChatGPT | **Plugins → + → Add custom MCP server**, paste the address. Full MCP needs a Business or Enterprise/Edu plan |
| Any other app | Add `https://app.endos.io/mcp` as a remote (Streamable HTTP) server. [`mcp.json`](mcp.json) holds that single connection |

It does not work with AI apps that run inside a web page. For tools on your own computer, use the
[Local Helper](#local-helper).

Guide: [Amazon Ergo in Codex and Claude Code](guides/amazon-ergo/), tested through OpenRouter.

## Before you connect

The owner picks a plan at https://endos.io/pricing (Free, or Standard for the checks) and adds the
online tools Endos should guard at https://endos.io/owner/tools (up to 50 tool servers; for a tool
with OAuth sign-in, the owner connects its account there).

### Claude (Web, Desktop & Mobile)

1. Open **Customize → Connectors**, then **Add → Add custom connector**.
2. Enter the endpoint URL: `https://app.endos.io/mcp`, then **Add** and **Connect**.
3. Sign in. On the **Allow this app to use Endos?** page, the owner checks the app, chooses an
   existing agent or a new one, and presses **Allow**. Then go back to the app.
4. Remove the guarded tools' own direct connectors, so the agent cannot reach them around Endos.

A connection lasts up to 30 days and ends after 7 idle days.

## Built-In Tools (`endos_*`)

Endos MCP exposes seven read-only governance tools so agents can inspect status and refusals
without bypassing owner approvals:

<!-- tools:start (names checked by scripts/check_repo.py) -->
| Tool | Purpose |
| :--- | :--- |
| `endos_get_status` | Returns approval state, active verification modes, pending holds, and the last tool list taken. |
| `endos_list_held_items` | Lists each hold awaiting the owner's decision (paused calls, new destinations, changed tools), newest first, with its expiry and hold id. |
| `endos_check_before_sending` | Dry-runs outbound text against Endos's outgoing check, on the Standard plan and its trial. On Free, it says how to try Standard. |
| `endos_explain_refusal` | Explains why a call was refused, held or withheld, and what to change; it does not show the blocked value. |
| `endos_get_cleaning_report` | Shows counts by category of hidden instructions or sensitive items removed from responses. |
| `endos_list_connections` | Lists connected downstream services by id and name, whether each worked at the last check, its tool count and usable tools, and a short reason when one failed (online). |
| `endos_list_changed_tools` | Lists new or modified tools held pending owner re-approval, by connection id and tool name (names only, no diffs). |
<!-- tools:end -->

Anyone can list these tools without signing in. Calling one needs sign-in, the owner's approval
and an active plan. None of them sends, approves, releases, changes or deletes anything.

## How it works

1. The agent's app connects to `https://app.endos.io/mcp` and signs in with OAuth.
2. The owner approves the agent on the sign-in page. An agent cannot approve itself.
3. The agent sees the owner's tools through Endos, plus the seven `endos_` tools.
4. On the Standard plan, each call is checked before the tool is contacted, each answer is checked
   before it returns, and anything that needs the owner waits on the Endos dashboard. On the Free
   plan, calls and answers pass through and are shown on the Calls page.

## Human-in-the-Loop & Commerce Controls

These controls are on the Standard plan, except approving each app at sign-in, connecting a
tool's account and the audit log, which apply on both plans.

- **Owner-Only Approval:** The owner approves each new app at sign-in, and, on the Standard plan,
  changed tools are held until the owner approves them, and so are new destinations when the
  owner turns on the destination allow-list. Agents cannot self-approve.
- **Connected Tool Logins:** For online tools with OAuth sign-in (for example Stripe or Shopify
  MCPs), the owner connects the account; Endos seals the tokens, so the agent is not given them.
  On the Standard plan, Endos adds them only after its checks, and each write call to a
  connected tool is held for the owner's yes.
- **Audit Logs:** Retains 90 days of action metadata exportable as CSV or JSON.

## Data and security

- **Sign-in:** OAuth with PKCE (`S256` only). Each agent needs the owner's approval, and an agent
  cannot approve itself.
- **Tool logins:** sealed by Endos and added to calls on Endos's side; the agent is not given them.
- **Audit records:** a summary of each call (what and when, not its content), kept for 90 days and
  downloadable as CSV or JSON.
- **Calls page:** calls are stored locked, opened only when the owner views them, and deleted after
  30 days.
- **On the Standard plan:** calls carrying recognized personal or health details, secrets or
  risky links are refused before the tool is contacted; email addresses, names and handles are
  allowed with an alert unless the owner sets them to block; hidden instructions and tracking
  data are removed from answers; steering text in a tool's description is removed, or the tool
  is left out of the list.
- **Online tools** behind Endos must use `https`.
- **Accounts:** agents never approved are deleted after 7 days, and owners can export or erase
  their account.

Privacy and terms: [Privacy policy](https://endos.io/privacy), [Terms of service](https://endos.io/terms) and [Cookie policy](https://endos.io/cookies).

To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Local Helper

For agents that run tools on your own computer, Endos also offers a Local Helper, for Claude
Desktop, Claude Code, Cursor, the ChatGPT desktop app and Codex on macOS (Apple silicon), Linux
(x86_64 and arm64) and Windows (x86_64 and arm64). Support for the ChatGPT desktop app and Codex came in helper 0.1.5, and is not yet
tested in those apps. On the Standard plan, it checks calls to local
MCP tools, and for x402 web payments in USDC on Base it checks the payee and amount, and keeps
each agent within a daily spending cap when the owner sets one. It installs on either plan.

Install it with one command:

```bash
curl -fsSL https://endos.io/install.sh | sh
```

On Windows, in PowerShell:

```powershell
irm https://endos.io/install.ps1 | iex
```

The installer finds the supported apps on this computer, checks the download before running it,
and sets up the local MCP programs it finds. Then the owner opens the approval link, signs in,
enters the code shown in the terminal and presses **Approve**.

Step-by-step guide: https://endos.io/install-human · Agent guide: https://endos.io/install-agent.md

The Local Helper is not part of this repository.

## Skills

[`skills/`](skills/) holds plain instruction files that describe how Endos MCP behaves, for agents
that load skills:

| Skill | Covers |
| :--- | :--- |
| [connecting-endos-mcp](skills/connecting-endos-mcp/SKILL.md) | Adding the address, sign-in and owner approval |
| [handling-an-endos-refusal](skills/handling-an-endos-refusal/SKILL.md) | Refused, held and withheld calls, and the call id |
| [checking-text-before-sending](skills/checking-text-before-sending/SKILL.md) | Checking text without sending it |
| [held-items-and-changed-tools](skills/held-items-and-changed-tools/SKILL.md) | What waits for the owner's decision |
| [missing-tools-or-cleaned-answers](skills/missing-tools-or-cleaned-answers/SKILL.md) | A tool that seems missing, or an answer that looks shortened |

## Troubleshooting

- **Only the `endos_` tools list, and calls ask for sign-in:** the app has not signed in yet, or
  its connection ended. Sign in again; the owner presses **Allow** on the sign-in page.
- **Calls stopped after working:** a connection ends after 7 idle days and lasts up to 30 days;
  sign in again. If a Standard subscription has ended, calls pause after a 7-day grace period,
  until the owner renews or moves to Free.
- **A tool is missing:** `endos_list_connections` shows each connection and its usable tools;
  `endos_list_changed_tools` shows tools held after a change (Standard plan).
- **New tools don't appear after you add a connection:** reconnect your app.
- **A call was refused or held:** when the answer shows a call id, `endos_explain_refusal`
  explains it from that id. Some answers, such as a changed tool that is held or a tool whose
  account is not connected, show no call id; their text says what to do.
- **An answer looks shortened:** `endos_get_cleaning_report` shows what was removed, as counts
  (Standard plan).

## Pricing

> [!IMPORTANT]
> The Free plan shows your agents' calls and answers but does not check, clean or hold them.

- **Free:** £0, no card needed. Shows your agents' tool calls
  and what came back. Calls are stored locked, opened only when you view them, and deleted after
  30 days; about 1,000 calls a month are saved in full. On the Free plan, Endos does not check or
  stop what your agents send: secrets and personal information in a call reach the tool as the
  agent wrote them.
- **Standard:** £20 per user per month, one owner. Your first month is free. Everything in Free,
  and Endos checks each call before it leaves. The trial is for owners who have not subscribed
  before.
- **Enterprise:** contact@endos.io

Details: https://endos.io/pricing

## Limits

- On the Standard plan, Endos checks calls routed through it, and refuses recognized forms of
  sensitive data, not every possible form. On the Free plan, it does not check calls.
- Online tools that need a plain API key are not supported yet; there is no approval by amount.
- `endos_check_before_sending` takes up to 100,000 characters, and Endos limits how often it can
  be used.

## Support

- Account, billing or setup questions: contact@endos.io
- Bugs in these docs, setup files or skills, or in the hosted service: open an issue on GitHub.
  Leave out personal data, keys, tokens and the blocked text; the call id is enough.
- Security problems: see [SECURITY.md](SECURITY.md). Do not open a public issue.

## Links

- Website: https://endos.io
- Setup guide for agents: https://endos.io/llms.txt
- Local Helper: https://endos.io/install
- MCP Registry: `io.endos/endos-mcp` ([`server.json`](server.json))
- Glama: https://glama.ai/mcp/connectors/io.endos/endos-mcp
- mcpi: https://mcpi.app/servers/endos-mcp

## Copyright

Copyright 2026 Endos. All rights reserved. The Endos MCP service, its source code and this
repository's files are proprietary.
