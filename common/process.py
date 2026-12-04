import re
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

from .constants import MAX_WORKERS, SESSION_VARIANTS, WANT
from .bestexamhelp import get_session_files as beh_files
from .download import download_one
from .naming import output_name
from .pastpapers_co import get_session_files as ppco_files
from .pdfs import get_pdfs
from .session_rules import ISLAMIYAT, MARCH_COMPONENTS, islamiyat_papers
from .xtremepapers import covered_years as xtreme_years, get_all_files as xtreme_files


def session_already_done(folder, pdfs, naming, exact):
    if not folder.exists():
        return False
    if exact:
        for n, _ in pdfs:
            p = folder / output_name(n, naming)
            if not (p.exists() and p.stat().st_size > 2000):
                return False
        return True
    return len(list(folder.glob("*.pdf"))) >= len(pdfs) * 0.8


def _fabricate(code, season, expected_yy, papers):
    yy = int(expected_yy)
    if code in ("0620", "0625", "0610") and yy < 16:
        papers = [p for p in papers if p != 4]
    if code == "5090":
        if yy < 23:
            papers = [p for p in papers if p in (1, 2, 3, 6)]
        else:
            papers = [p for p in papers if p in (1, 2, 3, 4)]
    pdfs = []
    kinds = [k for k in WANT if k in ("qp", "ms")]
    if code in ISLAMIYAT:
        for kind in kinds:
            for pn in islamiyat_papers(yy):
                fname = f"{code}_{season}{expected_yy}_{kind}_{pn}.pdf"
                pdfs.append((fname, f"https://dummy/{fname}"))
        if "er" in WANT:
            fname = f"{code}_{season}{expected_yy}_er.pdf"
            pdfs.append((fname, f"https://dummy/{fname}"))
        return list(dict.fromkeys(pdfs))
    if season == "m" and code in MARCH_COMPONENTS:
        allowed = {str(p) for p in papers}
        for kind in kinds:
            for comp in MARCH_COMPONENTS[code]:
                if comp[0] in allowed:
                    fname = f"{code}_{season}{expected_yy}_{kind}_{comp}.pdf"
                    pdfs.append((fname, f"https://dummy/{fname}"))
        return list(dict.fromkeys(pdfs))
    for p in papers:
        for kind in kinds:
            variants = SESSION_VARIANTS.get(code, {}).get(season, (2,) if season == "m" else (1, 2, 3))
            for v in variants:
                fname = f"{code}_{season}{expected_yy}_{kind}_{p}{v}.pdf"
                pdfs.append((fname, f"https://dummy/{fname}"))
            if yy <= 11:
                fname = f"{code}_{season}{expected_yy}_{kind}_{p}.pdf"
                pdfs.append((fname, f"https://dummy/{fname}"))
    if "er" in WANT:
        fname = f"{code}_{season}{expected_yy}_er.pdf"
        pdfs.append((fname, f"https://dummy/{fname}"))
    return list(dict.fromkeys(pdfs))


def _listed(source, code, year, season, yy):
    if source == "bestexamhelp":
        files = beh_files(code, year, season)
    elif source == "pastpapers.co":
        files = ppco_files(code, year, season)
    elif source == "xtremepapers":
        files = xtreme_files(code)
    else:
        return {}
    tag = f"{code}_{season}{yy}_"
    out = {}
    for n in files:
        m = re.fullmatch(r"\d{4}_[swm]\d{2}_(qp|ms|er)(?:_\d+)?\.pdf", n)
        if n.startswith(tag) and m and m.group(1) in WANT:
            out[n] = f"https://dummy/{n}"
    return out


def process_session(
    name,
    surl,
    code,
    year_from,
    year_to,
    dry_run,
    out_dir,
    papers,
    only_source=None,
    naming="technical",
    flat=False,
):
    y = re.search(r"20\d{2}", name or surl)
    if not y:
        return
    year = int(y.group())
    if not (year_from <= year <= year_to):
        return
    folder = out_dir if flat else (out_dir / name.replace(" ", "_"))
    expected_season = (
        "w" if "oct" in name.lower() or "nov" in name.lower()
        else "m" if "mar" in name.lower() else "s"
    )
    expected_yy = f"{year % 100:02d}"
    if only_source and only_source != "primary":
        listed = _listed(only_source, code, year, expected_season, expected_yy)
        pdfs = sorted(listed.items()) if listed else _fabricate(code, expected_season, expected_yy, papers)
        exact = bool(listed)
    else:
        listed = {}
        for src in ("bestexamhelp", "xtremepapers", "pastpapers.co"):
            for n, u in _listed(src, code, year, expected_season, expected_yy).items():
                listed.setdefault(n, u)
        if len(listed) < 4:
            for n, u in get_pdfs(surl, code):
                if f"_{expected_season}{expected_yy}_" in n:
                    listed.setdefault(n, u)
        if not listed:
            if expected_season == "m" and code not in MARCH_COMPONENTS:
                print(f"{name}: no source lists this March session, skipping")
                return
            if expected_yy in xtreme_years(code):
                print(f"{name}: not offered (xtremepapers covers {year} but has no {name.split('-', 1)[1]} files, nothing listed elsewhere), skipping")
                return
        exact = len(listed) >= 4
        if exact:
            pdfs = sorted(listed.items())
        else:
            print(f"{name}: no source listed this session – generating standard filenames for multi-source fetch")
            merged = dict(listed)
            for n, u in _fabricate(code, expected_season, expected_yy, papers):
                merged.setdefault(n, u)
            pdfs = sorted(merged.items())
    if not pdfs:
        print(f"{name}: no pdfs")
        return
    if (not flat) and session_already_done(folder, pdfs, naming, exact) and not dry_run:
        print(f"{name}: already done, skip")
        return
    src_note = f" [{only_source}]" if only_source else ""
    print(f"\n=== {name} ({len(pdfs)} files){src_note} ===")
    folder.mkdir(exist_ok=True)
    if dry_run:
        for pname, _ in pdfs:
            print(f"would get {output_name(pname, naming)}")
        return
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futures = {
            ex.submit(download_one, n, u, folder, code, only_source, naming): n
            for n, u in pdfs
        }
        results = [fut.result() for fut in as_completed(futures)]
    bad = [r for r in results if r.startswith("bad")]
    if bad:
        print(f"{name}: retrying {len(bad)} missing file(s) after a short pause")
        time.sleep(5)
        urls = dict(pdfs)
        by_save = {output_name(n, naming): n for n, _ in pdfs}
        for r in bad:
            n = by_save.get(r[3:].strip().split(" (")[0])
            if n:
                results[results.index(r)] = download_one(n, urls[n], folder, code, only_source, naming)
    for r in sorted(results):
        print(r)
    bad = [r for r in results if r.startswith("bad")]
    if bad:
        bad_names = [r[3:].strip() for r in bad]
        print(f"{name}: {len(bad)}/{len(results)} missing -> {bad_names}")
        with open(out_dir / "missing.log", "a") as f:
            for n in bad_names:
                f.write(f"[{code}] {name}: {n}\n")