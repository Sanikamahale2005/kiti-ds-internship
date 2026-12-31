from collections import Counter


# 1. Mean
def mean(data):
    return sum(data) / len(data)


# 2. Median
def median(data):
    values = sorted(data)
    n = len(values)
    mid = n // 2

    if n % 2 == 0:
        return (values[mid - 1] + values[mid]) / 2
    else:
        return values[mid]


# 3. Mode
def mode(data):
    counts = Counter(data)
    highest = max(counts.values())

    modes = [x for x in counts if counts[x] == highest]

    return min(modes)


# 4. Range
def data_range(data):
    return max(data) - min(data)


# 5. Sample Variance
def variance(data):
    avg = mean(data)

    squared_diff = [(x - avg) ** 2 for x in data]

    return sum(squared_diff) / (len(data) - 1)


# 6. Standard Deviation
def standard_deviation(data):
    return variance(data) ** 0.5


# Helper Function for Quartiles
def quantile(data, q):
    values = sorted(data)

    position = (len(values) - 1) * q

    lower = int(position)
    upper = min(lower + 1, len(values) - 1)

    fraction = position - lower

    return values[lower] + fraction * (
        values[upper] - values[lower]
    )


# 7. Interquartile Range
def iqr(data):
    q1 = quantile(data, 0.25)
    q3 = quantile(data, 0.75)

    return q3 - q1


# 8. Coefficient of Variation
def coefficient_of_variation(data):
    return standard_deviation(data) / mean(data)


# 9. Skewness
def skewness(data):
    n = len(data)
    avg = mean(data)
    std = standard_deviation(data)

    total = sum(((x - avg) / std) ** 3 for x in data)

    return (n / ((n - 1) * (n - 2))) * total


# 10. Excess Kurtosis
def kurtosis(data):
    n = len(data)
    avg = mean(data)
    std = standard_deviation(data)

    total = sum(((x - avg) / std) ** 4 for x in data)

    part1 = (n * (n + 1)) / (
        (n - 1) * (n - 2) * (n - 3)
    )

    part2 = (3 * (n - 1) ** 2) / (
        (n - 2) * (n - 3)
    )

    return part1 * total - part2