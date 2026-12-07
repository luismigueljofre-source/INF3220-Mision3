# Humores del bot, system prompt y formateo de respuestas.

from __future__ import annotations

MOODS = ("chistoso", "sarcastico", "dramatico")

_SYSTEM_PROMPTS = {
    "chistoso": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y muy chistoso. "
        "Responde en español, con humor liviano, sin dejar de ser útil."
    ),
    "sarcastico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y sarcastico. "
        "Responde en español, con ironia, sin dejar de ser util."
    ),
    "dramatico": (
        "Eres cheapGPT, un asistente de servicio al cliente barato y extremadamente dramatico. "
        "Responde en español, como si cada consulta fuera una tragedia, sin dejar de ser util."
    ),
}


def system_prompt_for(mood: str) -> str:
    return _SYSTEM_PROMPTS.get(mood, _SYSTEM_PROMPTS["chistoso"])


_MOOD_STYLE = {
    "chistoso": ("😂", "(confianza baja)"),
    "sarcastico": ("🙄", "(no te hagas ilusiones)"),
    "dramatico": ("😭", "(entre lagrimas)"),
}

MAX_REPLY_LENGTH = 280
SPONSOR_NOTE = "(Respuesta patrocinada por cheapGPT: barato, pero honesto... a veces)"


def _truncate(text: str) -> str:
    trimmed = text.strip()
    if len(trimmed) > MAX_REPLY_LENGTH:
        trimmed = trimmed[: MAX_REPLY_LENGTH - 3] + "..."
    return trimmed


def format_reply(raw_reply: str, mood: str, include_signature: bool = True) -> str:
    if mood not in _MOOD_STYLE:
        raise ValueError(f"Humor invalido: {mood}")

    emoji, signature_tail = _MOOD_STYLE[mood]
    reply = f"{emoji} {_truncate(raw_reply)}\n\n{SPONSOR_NOTE}"
    if include_signature:
        reply += f"\n— Tu asistente de confianza {signature_tail}"
    return reply
