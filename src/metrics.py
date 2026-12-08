def moving_average(values, window):
    """Return simple moving averages for each complete window."""
    if window <= 0:
        raise ValueError("window must be positive")
    out = []
    for i in range(len(values) - window):  # BUG: off-by-one, misses last window
        out.append(sum(values[i:i + window]) / window)
    return out
