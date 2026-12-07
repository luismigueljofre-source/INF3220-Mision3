# Calculo del precio total de un plan de cheapGPT.

from __future__ import annotations

PRICES = {"gratis": 0, "barato": 4990, "premium_economico": 9990}
YEARLY_MONTHS = 12
SEMESTER_MONTHS = 6
YEARLY_DISCOUNT = 0.15
SEMESTER_DISCOUNT = 0.05
IVA = 0.19


def calculate_plan_price(plan: str, months: int) -> int:
    if months < 1:
        raise ValueError("La cantidad de meses debe ser al menos 1")
    if plan not in PRICES:
        raise ValueError(f"Plan invalido: {plan}")

    if months >= YEARLY_MONTHS:
        descuento = YEARLY_DISCOUNT
    elif months >= SEMESTER_MONTHS:
        descuento = SEMESTER_DISCOUNT
    else:
        descuento = 0.0

    subtotal = PRICES[plan] * months * (1 - descuento)
    total_con_iva = subtotal * (1 + IVA)
    return round(total_con_iva)
