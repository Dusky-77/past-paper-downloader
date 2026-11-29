import re

from .constants import KIND_NAMES, MONTH_NAMES

# 0620_w24_qp_11.pdf / 0620_w24_ms_11.pdf / 0620_w24_er.pdf
_TECHNICAL = re.compile(r"(\d{4})_([swm])(\d{2})_(qp|ms|er)(?:_(\d+))?\.pdf", re.I)

# Oct 2024 P11 Q.pdf / Oct 2024 P11 MS.pdf / Oct 2024 ER.pdf
_FRIENDLY = re.compile(
    r"([A-Za-z]{3}) (\d{4}) (?:P(\d+) )?(Q|MS|ER)\.pdf", re.I
)


def friendly_name(technical):
    """Convert a technical filename into the down.py style, if possible."""
    m = _TECHNICAL.fullmatch(technical)
    if not m:
        return technical
    _code, season, yy, kind, paper = m.groups()
    month = MONTH_NAMES.get(season.lower(), season)
    year = 2000 + int(yy)
    if kind.lower() == "er":
        return f"{month} {year} ER.pdf"
    return f"{month} {year} P{paper} {KIND_NAMES[kind.lower()]}.pdf"


def output_name(technical, naming="technical"):
    """Map an internal (technical) filename to the name used on disk."""
    if naming == "friendly":
        return friendly_name(technical)
    return technical


def matches_kind(filename, kind, paper=None):
    """True if filename is a paper of the given kind (and paper number)."""
    m = _FRIENDLY.fullmatch(filename)
    if not m:
        return False
    _month, _year, paper_digits, file_kind = m.groups()
    if file_kind.upper() != KIND_NAMES[kind.lower()]:
        return False
    if paper is None:
        return True
    if not paper_digits:
        return False
    # "P11" -> paper 1, variant 1; "P1" -> paper 1
    lead = paper_digits[1] if len(paper_digits) == 2 and paper_digits[0] == "0" else paper_digits[0]
    return int(lead) == int(paper)