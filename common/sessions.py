"""
Session discovery.

IMPORTANT: PapaCambridge is intentionally NOT the gatekeeper.
We always generate the standard March / May-June / Oct-Nov sessions for the
requested year range. Individual files are then resolved by the multi-source
download chain (bestexamhelp → pastpapers.co → xtremepapers → dynamic →
papacambridge last). This way a broken or empty listing on any one site
never kills the whole run.
"""

from .constants import BASE


def get_sessions(subject_path, extra_sessions=None, year_from=None, year_to=None):
    """
    Return a list of (session_name, session_url) for the requested years.

    We synthesise the standard Cambridge sessions instead of scraping any
    single site for the folder list. The download layer already knows how to
    locate the actual PDFs across all sources.
    """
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
        if year >= 2016:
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
