from datetime import datetime

import pytest

from cheapgpt.app import create_app
from cheapgpt.llm.client import FakeLLMClient

EXCUSE_FORM = {
    "name": "Ana",
    "plan": "gratis",
    "months_as_customer": "0",
    "service": "chat",
    "severity": "grave",
    "days_down": "3",
}


def _app_on(day):
    # Enero de 2030: los días 1 a 3 son martes a jueves.
    app = create_app(llm=FakeLLMClient(), clock=lambda: datetime(2030, 1, day, 12, 0, 0))
    app.testing = True
    return app.test_client()


@pytest.mark.parametrize(
    "url, expected_text",
    [("/", "Enviar"), ("/planes", "Barato"), ("/reclamo", "Enviar reclamo"), ("/excusas", "Girar la ruleta")],
)
def test_get_pages(client, url, expected_text):
    response = client.get(url)
    assert response.status_code == 200
    assert expected_text in response.get_data(as_text=True)


def test_post_chat_shows_reply_and_remaining_messages():
    response = _app_on(1).post("/", data={"mood": "chistoso", "plan": "gratis", "message": "hola"})
    body = response.get_data(as_text=True)
    assert "Tu asistente de confianza" in body
    assert "Te quedan 3 mensaje(s) hoy" in body


def test_post_chat_after_four_free_messages_shows_quota_error():
    client = _app_on(2)
    for _ in range(4):
        client.post("/", data={"mood": "chistoso", "plan": "gratis", "message": "hola"})
    body = client.post("/", data={"mood": "chistoso", "plan": "gratis", "message": "otro"}).get_data(as_text=True)
    assert "Se acabaron tus mensajes de hoy" in body
    assert "otro" not in body


def test_post_chat_with_invalid_plan_shows_error():
    response = _app_on(3).post("/", data={"mood": "chistoso", "plan": "platino", "message": "hola"})
    assert "Plan invalido" in response.get_data(as_text=True)


def test_post_complaint(client):
    ok = client.post(
        "/reclamo",
        data={"name": "Ana", "email": "ana@example.com", "message": "Tengo un problema con el servicio."},
    )
    assert "CHEAP-0001" in ok.get_data(as_text=True)
    error = client.post("/reclamo", data={"name": "", "email": "ana@example.com", "message": "algo"})
    assert "Error" in error.get_data(as_text=True)


def test_post_excuses(client):
    body = client.post("/excusas", data=EXCUSE_FORM).get_data(as_text=True)
    assert "Excusa oficial N° 001" in body
    assert "44 dias habiles" in body
    assert "Servicio mas caido hoy: el chat" in body
    error = client.post("/excusas", data={**EXCUSE_FORM, "days_down": "-1"})
    assert "Error" in error.get_data(as_text=True)
