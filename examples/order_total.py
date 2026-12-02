"""Worked example: prices are integer cents; quantities are assumed integers."""


def order_total(burgers, chips):
    if burgers < 0 or chips < 0:
        raise ValueError("Quantities must not be negative")
    return 600 * burgers + 300 * chips


if __name__ == "__main__":
    orders = [(2, 1), (1, 0), (0, 2)]
    day_total = 0
    for burgers, chips in orders:
        day_total = day_total + order_total(burgers, chips)
    print(day_total)
