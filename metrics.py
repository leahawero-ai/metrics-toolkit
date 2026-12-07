def moving_average(values: list[float], window: int) -> list[float]:
    if window <= 0:
        raise ValueError("window must be positive")
    if len(values) < window:
        return []
    return [
        round(sum(values[i:i + window]) / window, 2)
        for i in range(len(values) - window + 1)
    ]
