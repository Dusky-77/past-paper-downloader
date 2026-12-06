from ..config.settings import BASE
from .rules import MARCH_FIRST_YEAR, NO_MARCH


def get_sessions(subject_path, extra_sessions=None, year_from=None, year_to=None, code=None):
    yf = year_from if year_from is not None else 2010
    yt = year_to if year_to is not None else 2026

    sessions = []
    seen = set()

    for year in range(yf, yt + 1):
        candidates = [
            (f"{year}-May-June", "may-june", "s"),
            (f"{year}-Oct-Nov", "oct-nov", "w"),
        ]
        # March series became common for most subjects from ~2016 onward
        if year >= MARCH_FIRST_YEAR and code not in NO_MARCH:
            candidates.insert(0, (f"{year}-March", "march", "m"))

        for name, slug, _season in candidates:
            full = f"{BASE}/papers/caie/{subject_path}-{year}-{slug}"
            if full in seen:
                continue
            seen.add(full)
            sessions.append((name, full))

    if extra_sessions:
        for name, full in extra_sessions:
            if full not in seen:
                sessions.append((name, full))
                seen.add(full)

    return sessions
