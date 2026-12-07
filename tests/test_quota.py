from datetime import datetime

import pytest

from cheapgpt.chat.quota import MessageQuota, QuotaExceededError


def _quota_at(day):
    # Enero de 2024: el día 1 es lunes.
    return MessageQuota(clock=lambda: datetime(2024, 1, day, 12, 0, 0))


# Envía `times` mensajes y devuelve lo que respondió el último.
def _send(quota, times, plan, is_student=False, user_id="ana"):
    for _ in range(times):
        remaining = quota.register_message(user_id, plan, is_student)
    return remaining


@pytest.mark.parametrize(
    "plan, is_student, limit",
    [
        ("gratis", False, 4),
        ("gratis", True, 10),
        ("barato", False, 50),
        ("barato", True, 50),  # el beneficio de estudiante es solo para el plan gratis
    ],
)
def test_daily_limit_per_plan(plan, is_student, limit):
    quota = _quota_at(1)
    assert _send(quota, 1, plan, is_student) == limit - 1
    assert _send(quota, limit - 1, plan, is_student) == 0
    with pytest.raises(QuotaExceededError):
        quota.register_message("ana", plan, is_student)


def test_premium_plan_has_no_limit():
    assert _send(_quota_at(1), 100, "premium_economico") is None


def test_quota_resets_the_next_day():
    now = [datetime(2024, 1, 1, 12, 0, 0)]  # lista para poder cambiar la fecha durante el test
    quota = MessageQuota(clock=lambda: now[0])
    _send(quota, 4, "gratis")
    now[0] = datetime(2024, 1, 2, 12, 0, 0)
    assert _send(quota, 1, "gratis") == 3


def test_users_have_independent_quotas():
    quota = _quota_at(1)
    _send(quota, 4, "gratis", user_id="ana")
    assert _send(quota, 1, "gratis", user_id="beto") == 3


def test_invalid_plan_raises_value_error():
    with pytest.raises(ValueError):
        _quota_at(1).register_message("ana", "platino")
