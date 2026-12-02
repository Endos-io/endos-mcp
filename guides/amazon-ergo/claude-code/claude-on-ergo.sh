#!/bin/sh
# Start Claude Code on Amazon Ergo through OpenRouter, for this one launch.
# Your usual `claude` is unchanged. Tested with Claude Code 2.1.334 on 2 December 2026.
# Reads your OpenRouter key from OPENROUTER_API_KEY; no key is stored here.
# Anthropic does not support non-Claude models in Claude Code, so this can stop working
# with any Claude Code update.

if [ -z "$OPENROUTER_API_KEY" ]; then
  echo "OPENROUTER_API_KEY is not set in this terminal. Run: export OPENROUTER_API_KEY='...'" >&2
  exit 1
fi

ANTHROPIC_BASE_URL="https://openrouter.ai/api" \
ANTHROPIC_AUTH_TOKEN="$OPENROUTER_API_KEY" \
ANTHROPIC_API_KEY="" \
ANTHROPIC_DEFAULT_FABLE_MODEL="amazon/ergo-1.0" \
ANTHROPIC_DEFAULT_OPUS_MODEL="amazon/ergo-1.0" \
ANTHROPIC_DEFAULT_SONNET_MODEL="amazon/ergo-1.0" \
ANTHROPIC_DEFAULT_HAIKU_MODEL="amazon/ergo-1.0" \
CLAUDE_CODE_SUBAGENT_MODEL="amazon/ergo-1.0" \
exec claude --model amazon/ergo-1.0 "$@"
