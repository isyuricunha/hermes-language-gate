# Hermes Language Gate

A standalone extension for Hermes Agent.

## Verification

Run `hermes --run-module unittest discover -s . -p test_compat.py` with Hermes 1.0 installed. Review the plugin and its permissions before enabling it.

## Configuration

Set `HERMES_LANGUAGE_GATE_BOARD` to the board to enforce English output on. An empty value disables the gate. The language detector is heuristic; it is not a general multilingual classifier.

## Releases

[![CI](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml) [![Release](https://img.shields.io/github/v/release/isyuricunha/hermes-language-gate)](https://github.com/isyuricunha/hermes-language-gate/releases)

CI runs offline regression tests against a pinned Hermes runtime. Semantic Release maintains version stamps and the changelog after successful tests on `main`. Releases do not deploy to a running agent.
