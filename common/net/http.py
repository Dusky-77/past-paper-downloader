import time

import requests

TRANSIENT = {429, 500, 502, 503, 504, 520, 521, 522, 523, 524, 525, 526, 527}


def is_transient(status):
    return status in TRANSIENT


def get(url, attempts=3, **kwargs):
    last = None
    for i in range(attempts):
        try:
            r = requests.get(url, **kwargs)
        except Exception as e:
            last = e
            if i < attempts - 1:
                time.sleep(2 * (i + 1))
            continue
        if r.status_code in TRANSIENT and i < attempts - 1:
            time.sleep(2 * (i + 1))
            continue
        return r
    raise last
