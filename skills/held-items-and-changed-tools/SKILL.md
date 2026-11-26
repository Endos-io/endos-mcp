---
name: held-items-and-changed-tools
description: Covers endos_list_held_items and endos_list_changed_tools in Endos MCP, which show what waits for the owner's decision; only the owner decides, on the Endos dashboard.
---

# Held items and changed tools

Some things Endos MCP stops are kept for the owner's decision. Two read-only
tools show them.

## Held items

`endos_list_held_items` lists this agent's held items, newest first: things
Endos stopped and kept for the owner's decision, such as a tool call that
needs approval, a call to a destination the owner has not approved yet, or a
tool or connection that changed since approval.

- For a tool whose account the owner connected with OAuth sign-in, each write
  call is held for the owner's yes; one yes sends that call once.
- `limit` sets how many are shown: 1 to 50, default 20.
- Each line gives when it was held, when the hold expires, why, and its hold
  id.
- A hold id is a different number from a call id. `endos_explain_refusal`
  takes the call id shown in the held answer.
- It does not show call content, and says so when nothing is waiting.

## Changed tools

`endos_list_changed_tools` lists the tools that are new or changed since the
owner approved them, as connection id and tool name. A changed tool is one
whose description or input schema differs from what the owner approved. Endos
holds it until the owner looks at it again, and the agent cannot use it while
it is held.

- An optional `connection` id (from `endos_list_connections`) narrows the list
  to that connection.
- It shows names only. Endos does not keep earlier tool descriptions, so it
  cannot show what changed.

## Who decides

Only the owner approves or refuses a held item or releases a changed tool, on
the Endos dashboard. These tools cannot release anything.

The useful step is telling the user what is waiting, for example: "Endos is
holding two items for your decision on the Endos dashboard: a call to a new
destination, and the tool `<name>`, which changed since you approved it."
