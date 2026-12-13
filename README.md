# Hermes Language Gate

English-output guidance and heuristic final-response enforcement for a selected Hermes Kanban board.

## Purpose and use cases

Keep task reports consistent on one explicitly configured Kanban board without applying a global language preference to ordinary conversations. The output check uses limited language heuristics, not a general-purpose language classifier.

Typical use cases:

- Keep a shared engineering board's worker updates in English.
- Apply an English reporting convention to one board without changing a personal chat language.
- Replace a detected nonconforming final reply with a neutral status message while preserving the native task record.

## Installation

Requires [Hermes Agent](https://github.com/NousResearch/hermes-agent) 1.0.0 or a compatible later 1.x release with the native plugin manager.

```bash
hermes plugins install isyuricunha/hermes-language-gate --no-enable
hermes plugins doctor language-gate --ci
```

Set `HERMES_LANGUAGE_GATE_BOARD` as described below before enabling the plugin with `hermes plugins enable language-gate`. The setting must be present in the gateway process environment.

## Migrating an existing installation

The installed plugin ID is now `language-gate`. Existing installations using `ella-language-gate` must be migrated explicitly: the native Git updater does not rename non-catalog installations. Back up any plugin-local files, state and configuration first. Stop or disable the old instance using the native plugin manager, migrate its configuration entry and state to the new ID, and install the new name with the instructions above. Do not enable both names at once. Preserve existing state and permissions; do not use a forced reinstall to overwrite a different plugin.

## Update and removal

```bash
hermes plugins update language-gate
hermes plugins disable language-gate
```

Use the activation information printed by Hermes. Start a new session when required; restart an existing gateway only when idle if Hermes reports that it is necessary.

## Verification

Run `hermes --run-module unittest discover -s . -p test_compat.py` with Hermes 1.0 installed. Review the plugin and its permissions before enabling it.

## Configuration

Set `HERMES_LANGUAGE_GATE_BOARD` to the board to enforce English output on. An empty value disables the gate. The language detector is heuristic; it is not a general multilingual classifier.

## Releases

[![CI](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/isyuricunha/hermes-language-gate/actions/workflows/test.yml) [![Release](https://img.shields.io/github/v/release/isyuricunha/hermes-language-gate)](https://github.com/isyuricunha/hermes-language-gate/releases)

CI runs offline regression tests against a pinned Hermes runtime. Semantic Release maintains version stamps and the changelog after successful tests on `main`. Releases do not deploy to a running agent.

## Local preferences

Set `plugins.entries.language-gate.settings.board` to the exact Kanban board name and `settings.policy` in the same entry to a local reminder. An explicit board takes precedence over `HERMES_LANGUAGE_GATE_BOARD`. A blank board disables both hooks. Reload plugins after editing these settings.

## Release automation

After the test jobs pass on `main`, the workflow runs `@semantic-release/core` with locked dependencies under `release/`. Conventional Commits determine the next stable version. A release updates the version stamps and changelog, then verifies the Git tag and GitHub release. CI and documentation changes alone do not require a version bump.

Run `node --test release/manifest.test.mjs` from the checkout root with Node.js 26 to check version handling without publishing. After a release, fast-forward a clean development checkout with `git pull --ff-only`. Update the installed plugin separately with `hermes plugins update language-gate`.

If publication stops after a version commit, compare the tested commit, changelog, tag, Git notes and GitHub release before retrying. Restore only missing artifacts from the verified release commit. Never move a published tag.
