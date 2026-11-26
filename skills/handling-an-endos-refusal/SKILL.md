---
name: handling-an-endos-refusal
description: Covers what refused, held and withheld mean in Endos MCP, and how endos_explain_refusal explains one call from its call id.
---

# Handling an Endos refusal

When Endos MCP refuses, holds or withholds a call, its answer carries a line of
the form `Endos call id: <id> (endos_explain_refusal explains it).`

Refusals for what a call carries, holds and withheld answers happen on the
Standard plan. On the Free plan, Endos refuses only the few calls it cannot
run safely and holds or withholds nothing.

## What the outcomes mean

- **Refused**: Endos stopped the call.
- **Held**: the call waits for the owner's decision.
- **Withheld**: the tool answered, but Endos kept the answer back.

## Explaining one call

`endos_explain_refusal` takes that call id and gives:

- the outcome;
- the category found and what to change, when Endos recorded one;
- for a refusal, whether the owner can allow that kind of call;
- a note when Endos could not check a call.

It does not show the blocked value. It says when it has no call with that id
(unknown, expired or another agent's), and a call that went through is
reported as not refused. For what was removed from an answer that did arrive,
`endos_get_cleaning_report` is the matching tool.

## The options after a refusal

- **Change the text.** If the explanation names a category (for example an
  email address or a key), the call can be made again with that part changed
  or taken out. `endos_check_before_sending` can check the new text first.
- **Ask the owner.** If the explanation says the owner can allow that kind of
  call, the useful step is telling the user, so the owner can decide on the
  Endos dashboard.

Sending the same text again unchanged gets the same check.

## What the agent cannot do

None of the Endos tools approve, release or allow anything. A held call stays
held until the owner decides on the Endos dashboard; `endos_list_held_items`
shows what is waiting.
