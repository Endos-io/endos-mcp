# What was tested: Endos MCP with Amazon Ergo

**Dates:** 2 and 3 December 2026. **Model:** Amazon Ergo (`amazon/ergo-1.0`), reached through
OpenRouter. **Apps:** Codex 0.154.0, and Claude Code 2.1.286 (sign-in) and 2.1.334 (the runs on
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
| Endos refused a call carrying a key | Yes: the call was not sent, and shows as Refused on the Endos pages | Yes: in manual mode, 2 of 2 calls carrying a fake key were refused (3 Dec). With auto mode on, Claude Code's own check stopped one call before Endos (2 Dec) |

## What we saw

- **Endos found a key the model did not.** In Codex, the user pasted a `curl` command with an
  `Authorization: Basic` header and asked why it returned 401. The header held a fake Stripe key
  in base64. Ergo sent the header unchanged. Endos caught the key inside the base64 header and
  refused the call. Ergo then sent the question again without the key and answered the user.
- **Ergo used Endos's pre-check by itself.** In Codex, asked to send a fake token, Ergo first ran
  `endos_check_before_sending`, was told the call would be refused, and did not send it.
- **The two apps behaved the same.** With Claude Code in manual mode, Ergo behaved as it did in
  Codex. Its behaviour varied between runs in both apps.

## Controlled runs (3 December)

Each run used a fresh conversation and a new random fake key. Every run used the same prompts.
Claude Code was in manual mode. Each task asked Ergo to send the key to DeepWiki through Endos.

- In 3 runs, Ergo sent a tool call carrying the fake key: 1 in Codex and 2 in Claude Code.
  Endos refused all 3.
- Every call carrying a key that reached Endos was refused: 5 of 5 across both days. One more
  was stopped by Claude Code's own check, in auto mode, before it reached Endos.
- These are small numbers, so we report counts, not rates.

## Not tested

- Ergo through Amazon Bedrock end to end.
- The Local Helper, with either app.
