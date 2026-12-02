# Troubleshooting: Amazon Ergo with Endos MCP

Problems seen while testing on 2 December 2026, and what fixed them.

## Getting Ergo into the app

- **Codex answers 404 "model does not exist" for Ergo.** Codex's built-in `amazon-bedrock`
  provider uses a Bedrock endpoint where Ergo is not served. Use Amazon's custom
  `bedrock-runtime` provider ([codex/config.bedrock.toml](codex/config.bedrock.toml)) or
  OpenRouter ([codex/config.toml](codex/config.toml)).
- **Bedrock answers 401 and names a service control policy.** Your AWS organisation denies
  Bedrock API keys. That is an organisation setting; your AWS administrator can tell you which
  credentials are allowed. Our test account had this policy, so the test used OpenRouter.
- **Codex warns "Model metadata for `amazon/ergo-1.0` not found".** Harmless.
- **Claude Code warns that the model "isn't recognized".** Harmless. Your claude.ai connectors
  are off for that session.

## Signing in to Endos

- **Codex sign-in fails with "A parameter … was sent more than once".** Remove the
  `oauth_resource` line from the `[mcp_servers.endos]` entry in `~/.codex/config.toml`.
- **Claude Code shows `endos` as authenticated with only 7 tools.** Those are Endos's own tools,
  which an app can list before sign-in. In `/mcp`, choose **Clear authentication**, then
  **Authenticate**.
- **Your claude.ai Endos connector disappears in Claude Code.** Claude Code hides it while a
  project entry with the same address exists. Harmless: the project entry is the one in use.

## A call stopped, but not by Endos

- **Claude Code blocks a call before it reaches Endos.** In auto mode, Claude Code's own check
  can stop a tool call, for example as "Data Exfiltration" for text that looks like a key. That
  is Claude Code's check: Endos has no record of the call, and `endos_explain_refusal` has
  nothing to explain. A refusal from Endos says "Endos refused this call" and gives an Endos
  call id.
- **The model leaves a key out by itself.** Ergo sometimes removes a key from a call before
  sending it, so nothing reaches Endos to refuse. Whether it does varies from try to try.

## Other

- **Your own security tooling refuses Endos's tools.** Endos names your connections' tools
  `<connection>__<tool>`. A guard that splits `mcp__endos__<connection>__<tool>` at the last
  `__` sees a server called `endos__<connection>`. Allow those names, or match on the `endos`
  server.
- **A tool you also connected directly** can be reached around Endos. Keep only the Endos path.
- **New tools don't appear** after you add them on your Endos pages. Reconnect your app.
