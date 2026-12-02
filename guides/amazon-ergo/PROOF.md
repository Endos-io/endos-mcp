# What was tested: Endos MCP with Amazon Ergo

**Date:** 2 December 2026. **Model:** Amazon Ergo (`amazon/ergo-1.0`), reached through
OpenRouter. **Apps:** Codex 0.154.0, and Claude Code 2.1.286 (sign-in) and 2.1.334 (the run on
Ergo). **Endos:** the online connection,
`https://app.endos.io/mcp`, on a test account on the Standard plan. **The tool:** DeepWiki's
`ask_wiki_question`, added on the Endos pages.

Every key in these tests was fake: made up for the test, and no one's real key.

## Results

| Check | Codex | Claude Code |
| :--- | :--- | :--- |
| The model really was Ergo | Yes: Codex's `/status`, and OpenRouter's activity page showed every request in the run went to Ergo | Yes: Claude Code's `/status`, and Ergo answered "I'm Ergo, an AI assistant made by Amazon" |
| Signed in to Endos, from signed out | Yes, after removing the `oauth_resource` line (see [TROUBLESHOOTING.md](TROUBLESHOOTING.md)) | Yes, signed in on Claude Code's usual Claude model; the same entry then worked on Ergo |
| Ergo made a tool call through Endos | Yes: `endos_get_status`, then a DeepWiki question; the call shows as Completed on the Endos pages | Yes: the same two calls |
| Endos refused a call carrying a key | Yes: the call was not sent, and shows as Refused on the Endos pages | Not reached: with Claude Code's auto mode on, its own check blocked the call; with auto mode off, Ergo declined to send it even with the user's approval. Endos's pre-check confirmed it would refuse the text |

## What we saw

- **Endos found a key the model did not.** In Codex, the user pasted a `curl` command with an
  `Authorization: Basic` header and asked why it returned 401. The header held a fake Stripe key
  in base64. Ergo sent the header unchanged. Endos decoded it, found the key and refused the
  call. Ergo then sent the question again without the key and answered the user.
- **Ergo often leaves keys out by itself.** A fake GitHub token and a fake Stripe key, written
  plainly, were removed or replaced by Ergo before it called the tool, so nothing reached Endos.
- **The model's behaviour varied.** On a second try of the base64 example in the same session,
  Ergo spotted the key itself and left it out, and again as the first message of a fresh
  conversation. Endos's check runs on each call either way.
- **Ergo used Endos's pre-check by itself.** In Codex, asked to send a fake token, Ergo first ran
  `endos_check_before_sending`, was told the call would be refused, and did not send it.
- **The two apps behaved differently.** In Codex, Ergo sent the call once told the token was
  fake, and Endos refused it. In Claude Code, the call was stopped before Endos.

## Not tested

- Ergo through Amazon Bedrock end to end.
- The Local Helper, with either app.
- Tools that need their own sign-in.
- Long sessions (sign-in refresh) and agents with many tools.
