def compute_backoff(attempt: int, base_seconds: int = 2, max_seconds: int = 60) -> int:
    return min(max_seconds, base_seconds * (2 ** max(0, attempt - 1)))
