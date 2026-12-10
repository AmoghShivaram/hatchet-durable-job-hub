from job_hub.core import compute_backoff

def test_backoff():
    assert compute_backoff(1) == 2
    assert compute_backoff(3) == 8
    assert compute_backoff(10) == 60
