# Hermes Language Gate

A standalone extension for Hermes Agent.

## Installation

Requires [Hermes Agent](https://github.com/NousResearch/hermes-agent) 1.0 with the native plugin manager.

```bash
hermes plugins install isyuricunha/hermes-language-gate --no-enable
hermes plugins doctor ella-language-gate --ci
```

Set `HERMES_LANGUAGE_GATE_BOARD` as described below before enabling the plugin with `hermes plugins enable ella-language-gate`. The setting must be present in the gateway process environment.

## Update and removal

```bash
hermes plugins update ella-language-gate
hermes plugins disable ella-language-gate
```

Use the activation information printed by Hermes. Start a new session when required; restart an existing gateway only when idle if Hermes reports that it is necessary.

## Verification

Run `hermes --run-module unittest discover -s . -p test_compat.py` with Hermes 1.0 installed. Review the plugin and its permissions before enabling it.

## Configuration

Set `HERMES_LANGUAGE_GATE_BOARD` to the board to enforce English output on. An empty value disables the gate. The language detector is heuristic; it is not a general multilingual classifier.

## Releases

[![CI](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml) [![Release](https://img.shields.io/github/v/release/isyuricunha/hermes-language-gate)](https://github.com/isyuricunha/hermes-language-gate/releases)

CI runs offline regression tests against a pinned Hermes runtime. Semantic Release maintains version stamps and the changelog after successful tests on `main`. Releases do not deploy to a running agent.
