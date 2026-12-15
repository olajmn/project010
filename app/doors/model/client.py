"""
The one boundary every model call passes through, local or hosted: a
whole chat in, raw text out. Callers interpret that text; this module does
not.

MODEL and OPENROUTER_MODEL are the only places the concrete model is
named, so a swap is a one-line change here (see
workflow/docs/05-decisions.md). TEMPERATURE is likewise set once here for
every call — not per call site.

think=False is unconditional, not a qwen-specific branch. Some
models expose a separate thinking channel; left on, it has taken 3+
minutes and returned empty `content` because the trace consumed the
response (workflow/docs/05-decisions.md #21). Models without that channel
ignore the flag.

PROVIDER is Ollama unless CHAT_PROVIDER=openrouter is set: the hosted
model is for the public demo only (workflow/docs/05-decisions.md #70), so it is
never chosen by default.
"""

# Contents
#
# 1. Settings
#    - MODEL
#    - OPENROUTER_MODEL
#    - TEMPERATURE
#    - CONTEXT_TOKENS
#    - PROMPT_TOKENS
#    - PROVIDERS
#    - PROVIDER
#    - MODEL_IN_USE
#
# 2. Sending
#    - send_chat()

import os

import ollama

from doors.model import openrouter

# 1. Settings

MODEL = "qwen3.5:9b"

# The same model as MODEL, hosted; used only when PROVIDER is "openrouter".
OPENROUTER_MODEL = "qwen/qwen3.5-9b"

# Low and global: replies drift less. Callers do not override — one
# dial for the agent.
TEMPERATURE = 0.2

# Context the local model is asked for; Ollama's own default is 4,096
# tokens and drops the oldest turns of a longer prompt without saying so.
# 32,768 costs about 0.6 GB more memory than the default (measured
# 2026-10-24, workflow/docs/05-decisions.md #77).
CONTEXT_TOKENS = 32_768
# What a prompt may use, leaving room for the reply (faculties/budget.py).
PROMPT_TOKENS = CONTEXT_TOKENS - 2_048

PROVIDERS = ("ollama", "openrouter")
PROVIDER = os.environ.get("CHAT_PROVIDER", "").strip().lower() or "ollama"
if PROVIDER not in PROVIDERS:
    # Fails at startup: a typo must not silently fall back to another model.
    raise ValueError(f"CHAT_PROVIDER must be one of {PROVIDERS}, not {PROVIDER!r}")

MODEL_IN_USE = OPENROUTER_MODEL if PROVIDER == "openrouter" else MODEL


# 2. Sending


def send_chat(messages: list[dict]) -> str:
    """Send a whole conversation (`[{role, content}]`, system first,
    then alternating user/assistant) and return the raw reply text."""
    if PROVIDER == "openrouter":
        return openrouter.chat(OPENROUTER_MODEL, messages, TEMPERATURE)
    response = ollama.chat(
        model=MODEL,
        think=False,
        options={"temperature": TEMPERATURE, "num_ctx": CONTEXT_TOKENS},
        messages=messages,
    )
    return response["message"]["content"]
