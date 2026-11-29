BASE = "https://pastpapers.papacambridge.com"
DELAY = 0.5
MAX_WORKERS = 10

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept-Encoding": "gzip, deflate",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
}

WANT = {"qp", "ms"}

# Naming styles offered when the program starts.
#   "technical": 0620_w24_qp_11.pdf  (current behavior)
#   "friendly":  Oct 2024 P11 Q.pdf  (same style as down.py)
NAMING_MODES = {
    "1": "technical",
    "2": "friendly",
}
DEFAULT_NAMING = "technical"

MONTH_NAMES = {"m": "Mar", "s": "Jun", "w": "Oct"}
KIND_NAMES = {"qp": "Q", "ms": "MS", "er": "ER"}

DYNAMICOPERS_BASE = "https://dynamicpapers.com/wp-content/uploads/2015/09"
PASTPAPERS_CO_BASE = "https://pastpapers.co"
XTREME_BASE = "https://papers.xtremepape.rs"
BESTEXAMHELP_BASE = "https://bestexamhelp.com"

PASTPAPERS_CO_SUBJECTS = {
    "0620": ("igcse", "chemistry-0620"),
    "5070": ("o-level", "chemistry-5070"),
    "0625": ("igcse", "physics-0625"),
    "5054": ("o-level", "physics-5054"),
    "0580": ("igcse", "mathematics-0580"),
    "4024": ("o-level", "Mathematics-D-4024"),
    "0606": ("igcse", "mathematics-0606"),
    "4037": ("o-level", "mathematics-additional-4037"),
    "0610": ("igcse", "biology-0610"),
    "5090": ("o-level", "biology-5090"),
    "0478": ("igcse", "computer-science-0478"),
    "2210": ("o-level", "computer-science-2210"),
    "0452": ("igcse", "accounting-0452"),
    "7707": ("o-level", "accounting-7707"),
    "0455": ("igcse", "economics-0455"),
    "2281": ("o-level", "economics-2281"),
    "0417": ("igcse", "information-and-communication-technology-0417"),
    "0450": ("igcse", "business-studies-0450"),
    "7115": ("o-level", "business-studies-7115"),
    "0264": ("igcse", "business-0264"),
    "7081": ("o-level", "business-7081"),
    "0493": ("igcse", "islamiyat-0493"),
    "2058": ("o-level", "islamiyat-2058"),
    "0680": ("igcse", "environmental-management-0680"),
    "5014": ("o-level", "environmental-management-5014"),
    "0460": ("igcse", "geography-0460"),
    "2217": ("o-level", "geography-2217"),
    "0495": ("igcse", "sociology-0495"),
    "2251": ("o-level", "sociology-2251"),
    "9700": ("a-level", "biology-9700"),
    "9701": ("a-level", "chemistry-9701"),
    "9702": ("a-level", "physics-9702"),
    "9709": ("a-level", "mathematics-9709"),
    "9618": ("a-level", "computer-science-9618"),
    "9706": ("a-level", "accounting-9706"),
    "9708": ("a-level", "economics-9708"),
    "9609": ("a-level", "business-9609"),
    "9696": ("a-level", "geography-9696"),
    "9699": ("a-level", "sociology-9699"),
    "9990": ("a-level", "psychology-9990"),
    "9626": ("a-level", "information-technology-9626"),
    "9231": ("a-level", "further-mathematics-9231"),
}

XTREME_SUBJECTS = {
    "0620": ("IGCSE", "Chemistry (0620)"),
    "5070": ("O Level", "Chemistry (5070)"),
    "0625": ("IGCSE", "Physics (0625)"),
    "5054": ("O Level", "Physics (5054)"),
    "0580": ("IGCSE", "Mathematics (0580)"),
    "4024": ("O Level", "Mathematics D (4024)"),
    "0606": ("IGCSE", "Mathematics - Additional (0606)"),
    "4037": ("O Level", "Mathematics - Additional (4037)"),
    "0610": ("IGCSE", "Biology (0610)"),
    "5090": ("O Level", "Biology (5090)"),
    "0478": ("IGCSE", "Computer Science (0478)"),
    "2210": ("O Level", "Computer Science (2210)"),
    "0452": ("IGCSE", "Accounting (0452)"),
    "7707": ("O Level", "Accounting (7707)"),
    "0455": ("IGCSE", "Economics (0455)"),
    "2281": ("O Level", "Economics (2281)"),
    "0417": ("IGCSE", "Information and Communication Technology (0417)"),
    "0450": ("IGCSE", "Business Studies (0450)"),
    "7115": ("O Level", "Business Studies (7115)"),
    "0264": ("IGCSE", "Business (0264)"),
    "7081": ("O Level", "Business (7081)"),
    "0493": ("IGCSE", "Islamiyat (0493)"),
    "2058": ("O Level", "Islamiyat (2058)"),
    "0680": ("IGCSE", "Environmental Management (0680)"),
    "5014": ("O Level", "Environmental Management (5014)"),
    "0460": ("IGCSE", "Geography (0460)"),
    "2217": ("O Level", "Geography (2217)"),
    "0495": ("IGCSE", "Sociology (0495)"),
    "2251": ("O Level", "Sociology (2251)"),
    "9700": ("A Level", "Biology (9700)"),
    "9701": ("A Level", "Chemistry (9701)"),
    "9702": ("A Level", "Physics (9702)"),
    "9709": ("A Level", "Mathematics (9709)"),
    "9618": ("A Level", "Computer Science (9618)"),
    "9706": ("A Level", "Accounting (9706)"),
    "9708": ("A Level", "Economics (9708)"),
    "9609": ("A Level", "Business (9609)"),
    "9696": ("A Level", "Geography (9696)"),
    "9699": ("A Level", "Sociology (9699)"),
    "9990": ("A Level", "Psychology (9990)"),
    "9626": ("A Level", "Information Technology (9626)"),
    "9231": ("A Level", "Further Mathematics (9231)"),
}

