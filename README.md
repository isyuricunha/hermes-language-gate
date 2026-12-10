# Hermes Language Gate

A standalone extension for Hermes Agent.

## Verification

Run `hermes --run-module unittest discover -s . -p test_compat.py` with Hermes 1.0 installed. Review the plugin and its permissions before enabling it.

## Configuration

Set `HERMES_LANGUAGE_GATE_BOARD` to the board to enforce English output on. An empty value disables the gate. The language detector is heuristic; it is not a general multilingual classifier.
