"""Калькулятор скидок: считает сумму заказа с учётом скидки."""

from decimal import ROUND_HALF_UP, Decimal, InvalidOperation

# Пары (минимальная сумма заказа, скидка в процентах), по убыванию порога
DISCOUNTS = (
    (Decimal("1000"), Decimal("15")),
    (Decimal("500"), Decimal("10")),
    (Decimal("100"), Decimal("5")),
)
NO_DISCOUNT = Decimal("0")
PERCENT_BASE = Decimal("100")
CENT = Decimal("0.01")
# Техническое ограничение, защищающее от переполнения при расчётах
MAX_VALUE = Decimal("1000000000")


def parse_positive(text):
    """Вернуть положительное число из строки или вызвать ValueError."""
    try:
        value = Decimal(text.strip())
    except InvalidOperation:
        raise ValueError("введите число") from None
    if not value.is_finite() or value <= 0:
        raise ValueError("число должно быть положительным")
    if value > MAX_VALUE:
        raise ValueError("слишком большое число")
    return value


def get_discount_percent(order_sum):
    """Вернуть процент скидки для суммы заказа."""
    for threshold, percent in DISCOUNTS:
        if order_sum >= threshold:
            return percent
    return NO_DISCOUNT


def calculate_final_sum(price, quantity):
    """Вернуть сумму заказа со скидкой, округлённую до копеек."""
    order_sum = price * quantity
    discount = order_sum * get_discount_percent(order_sum) / PERCENT_BASE
    return (order_sum - discount).quantize(CENT, rounding=ROUND_HALF_UP)


def main():
    """Запросить данные, проверить их и вывести результат."""
    try:
        price = parse_positive(input("Введите цену: "))
        quantity = parse_positive(input("Введите количество: "))
    except ValueError as error:
        print(f"Ошибка: {error}")
        return
    final_sum = calculate_final_sum(price, quantity)
    print(f"Сумма со скидкой: {final_sum:.2f}")


if __name__ == "__main__":
    main()