BESTEXAMHELP_SUBJECTS = {
    "0610": ("cambridge-igcse", "biology-0610"),
    "5090": ("cambridge-o-level", "biology-5090"),
    "0620": ("cambridge-igcse", "chemistry-0620"),
    "5070": ("cambridge-o-level", "chemistry-5070"),
    "0625": ("cambridge-igcse", "physics-0625"),
    "5054": ("cambridge-o-level", "physics-5054"),
    "0580": ("cambridge-igcse", "mathematics-0580"),
    "4024": ("cambridge-o-level", "mathematics-d-4024"),
    "0606": ("cambridge-igcse", "mathematics-additional-0606"),
    "4037": ("cambridge-o-level", "mathematics-additional-4037"),
    "0478": ("cambridge-igcse", "computer-science-0478"),
    "2210": ("cambridge-o-level", "computer-science-2210"),
    "0452": ("cambridge-igcse", "accounting-0452"),
    "7707": ("cambridge-o-level", "accounting-7707"),
    "0455": ("cambridge-igcse", "economics-0455"),
    "2281": ("cambridge-o-level", "economics-2281"),
    "0417": ("cambridge-igcse", "information-and-communication-technology-0417"),
    "0450": ("cambridge-igcse", "business-studies-0450"),
    "7115": ("cambridge-o-level", "business-studies-7115"),
    "0264": ("cambridge-igcse", "business-0264"),
    "7081": ("cambridge-o-level", "business-7081"),
    "0493": ("cambridge-igcse", "islamiyat-0493"),
    "2058": ("cambridge-o-level", "islamiyat-2058"),
    "0680": ("cambridge-igcse", "environmental-management-0680"),
    "5014": ("cambridge-o-level", "environmental-management-5014"),
    "0460": ("cambridge-igcse", "geography-0460"),
    "2217": ("cambridge-o-level", "geography-2217"),
    "0495": ("cambridge-igcse", "sociology-0495"),
    "2251": ("cambridge-o-level", "sociology-2251"),
    "9700": ("cambridge-international-as-and-a-level", "biology-9700"),
    "9701": ("cambridge-international-as-and-a-level", "chemistry-9701"),
    "9702": ("cambridge-international-as-and-a-level", "physics-9702"),
    "9709": ("cambridge-international-as-and-a-level", "mathematics-9709"),
    "9618": ("cambridge-international-as-and-a-level", "computer-science-9618"),
    "9706": ("cambridge-international-as-and-a-level", "accounting-9706"),
    "9708": ("cambridge-international-as-and-a-level", "economics-9708"),
    "9609": ("cambridge-international-as-and-a-level", "business-9609"),
    "9696": ("cambridge-international-as-and-a-level", "geography-9696"),
    "9699": ("cambridge-international-as-and-a-level", "sociology-9699"),
    "9990": ("cambridge-international-as-and-a-level", "psychology-9990"),
    "9626": ("cambridge-international-as-and-a-level", "information-technology-9626"),
    "9231": ("cambridge-international-as-and-a-level", "further-mathematics-9231"),
}

# Default variant digits per season when fabricating filenames.
# Most subjects use 1/2/3 for s/w and mainly 2 for m.
SESSION_VARIANTS = {
    "2210": {"s": (1, 2), "w": (2, 3)},
    # Accounting / Economics / Business typically 11-13 + 21-23
    # ICT Paper 1 same; practicals often 02/03 or 2/3 – fabricated names
    # still try common patterns via the primary listing first.
}
