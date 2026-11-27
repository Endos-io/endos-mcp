---
name: missing-tools-or-cleaned-answers
description: Covers what Endos MCP's tools show when a tool seems missing or a connection fails, and when a tool's answer looks shortened or changed.
---

# A missing tool, or an answer that looks cleaned

## A tool seems missing

Three read-only tools help find out why.

- `endos_list_connections` lists the services connected behind Endos for this
  agent, with each connection's id and, for one that listed, how many tools it
  showed and the names of its usable tools: the ones the last tool list showed
  this agent, so not held, hidden or refused. Online, it shows whether each one
  worked at the last check; it does not test it again. Online, it also shows
  each connection's name beside its id when the name is plain (often the
  host), and a connection that did not list gets one short reason, for example
  sign-in expired, not answering, or wrong address (often a missing `/mcp`).
  In the Local Helper, it shows whether each one is running, stopped or could
  not start, or is refused or held. A connection listed
  before Endos kept tool names shows `names after the next tool list` in place
  of names. A tool whose name Endos cannot show is counted but not named. It
  shows no full addresses or keys.
- `endos_get_status` gives one summary of the whole setup, including whether
  the owner approved the agent, and when the last tool list was taken and how
  many tools it found. Online, it also lists each connection that was not
  listed, with its reason.
- `endos_list_changed_tools` names only the held changed tools: the ones that
  are new or changed since the owner approved them, by connection id and tool
  name. On the Standard plan, a tool used before that is no longer available
  may be here: Endos holds it until the owner looks at it again, and only the
  owner can release it, on the Endos dashboard.

Online tools that need a plain API key are not supported yet.

## An answer looks shortened or changed

On the Standard plan, Endos can remove parts of a tool's answer before the
agent gets it; on the Free plan, answers arrive as the tool sent them. A cleaned
answer still reaches the agent, with those parts taken out and a note that
begins `Endos cleaned this answer before you got it.` and carries the call id.

`endos_get_cleaning_report` takes that call id and shows what Endos removed,
as counts by category (for example hidden instructions, secrets, tracking data
or personal details), or that nothing was removed. It also covers a withheld
answer.

It does not show the removed text or the original answer. It says when it has
no call with that id (unknown, expired or another agent's).

For why a call was refused or held, `endos_explain_refusal` is the matching
tool.

## A useful next step

Telling the user what was found, for example which connection did not work at
the last check, or which tool is waiting for the owner, so the owner can act
on the Endos dashboard.
