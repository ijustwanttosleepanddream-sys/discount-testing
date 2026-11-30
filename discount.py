from decimal import ROUND_HALF_UP, Decimal, InvalidOperation


# Пары (минимальная сумма заказа, скидка в процентах), по убыванию порога
DISCOUNTS = (
    (Decimal("1000"), Decimal("15")),
    (Decimal("500"), Decimal("10")),
    (Decimal("100"), Decimal("5")),
)
NO_DISCOUNT = Decimal("0")
PERCENT_BASE = Decimal("100")


def parse_positive(text):
    """Вернуть положительное число из строки или вызвать ValueError."""
    try:
        value = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError("введите число") from None
    if not value.is_finite() or value <= 0:
        raise ValueError("число должно быть положительным")
    return value


try:
    price = parse_positive(input("Введите цену: "))
    count = parse_positive(input("Введите количество: "))
except ValueError as error:
    raise SystemExit(f"Ошибка: {error}")

total = price * count
disc = NO_DISCOUNT
for threshold, percent in DISCOUNTS:
    if total >= threshold:
        disc = percent
        break
total2 = total - total * disc / PERCENT_BASE
total2 = total2.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
print(f"Сумма со скидкой: {total2:.2f}")
