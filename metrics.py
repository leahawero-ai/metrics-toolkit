def moving_average(values: list[float], window: int) -> list[float]:
    if window <= 0:
        raise ValueError("window must be positive")
    if len(values) < window:
        return []
    return [
        round(sum(values[i:i + window]) / window, 2)
        for i in range(len(values) - window + 1)
    ]


def weighted_average(values: list[float], weights: list[float]) -> float:
    if not values or len(values) != len(weights):
        raise ValueError("values and weights must be non-empty and equal length")
    total_weight = sum(weights)
    if total_weight == 0:
        raise ValueError("total weight cannot be zero")
    weighted_sum = sum(v * w for v, w in zip(values, weights))
    return round(weighted_sum / total_weight, 2)
