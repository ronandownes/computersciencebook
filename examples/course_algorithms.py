"""Runnable versions of the book's algorithms. Python 3, no extra packages."""

def linear_search(values, target):
    for index in range(len(values)):
        if values[index] == target:
            return index
    return -1

def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def insertion_sort(values):
    result = list(values)
    for i in range(1, len(result)):
        value = result[i]
        j = i - 1
        while j >= 0 and result[j] > value:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = value
    return result

def factorial(n):
    if n < 0:
        raise ValueError('Use a non-negative integer')
    if n == 0:
        return 1
    return n * factorial(n - 1)

def frequencies(values):
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    return counts

def median(values):
    ordered = sorted(values)
    n = len(ordered)
    if n == 0:
        raise ValueError('Use at least one value')
    middle = n // 2
    if n % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2

def modes(values):
    if not values:
        raise ValueError('Use at least one value')
    counts = frequencies(values)
    highest = max(counts.values())
    return sorted(x for x in counts if counts[x] == highest)

def queue_waits(arrivals, service_minutes):
    finish = 0
    waits = []
    for arrival in arrivals:
        start = max(arrival, finish)
        waits.append(start - arrival)
        finish = start + service_minutes
    return waits

def indicator_on(enabled, temperature_c):
    return enabled and temperature_c >= 24

def traffic_step(positions, road_length):
    occupied = set(positions)
    updated = set()
    for position in occupied:
        ahead = (position + 1) % road_length
        updated.add(position if ahead in occupied else ahead)
    return updated

if __name__ == '__main__':
    print('Search:', binary_search([3, 5, 8, 11, 14, 19, 23], 19))
    print('Sorted:', insertion_sort([7, 3, 5, 2]))
    print('Median:', median([4, 1, 4, 2]))
    print('Modes:', modes([2, 2, 5, 5]))
    print('Waits:', queue_waits([0, 1, 2], 2))
    print('Traffic:', sorted(traffic_step({0, 1}, 6)))
