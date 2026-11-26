---
name: held-items-and-changed-tools
description: Covers endos_list_held_items, which lists each hold of this agent that waits for the owner's decision, and endos_list_changed_tools, which names only the held changed tools; only the owner decides, on the Endos dashboard.
---

# Held items and changed tools

On the Standard plan, some things Endos MCP stops are kept for the owner's
decision. Two read-only tools show them. On the Free plan, Endos holds
nothing.

## Held items

`endos_list_held_items` lists this agent's holds that wait for the owner's
decision, one line per hold, newest first. It covers each kind Endos holds: a
tool call that needs approval, a call to a destination the owner has not
approved yet, or a tool or connection that changed since approval. It suits
seeing what still waits after Endos held a call.

- On the Standard plan, for a tool whose account the owner connected with
  OAuth sign-in, each write call is held for the owner's yes; one yes sends
  that call once.
- `limit` sets how many are shown: 1 to 50, default 20.
- Each line gives when it was held, when the hold expires, why, and its hold
  id.
- A hold id is a different number from a call id. `endos_explain_refusal`
  takes the call id shown in the held answer.
- It does not show call content, and says so when nothing is waiting.
- Held changed tools appear here too. `endos_list_changed_tools` names only
  the changed tools, by connection id.

## Changed tools

`endos_list_changed_tools` names only the changed tools: the tool definitions
that changed, or are new, since the owner approved them, by connection id and
tool name. A changed tool is one whose description or input schema differs
from what the owner approved. Endos holds it until the owner looks at it
again, and the agent cannot use it while it is held. It suits a tool used
before that is no longer available.

- An optional `connection` id (from `endos_list_connections`) narrows the list
  to that connection.
- It shows names only. Endos does not keep earlier tool descriptions, so it
  cannot show what changed.
- `endos_list_held_items` lists these same holds among the other kinds, with
  when each expires and its hold id.
- `endos_list_connections` names each connection's usable tools, so a held
  changed tool is not among those names.

## Who decides

Only the owner approves or refuses a held item or releases a changed tool, on
the Endos dashboard. These tools cannot release anything.

The useful step is telling the user what is waiting, for example: "Endos is
holding two items for your decision on the Endos dashboard: a call to a new
destination, and the tool `<name>`, which changed since you approved it."
