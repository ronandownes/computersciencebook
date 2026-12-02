"""Worked example: values are assumed numerical waiting times in minutes."""


def mean_wait(values):
    if len(values) == 0:
        raise ValueError("At least one waiting time is needed")
    total = 0
    for value in values:
        if value < 0:
            raise ValueError("A waiting time cannot be negative")
        total = total + value
    return total / len(values)


if __name__ == "__main__":
    waits = [2, 3, 3, 4, 8]
    print(mean_wait(waits))
