from decimal import Decimal, InvalidOperation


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
if total >= 1000:
    disc = 15
elif total >= 500:
    disc = 10
elif total >= 100:
    disc = 5
else:
    disc = 0
total2 = total - total * disc / 100
print("Сумма со скидкой:", total2)
