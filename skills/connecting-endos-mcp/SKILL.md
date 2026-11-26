---
name: connecting-endos-mcp
description: Covers connecting an AI app to Endos MCP at https://app.endos.io/mcp, what happens at owner approval, and how long a connection lasts.
---

# Connecting an AI app to Endos MCP

Endos MCP is a hosted remote MCP server. It sits between an AI agent and the
online tools its owner adds, and checks calls routed through it before the
protected tool is contacted.

## What is needed

- An owner account on a plan (see https://endos.io/pricing). Endos checks
  calls only on the Standard plan; on the Free plan it shows the calls but
  does not check or stop them.
- The tools Endos guards are added by the owner at https://endos.io/owner/tools.
- An AI app that supports remote MCP with OAuth sign-in. Claude works as a
  custom connector on web, desktop and phones.

## Steps

1. Add the address `https://app.endos.io/mcp` to the AI app as a remote MCP
   connector. In Claude: Customize > Connectors > Add custom connector, then
   Add, then Connect.
2. A sign-in page opens. The owner checks which app is asking and presses
   Allow, choosing an existing agent or a new one.
3. The agent cannot approve itself. Approval is the owner's step on that page.
4. Once connected, `endos_get_status` gives one summary of this agent's
   protection: whether the owner approved the agent, which protections are on
   and in what mode, how many held items wait for the owner's decision, and
   when the last tool list was taken. It takes no input.
5. With the guarded tools' own direct connectors removed from the AI app, the
   agent does not reach those tools around Endos.

## How long a connection lasts

A connection lasts up to 30 days and ends after 7 idle days.

## Limits worth knowing

- AI apps that run inside a web page are not supported.
- Online tools that need a plain API key are not supported yet. Tools with
  OAuth sign-in work once the owner connects the tool's account.
- Online, `endos_get_status` does not test the connections again at that
  moment, and shows settings only as on or off, modes and counts, not
  addresses, keys or amounts.

## Questions

contact@endos.io
