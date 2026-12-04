# Amazon Ergo in Codex and Claude Code, with Endos checking the tool calls

> [!NOTE]
> **Tested on 2 and 3 December 2026, in Codex and in Claude Code.** Ergo was reached through OpenRouter.
> In both apps, Endos refused Ergo's tool calls that carried a fake key. [See the results](PROOF.md)
>
> **To see a call refused, as in our test, you need the Standard plan.** Your first month is free.
> On the Free plan, Endos records each call but does not check or refuse anything.

Amazon Ergo is a model. Codex and Claude Code are apps that can run it. Endos MCP sits between
the app and its MCP tools, and checks the calls the agent makes to those tools.

Tested on 2 and 3 December 2026, with Ergo reached through OpenRouter: Codex 0.154.0 and Claude Code
2.1.334. What was tested, and what happened: [PROOF.md](PROOF.md). Problems seen on the way:
[TROUBLESHOOTING.md](TROUBLESHOOTING.md).

![Codex running Amazon Ergo: Endos refuses a tool call that carries a fake key, and the agent retries without it](https://github.com/user-attachments/assets/3dae2f8a-0683-435f-9da2-b2c59855e4ce)

An Amazon Ergo agent in Codex, reached through OpenRouter, tried to send a fake API key through
an MCP tool call. Endos refused the call before it left, and the agent retried without the key.
The key in the clip is made up. Ergo's own text calls it a live credential, but it is not one.

If this guide is useful, a ⭐ on the repo helps others find it.

## Quick start

First, check that Ergo answers in your app ([step 1](#1-get-ergo-working-in-your-app-first)).

1. Add Endos to your app.
   - **Codex:** add this to `~/.codex/config.toml`, then run `codex mcp login endos`.

     ```toml
     [mcp_servers.endos]
     url = "https://app.endos.io/mcp"
     ```

   - **Claude Code:** in your project folder, run the command below. Then in Claude Code, run
     `/mcp`, choose `endos`, then **Authenticate**.

     ```sh
     claude mcp add --transport http --scope project endos https://app.endos.io/mcp
     ```

2. Sign in with your email link. Choose **A new agent for this app** and press **Allow**.
3. Start your app on Ergo. For Claude Code, use
   [claude-code/claude-on-ergo.sh](claude-code/claude-on-ergo.sh).
4. Ask your agent: "Run endos_get_status and tell me what it says." The call then shows on your
   Endos pages.

The full steps, with what each page should say: [Codex](#2-codex) and
[Claude Code](#3-claude-code).

## What Endos does here, and what it does not

- **Endos checks your Ergo agent's MCP tool calls. Only those.** Codex and Claude Code do much
  of their work with their own built-in actions: the shell, reading and writing files, git.
  Those do not go through MCP, so Endos does not see them.
- **Endos is a cloud service.** Checked calls go through `app.endos.io`.
- **Endos does not talk to the model.** It sees the same tool calls whichever model the app
  runs. These steps also work with each app's usual model.
- **On the Free plan, Endos records each call and checks nothing.** Refusing a call that carries
  a key needs the Standard plan. Prices are under [Pricing](../../README.md#pricing).
- **Tested through OpenRouter only.** Ergo through Amazon Bedrock was not tested end to end with
  Endos (see [the Bedrock settings](codex/config.bedrock.toml)).
- **Tested with the online connection only.** The [Local Helper](../../README.md#local-helper)
  was not part of this test.

## 1. Get Ergo working in your app first

Check that Ergo answers in your app before you add Endos, so a model problem is not mistaken
for an Endos one.

- **Through OpenRouter** (what the test used): an OpenRouter key, set in your terminal as
  `OPENROUTER_API_KEY`. The model name is `amazon/ergo-1.0`. Your requests then go through
  OpenRouter as well as the model provider: see
  [OpenRouter's privacy policy](https://openrouter.ai/privacy) before you send it real code.
- **Through Amazon Bedrock:** Amazon's page
  [Use Amazon Ergo-1.0 with coding tools](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html).

## 2. Codex

1. Put the settings from [codex/config.toml](codex/config.toml) in `~/.codex/config.toml`.
   They set Ergo through OpenRouter and add Endos:

   ```toml
   [mcp_servers.endos]
   url = "https://app.endos.io/mcp"
   ```

   The Endos entry has no `oauth_resource` line. Codex 0.154.0 sends Endos's address by
   itself; with the line, it sends it twice and Endos refuses the sign-in.
2. Set your key, then sign in:

   ```sh
   export OPENROUTER_API_KEY='…'
   codex mcp login endos
   ```

3. A browser opens on Endos's **Sign in first** page, naming Codex. Sign in with your email link
   in the same browser.
4. On **Allow this app to use Endos?**, check that it says Codex, from chatgpt.com, sending you
   back to 127.0.0.1. Choose **A new agent for this app** and press **Allow**. The terminal shows
   "Successfully logged in to MCP server 'endos'".
5. Start Codex. `/mcp` shows `endos` connected.

## 3. Claude Code

Anthropic does not support using Claude Code with models other than Claude through a gateway
such as OpenRouter, so this set-up can stop working with any Claude Code update. On 2 December
2026 it worked with Claude Code 2.1.334, tool calls included. Endos works the same way with
Claude Code on Claude models.

1. Add Endos, in your project folder:

   ```sh
   claude mcp add --transport http --scope project endos https://app.endos.io/mcp
   ```

   This writes `.mcp.json` in that folder. When Claude Code first starts there, choose **Use
   this MCP server**.
2. Sign in. In Claude Code, run `/mcp`, choose `endos`, then **Authenticate**. Sign in with your
   email link in the same browser. On **Allow this app to use Endos?**, check that it says Claude
   Code, from claude.ai, sending you back to localhost. Choose **A new agent for this app** and
   press **Allow**. In the test, this sign-in was done on Claude Code's usual Claude model
   (2.1.286), and the signed-in entry was then used on Ergo. The sign-in is between Claude Code
   and Endos, not the model.
3. Start Claude Code on Ergo with [claude-code/claude-on-ergo.sh](claude-code/claude-on-ergo.sh),
   in the same folder. It sets OpenRouter as the model address for that one launch; your usual
   `claude` is unchanged. It reads your key from `OPENROUTER_API_KEY` and stores no key. In that
   launch, OpenRouter bills the usage, not your Claude plan, and your claude.ai connectors are
   off (Claude Code shows a warning).

## 4. Check it works

1. Ask your agent: "Run endos_get_status and tell me what it says." It shows whether the agent
   is approved and which connections work.
2. Add a tool on your Endos pages (**Your online tools → Add a tool**), then reconnect your app.
3. Make one ordinary call with that tool, and check that it appears on your Endos pages.

In auto mode, Claude Code's own check can block an obvious key before it is sent, so you may
not see Endos refuse one. To see Endos's check directly, ask the agent to run
`endos_check_before_sending` on text containing a made-up key, for example `ghp_` followed by
36 random letters and digits. On Standard, it answers that a real call would be refused. Do not
use a real key.
