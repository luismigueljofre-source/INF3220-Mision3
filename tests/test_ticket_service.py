import pytest

VALID_MESSAGE = "Tengo un problema con el servicio, por favor ayuden."


def _submit(ticket_service, message=VALID_MESSAGE, email="ana@example.com", **kwargs):
    return ticket_service.submit_complaint("Ana", email, message, **kwargs)


def test_ticket_ids_increment(ticket_service):
    assert _submit(ticket_service).id == "CHEAP-0001"
    assert _submit(ticket_service).id == "CHEAP-0002"


@pytest.mark.parametrize(
    "name, email, message",
    [
        ("   ", "ana@example.com", VALID_MESSAGE),
        ("Ana", "ana-sin-arroba.com", VALID_MESSAGE),
        ("Ana", "ana@example.com", "corto"),
    ],
)
def test_invalid_complaint_raises_value_error(ticket_service, name, email, message):
    with pytest.raises(ValueError):
        ticket_service.submit_complaint(name, email, message)


def test_default_priority_is_low_with_spanish_reply(ticket_service):
    ticket = _submit(ticket_service)
    assert ticket.priority == "baja"
    assert ticket.auto_reply == "Recibimos tu reclamo. Hara fila con los demas problemas baratos."


def test_premium_gets_high_priority(ticket_service):
    assert _submit(ticket_service, is_premium=True).priority == "alta"


def test_urgent_message_gets_high_priority(ticket_service):
    assert _submit(ticket_service, "Esto es URGENTE, necesito ayuda ya.").priority == "alta"


def test_more_than_three_previous_tickets_gets_medium_priority(ticket_service):
    for _ in range(3):
        _submit(ticket_service)
    assert _submit(ticket_service).priority == "baja"  # 3 anteriores
    assert _submit(ticket_service).priority == "media"  # 4 anteriores


def test_english_auto_replies(ticket_service):
    assert "queue" in _submit(ticket_service, language="en").auto_reply
    assert "fire" in _submit(ticket_service, is_premium=True, language="en").auto_reply
    for _ in range(2):
        _submit(ticket_service)
    assert "frequent flyer" in _submit(ticket_service, language="en").auto_reply


def test_tickets_for_filters_by_email(ticket_service):
    _submit(ticket_service)
    _submit(ticket_service, email="beto@example.com")
    _submit(ticket_service)
    assert len(ticket_service.tickets_for("ana@example.com")) == 2
    assert ticket_service.tickets_for("nadie@example.com") == []

@pytest.mark.parametrize(
    "message",
    [
        "Quiero un reembolso de mi plan",
        "Quiero un REEMBOLSO de mi plan",
        "Quiero un ReEmBoLsO de mi plan",
    ],
)
def test_refund_request_gets_high_priority(ticket_service, message):
    ticket = _submit(ticket_service, message, is_premium=False)
    assert ticket.priority == "alta"


def test_message_without_refund_keeps_low_priority(ticket_service):
    ticket = _submit(
        ticket_service,
        "La app anda muy lenta",
        is_premium=False,
    )
    assert ticket.priority == "baja"

def test_angry_message_with_three_exclamation_marks_gets_high_priority(ticket_service):
    ticket = _submit(
        ticket_service,
        message="Esto no funciona!!!",
        email="reclamo1@example.com",
    )
    assert ticket.priority == "alta"


def test_angry_message_in_uppercase_gets_high_priority(ticket_service):
    ticket = _submit(
        ticket_service,
        message="NADA FUNCIONA EN ESTA APP",
        email="reclamo2@example.com",
    )
    assert ticket.priority == "alta"


def test_message_with_two_exclamation_marks_keeps_low_priority(ticket_service):
    ticket = _submit(
        ticket_service,
        message="Esto no funciona!!",
        email="reclamo3@example.com",
    )
    assert ticket.priority == "baja"


def test_premium_and_urgent_gets_critical_priority_and_replies(ticket_service):
    ticket_es = _submit(
        ticket_service,
        message="Es urgente, no puedo entrar a mi cuenta.",
        is_premium=True,
        language="es",
    )
    assert ticket_es.priority == "critica"
    assert "CRITICA" in ticket_es.auto_reply

    ticket_en = _submit(
        ticket_service,
        message="This is URGENTE right now.",
        email="otro@example.com",
        is_premium=True,
        language="en",
    )

    assert ticket_en.priority == "critica"
    assert "CRITICAL" in ticket_en.auto_reply
