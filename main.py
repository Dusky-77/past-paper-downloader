from common.constants import DEFAULT_NAMING, NAMING_MODES
from subjects.accounting import igcse as acc_igcse
from subjects.accounting import olevel as acc_olevel
from subjects.accounting import alevel as acc_alevel
from subjects.additional_mathematics import igcse as addmath_igcse
from subjects.additional_mathematics import olevel as addmath_olevel
from subjects.biology import igcse as bio_igcse
from subjects.biology import olevel as bio_olevel
from subjects.biology import alevel as bio_alevel
from subjects.business import igcse as bus_igcse
from subjects.business import olevel as bus_olevel
from subjects.business import alevel as bus_alevel
from subjects.chemistry import igcse as chem_igcse
from subjects.chemistry import olevel as chem_olevel
from subjects.chemistry import alevel as chem_alevel
from subjects.computer_science import igcse as cs_igcse
from subjects.computer_science import olevel as cs_olevel
from subjects.computer_science import alevel as cs_alevel
from subjects.economics import igcse as eco_igcse
from subjects.economics import olevel as eco_olevel
from subjects.economics import alevel as eco_alevel
from subjects.ict import igcse as ict_igcse
from subjects.ict import alevel as ict_alevel
from subjects.mathematics import igcse as math_igcse
from subjects.mathematics import olevel as math_olevel
from subjects.mathematics import alevel as math_alevel
from subjects.physics import igcse as phy_igcse
from subjects.physics import olevel as phy_olevel
from subjects.physics import alevel as phy_alevel
from subjects.islamiyat import igcse as isl_igcse
from subjects.islamiyat import olevel as isl_olevel
from subjects.pakistan_studies import igcse as pst_igcse
from subjects.pakistan_studies import olevel as pst_olevel
from subjects.environmental_management import igcse as em_igcse
from subjects.environmental_management import olevel as em_olevel
from subjects.geography import igcse as geo_igcse
from subjects.geography import olevel as geo_olevel
from subjects.geography import alevel as geo_alevel
from subjects.sociology import igcse as soc_igcse
from subjects.sociology import olevel as soc_olevel
from subjects.sociology import alevel as soc_alevel
from subjects.psychology import alevel as psy_alevel
from subjects.information_technology import alevel as it_alevel
from subjects.further_mathematics import alevel as further_math_alevel

SUBJECTS = {
    "0610": ("IGCSE Biology", bio_igcse),
    "5090": ("O-Level Biology", bio_olevel),
    "9700": ("A-Level Biology", bio_alevel),
    "0620": ("IGCSE Chemistry", chem_igcse),
    "5070": ("O-Level Chemistry", chem_olevel),
    "9701": ("A-Level Chemistry", chem_alevel),
    "0625": ("IGCSE Physics", phy_igcse),
    "5054": ("O-Level Physics", phy_olevel),
    "9702": ("A-Level Physics", phy_alevel),
    "0580": ("IGCSE Mathematics", math_igcse),
    "4024": ("O-Level Mathematics", math_olevel),
    "9709": ("A-Level Mathematics", math_alevel),
    "9231": ("A-Level Further Mathematics", further_math_alevel),
    "0606": ("IGCSE Additional Mathematics", addmath_igcse),
    "4037": ("O-Level Additional Mathematics", addmath_olevel),
    "0478": ("IGCSE Computer Science", cs_igcse),
    "2210": ("O-Level Computer Science", cs_olevel),
    "9618": ("A-Level Computer Science", cs_alevel),
    "0452": ("IGCSE Accounting", acc_igcse),
    "7707": ("O-Level Accounting", acc_olevel),
    "9706": ("A-Level Accounting", acc_alevel),
    "0455": ("IGCSE Economics", eco_igcse),
    "2281": ("O-Level Economics", eco_olevel),
    "9708": ("A-Level Economics", eco_alevel),
    "0417": ("IGCSE ICT", ict_igcse),
    "0450": ("IGCSE Business Studies (also tries 0264 from 2027)", bus_igcse),
    "7115": ("O-Level Business Studies (also tries 7081 from 2027)", bus_olevel),
    "0264": ("IGCSE Business (2027+)", bus_igcse),
    "7081": ("O-Level Business (2027+)", bus_olevel),
    "9609": ("A-Level Business", bus_alevel),
    "0493": ("IGCSE Islamiyat", isl_igcse),
    "2058": ("O-Level Islamiyat", isl_olevel),
    "0448": ("IGCSE Pakistan Studies", pst_igcse),
    "2059": ("O-Level Pakistan Studies", pst_olevel),
    "0680": ("IGCSE Environmental Management", em_igcse),
    "5014": ("O-Level Environmental Management", em_olevel),
    "0460": ("IGCSE Geography", geo_igcse),
    "2217": ("O-Level Geography", geo_olevel),
    "9696": ("A-Level Geography", geo_alevel),
    "0495": ("IGCSE Sociology", soc_igcse),
    "2251": ("O-Level Sociology", soc_olevel),
    "9699": ("A-Level Sociology", soc_alevel),
    "9990": ("A-Level Psychology", psy_alevel),
    "9626": ("A-Level Information Technology / ICT", ict_alevel),
}

SOURCES = {
    "1": "bestexamhelp",
    "2": "pastpapers.co",
    "3": "xtremepapers",
    "4": "dynamic",
    "5": "primary",
}


def main():
    print("Available codes:")
    for code, (name, _) in sorted(SUBJECTS.items()):
        print(f"  {code}  {name}")
    code = input("\nEnter subject code: ").strip()
    if code not in SUBJECTS:
        print("Unknown code")
        return
    name, module = SUBJECTS[code]
    print(f"Selected: {name}")

    print("\nNaming:")
    print("  1  Technical  (0620_w24_qp_11.pdf)")
    print("  2  Friendly  (Oct 2024 P11 Q.pdf)")
    naming = NAMING_MODES.get(
        input("Naming (1/2) [1]: ").strip() or "1", DEFAULT_NAMING
    )

    print("\nLayout:")
    print("  1  Folder-wise (one folder per session, as before)")
    print("  2  Single folder (all PDFs in one subject folder, e.g. '0417 IGCSE ICT')")
    flat = input("Layout (1/2) [1]: ").strip() == "2"

    print("\nModes:")
    print(
        "  1  Full range (fallbacks: bestexamhelp -> xtremepapers -> dynamic -> pastpapers.co -> Cambridge Assistant -> papacambridge)"
    )
    print("  2  Single year from one specific source only")
    mode = input("Mode (1/2): ").strip()
    if mode == "2":
        year = int(input("Year (e.g. 2024): ").strip())
        print("\nSources:")
        print("  1  bestexamhelp (primary)")
        print("  2  pastpapers.co")
        print("  3  xtremepapers")
        print("  4  dynamic (DynamicPapers)")
        print("  5  primary (PapaCambridge)")
        src = input("Source (1-5): ").strip()
        if src not in SOURCES:
            print("Unknown source")
            return
        only = SOURCES[src]
        dry = input("Dry run? (y/n): ").strip().lower() in ("y", "yes")
        print(f"\nPulling {year} only from {only}  (flat={flat})")
        module.run(year, year, dry, only_source=only, naming=naming, flat=flat)
    else:
        year_from = int(input("Year from (e.g. 2014): ").strip())
        year_to = int(input("Year to   (e.g. 2026): ").strip())
        dry = input("Dry run? (y/n): ").strip().lower() in ("y", "yes")
        print(f"\nRange {year_from}-{year_to}  (flat={flat})")
        module.run(year_from, year_to, dry, naming=naming, flat=flat)


if __name__ == "__main__":
    main()
