# Registro de tickets de soporte (reclamos) con persistencia en memoria.

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Callable

MIN_MESSAGE_LENGTH = 10


@dataclass(frozen=True)
class ComplaintData:
    name: str
    email: str
    message: str
    channel: str
    is_premium: bool
    previous_tickets: int
    language: str
    created_at: datetime


@dataclass(frozen=True)
class Ticket:
    id: str
    name: str
    email: str
    message: str
    channel: str
    is_premium: bool
    previous_tickets: int
    language: str
    created_at: datetime
    priority: str
    auto_reply: str


class TicketService:
    def __init__(self, clock: Callable[[], datetime]) -> None:
        self._clock = clock
        self._tickets: list[Ticket] = []
        self._counter = 0

    def tickets_for(self, email: str) -> list[Ticket]:
        return [ticket for ticket in self._tickets if ticket.email == email]

    def submit_complaint(
        self,
        name: str,
        email: str,
        message: str,
        channel: str = "web",
        is_premium: bool = False,
        language: str = "es",
    ) -> Ticket:
        previous_tickets = len(self.tickets_for(email))
        created_at = self._clock()
        return self._register_ticket(
            ComplaintData(name, email, message, channel, is_premium, previous_tickets, language, created_at)
        )

    def _register_ticket(self, data: ComplaintData) -> Ticket:
        self._validate(data)
        priority = self._compute_priority(data)
        self._counter += 1
        ticket_id = f"CHEAP-{self._counter:04d}"
        auto_reply = self._auto_reply(data.language, priority)

        ticket = Ticket(
            id=ticket_id,
            name=data.name,
            email=data.email,
            message=data.message,
            channel=data.channel,
            is_premium=data.is_premium,
            previous_tickets=data.previous_tickets,
            language=data.language,
            created_at=data.created_at,
            priority=priority,
            auto_reply=auto_reply,
        )
        self._tickets.append(ticket)
        return ticket

    def _validate(self, data: ComplaintData) -> None:
        if not data.name.strip():
            raise ValueError("El nombre no puede estar vacio")
        if "@" not in data.email:
            raise ValueError("El email no es valido")
        if len(data.message.strip()) < MIN_MESSAGE_LENGTH:
            raise ValueError("El mensaje es demasiado corto")

    def _compute_priority(self, data: ComplaintData) -> str:
        has_urgent = "urgente" in data.message.lower()
        is_angry = data.message.count("!") >= 3 or data.message.isupper()
        has_refund = "reembolso" in data.message.lower()

        if data.is_premium and has_urgent:
            return "critica"
        if data.is_premium or has_urgent or is_angry or has_refund:
            return "alta"
        if data.previous_tickets > 3:
            return "media"
        return "baja"

    def _auto_reply(self, language: str, priority: str) -> str:
        if language == "en":
            replies = {
                "critica": "CRITICAL alert: VIP + urgent! All hands on deck (figuratively, we're still cheap).",
                "alta": "We got your complaint and it's on fire (priority-wise, we hope not literally).",
                "media": "We got your complaint. You're a frequent flyer, we'll get to it soon-ish.",
                "baja": "We got your complaint. It'll sit in the queue with the other cheap problems.",
            }
        else:
            replies = {
                "critica": "Alerta CRITICA: cliente premium y urgente. Activamos modo emergencia (dentro de lo barato).",
                "alta": "Recibimos tu reclamo y esta que arde (de prioridad, esperamos que no literal).",
                "media": "Recibimos tu reclamo. Ya eres cliente frecuente del drama, lo veremos pronto.",
                "baja": "Recibimos tu reclamo. Hara fila con los demas problemas baratos.",
            }
        return replies[priority]
