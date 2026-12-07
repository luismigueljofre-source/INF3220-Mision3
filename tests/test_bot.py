import pytest

from cheapgpt.chat.bot import CheapGPTBot
from cheapgpt.chat.persona import MOODS
from cheapgpt.llm.client import LLMClient


# Devuelve una respuesta más larga que el límite de truncado.
class _LongReplyLLM(LLMClient):
    def complete(self, system_prompt, messages):
        return "x" * 300


@pytest.mark.parametrize("mood", MOODS)
def test_only_first_reply_has_signature(fake_llm, mood):
    bot = CheapGPTBot(fake_llm)
    assert "Tu asistente de confianza" in bot.reply("primer mensaje", mood)
    assert "Tu asistente de confianza" not in bot.reply("segundo mensaje", mood)


@pytest.mark.parametrize("mood", MOODS)
def test_long_reply_gets_truncated(mood):
    reply = CheapGPTBot(_LongReplyLLM()).reply("cuentame algo largo", mood)
    assert ("x" * 277 + "...") in reply  # 280 caracteres en total
    assert "x" * 278 not in reply


def test_invalid_mood_raises_value_error(fake_llm):
    with pytest.raises(ValueError):
        CheapGPTBot(fake_llm).reply("hola", "furioso")


def test_reply_updates_history(fake_llm):
    bot = CheapGPTBot(fake_llm)
    bot.reply("hola", "chistoso")
    assert [m.role for m in bot.history] == ["user", "assistant"]
