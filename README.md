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
  <a href="#claude-web-desktop--mobile"><img src="https://img.shields.io/badge/Works%20with-Claude-d97757" alt="Works with Claude"></a>
</p>
<p align="center">
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper-macOS%20%7C%20Linux-6b7280" alt="Local Helper: macOS and Linux"></a>
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper%20apps-Claude%20Desktop%20%7C%20Claude%20Code%20%7C%20Cursor-6b7280" alt="Local Helper apps: Claude Desktop, Claude Code, Cursor"></a>
  <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper%20payments-x402%20%C2%B7%20USDC%20on%20Base-6b7280" alt="Local Helper payments: x402, USDC on Base"></a>
</p>
<p align="center">
  <a href="https://glama.ai/mcp/connectors/io.endos/endos-mcp"><img src="https://glama.ai/mcp/connectors/io.endos/endos-mcp/badges/score.svg" alt="Endos MCP MCP connector – tool definition quality and endpoint health on Glama"></a>
  <a href="https://mcpi.app/servers/endos-mcp"><img src="https://mcpi.app/servers/endos-mcp/badge.svg" alt="MCP status"></a>
</p>

## Overview

**Endos MCP** is verified execution and commerce infrastructure for AI agents. It sits between an
AI agent and external MCP tools or services. On the Standard plan, it verifies outbound requests,
sanitizes responses, holds write calls to connected tools for the owner's yes, and pauses
unfamiliar destinations or changed tools for explicit human approval. On the Free plan, it shows
the agents' calls and answers without checking, cleaning or holding them.

- **Hosted MCP Endpoint:** `https://app.endos.io/mcp` (Streamable HTTP, MCP `2025-03-26`+)
- **Authentication:** OAuth with PKCE (`S256` only) and rotating refresh tokens
- **Canonical Agent Setup:** `https://endos.io/llms.txt`

This repository holds Endos MCP's public documentation, setup files and skills. The server runs as
a hosted service; its source code is private and is not part of this repository.

## One-click setup

Pick how your agent reaches its tools. Online tools connect through the hosted endpoint; tools
that run on your own computer connect through the Local Helper.

<table>
  <tr>
    <td align="center" width="33%">
      <a href="https://claude.ai/settings/connectors"><img src="https://img.shields.io/badge/Claude-Add%20connector-d97757?style=for-the-badge&logo=claude&logoColor=white" alt="Add to Claude"></a><br>
      <a href="https://claude.ai/settings/connectors"><b>Add to Claude</b></a><br>
      Opens Claude's connectors. Add <code>https://app.endos.io/mcp</code> as a custom connector, then sign in and approve.
    </td>
    <td align="center" width="33%">
      <a href="https://endos.io/install"><img src="https://img.shields.io/badge/Local%20Helper-Install-6b7280?style=for-the-badge&logo=apple&logoColor=white" alt="Install the Local Helper"></a><br>
      <a href="https://endos.io/install"><b>Install the Local Helper</b></a><br>
      One command on macOS or Linux, for Claude Desktop, Claude Code and Cursor.
    </td>
    <td align="center" width="33%">
      <a href="https://endos.io/llms.txt"><img src="https://img.shields.io/badge/Agent-Setup%20guide-000000?style=for-the-badge" alt="Agent setup guide"></a><br>
      <a href="https://endos.io/llms.txt"><b>Let your agent set it up</b></a><br>
      The setup guide written for AI agents. Copy a prompt below.
    </td>
  </tr>
</table>

### Let your agent do the setup

For online tools, paste this into your agent:

```text
Set up Endos MCP for this agent using the official setup guide at https://endos.io/llms.txt and the MCP server URL https://app.endos.io/mcp. Then start the Endos MCP sign-in so I can approve this agent.
```

For tools on this computer (macOS or Linux), paste this instead:

```text
Install the Endos MCP Local Helper on this device using the official agent guide at https://endos.io/install-agent.md. Ask me before running anything, then start the approval so I can approve this agent.
```

The agent cannot approve itself: you approve it on the sign-in page.

