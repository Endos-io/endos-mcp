---
name: checking-text-before-sending
description: Covers endos_check_before_sending, which runs Endos MCP's outgoing check on text without sending it, and what its answer does and does not mean.
---

# Checking text before sending

`endos_check_before_sending` runs Endos's outgoing check on text the agent
plans to send, without sending it. It suits a message or document that may be
refused when it goes out through a real call.

The check runs on the Standard plan, including its free first month. On the
Free plan, the tool does not check the text. Its answer says checking is part
of the Standard plan, and how to try it.

## Input

- `text` (required): the exact text the agent plans to send, for example a
  message or document body. Up to 100,000 characters.
- `connection` (optional): a connection id, as `endos_list_connections` shows
  it. With it, the check applies that connection's own settings for email
  addresses, names and handles.

## Answer

On the Standard plan and during the trial:

- **Allowed**, or
- **Refused**, with each category found (for example an email address or a
  key) and a hint on what to change.

## What allowed means

Allowed is not a promise. On the Standard plan, a real call gets other checks
too, so it may still be refused or held. On the Free plan, a real call is not
checked.

## What it does not do

- It sends nothing to any connected service.
- It does not store the text and writes no call record.
- Endos limits how often it can be used, so it suits checking a draft before
  a call rather than repeated checks of small variations.

## Related tools

- `endos_explain_refusal` covers a call that was already refused, from its
  call id.
- `endos_list_connections` lists the connection ids this tool accepts.

A common sequence: check the draft once, change what a refused answer names,
then make the real call. Endos checks the real call too, so there is no need
to check the draft again.
