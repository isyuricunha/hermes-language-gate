"""English-only output guard for an explicitly selected Kanban board."""
from __future__ import annotations

import os
import re

BOARD_ENV = "HERMES_LANGUAGE_GATE_BOARD"
FALLBACK = (
    "This Kanban worker finished. The authoritative outcome is recorded "
    "in the task summary."
)

# Accented Latin characters are never required in an English-only worker result.
_LATIN_DIACRITICS = re.compile(r"[À-ÖØ-öø-ÿ]")

# High-signal Portuguese vocabulary, including common unaccented forms that
# models sometimes emit after an otherwise English turn. Deliberately avoid
# ambiguous short words such as "no", "as", "do", and "para".
_PORTUGUESE_WORDS = re.compile(
    r"\b(?:"
    r"agora|vou|deixe|tarefa|verificacao|correcao|concluido|concluida|"
    r"aprovado|aprovados|bloqueador|bloqueadores|mergeado|excluida|"
    r"testes|problema|encontrado|encontrada|fazer|aplicar|concluindo|"
    r"pousou|falha|sucesso|nenhum|nenhuma|tudo|segunda\s+avaliacao"
    r")\b",
    re.IGNORECASE,
)

_POLICY = (
    "Use English for the selected Kanban board. Write task reports, progress, "
    "and completion summaries in English. Record the task outcome through "
    "the native Kanban protocol."
)


def _active() -> bool:
    target = os.environ.get(BOARD_ENV, "").strip()
    return bool(target) and os.environ.get("HERMES_KANBAN_BOARD", "").strip() == target


def _contains_forbidden_language(text: str) -> bool:
    value = text or ""
    return bool(_LATIN_DIACRITICS.search(value) or _PORTUGUESE_WORDS.search(value))


def _inject_policy(**kwargs):
    del kwargs
    if not _active():
        return None
    return {"context": _POLICY}


def _transform_final(response_text: str, **kwargs):
    del kwargs
    if not _active() or not _contains_forbidden_language(response_text):
        return None
    return FALLBACK


def register(ctx):
    ctx.register_hook("pre_llm_call", _inject_policy)
    ctx.register_hook("transform_llm_output", _transform_final)