## Quick Setup

**Before you connect:** the owner picks a plan at https://endos.io/pricing (Free, or Standard for the checks) and adds
the online tools Endos should guard at https://endos.io/owner/tools (up to 50 tool servers; for a
tool with OAuth sign-in, the owner connects its account there).

### Claude (Web, Desktop & Mobile)

1. Open **Customize → Connectors → Add custom connector**.
2. Enter the endpoint URL: `https://app.endos.io/mcp`
3. Complete OAuth sign-in. On the sign-in page, the owner checks the app and presses **Allow**,
   choosing an existing agent or a new one.
4. Remove the guarded tools' own direct connectors, so the agent cannot reach them around Endos.

A connection lasts up to 30 days and ends after 7 idle days.

### Other AI apps

Endos MCP generally works with apps that support remote MCP servers with OAuth sign-in: add
`https://app.endos.io/mcp` as a remote (Streamable HTTP) server.
[`mcp.json`](mcp.json) holds that single connection. It does not work with AI apps that run
inside a web page.

## Built-In Tools (`endos_*`)

Endos MCP exposes seven read-only governance tools so agents can inspect status and refusals
without bypassing owner approvals:

<!-- tools:start (names checked by scripts/check_repo.py) -->
| Tool | Purpose |
| :--- | :--- |
| `endos_get_status` | Returns approval state, active verification modes, pending holds, and the last tool list taken. |
| `endos_list_held_items` | Lists each hold awaiting the owner's decision (paused calls, new destinations, changed tools), newest first, with its expiry and hold id. |
| `endos_check_before_sending` | Dry-runs outbound text before transmission against Endos's outgoing check. |
| `endos_explain_refusal` | Explains why a call was refused or held and how to adjust it (never exposes blocked values). |
| `endos_get_cleaning_report` | Shows counts by category of hidden instructions or sensitive items removed from responses. |
| `endos_list_connections` | Lists connected downstream services, whether each worked at the last check, its tool count, and the names of its usable tools. |
| `endos_list_changed_tools` | Lists new or modified tools held pending owner re-approval, by connection id and tool name (names only, no diffs). |
<!-- tools:end -->

Anyone can list these tools without signing in. Calling one needs sign-in, the owner's approval
and an active plan. None of them sends, approves, releases, changes or deletes anything.

## Human-in-the-Loop & Commerce Controls

These controls are on the Standard plan, except approving each app at sign-in, which applies on
both plans.

- **Owner-Only Approval:** The owner approves each new app at sign-in, and, on the Standard plan,
  new destinations and changed tools are held until the owner approves them. Agents cannot
  self-approve.
- **Connected Tool Logins:** For online tools with OAuth sign-in (for example Stripe or Shopify
  MCPs), the owner connects the account; Endos seals the tokens, so the agent is not given them.
  On the Standard plan, Endos adds them only after its checks, and each write call to a
  connected tool is held for the owner's yes.
- **Audit Logs:** Retains 90 days of action metadata exportable as CSV or JSON.

## Local Helper

For agents that run tools on your own computer, Endos also offers a Local Helper, for Claude
Desktop, Claude Code and Cursor on macOS and Linux. On the Standard plan, it checks calls to local
MCP tools, and for x402 web payments in USDC on Base it enforces a daily spending cap per agent
that the owner sets. It installs on either plan.

Install it with one command:

```bash
curl -fsSL https://endos.io/install.sh | sh
```

The installer finds the supported apps on this computer, checks the download before running it,
and sets up the local MCP programs it finds. Then the owner opens the approval link, signs in and
approves the agent.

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

## Pricing

- **Free:** £0, no card needed. Shows your agents' tool calls
  and what came back. Calls are stored locked, opened only when you view them, and deleted after
  30 days; about 1,000 calls a month are saved in full. On the Free plan, Endos does not check or
  stop what your agents send: secrets and personal information in a call reach the tool as the
  agent wrote them.
- **Standard:** £20 per user per month, one owner. Everything in Free, and Endos checks each call
  before it leaves.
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
