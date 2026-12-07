import pytest

from cheapgpt.billing.pricing import calculate_plan_price


@pytest.mark.parametrize(
    "plan, months, expected",
    [
        ("gratis", 1, 0),
        ("gratis", 12, 0),
        ("barato", 1, 5938),  # sin descuento
        ("barato", 5, 29690),
        ("barato", 6, 33847),  # 5% desde 6 meses
        ("barato", 11, 62053),
        ("barato", 12, 60569),  # 15% desde 12 meses
        ("premium_economico", 1, 11888),
        ("premium_economico", 6, 67762),
        ("premium_economico", 12, 121259),
    ],
)
def test_plan_price(plan, months, expected):
    assert calculate_plan_price(plan, months) == expected


@pytest.mark.parametrize("plan, months", [("inexistente", 1), ("barato", 0), ("barato", -3)])
def test_invalid_input_raises_value_error(plan, months):
    with pytest.raises(ValueError):
        calculate_plan_price(plan, months)
