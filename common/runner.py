from pathlib import Path

from .constants import WANT
from .download import reset_stats, stats_report
from .merge import collect_and_merge, collect_and_merge_er
from .process import process_session
from .sessions import get_sessions


def run_subject(
    code,
    name,
    path,
    papers,
    year_from,
    year_to,
    dry_run,
    extra_sessions=None,
    only_source=None,
    naming="technical",
    flat=False,
):
    if flat:
        out_dir = Path("all_papers")
    else:
        out_dir = Path(f"{code}_{name.replace(' ', '_')}")
    out_dir.mkdir(exist_ok=True)
    reset_stats()
    sessions = get_sessions(
        path, extra_sessions, year_from=year_from, year_to=year_to
    )
    print(f"\n[{code}] found {len(sessions)} sessions → {out_dir}")
    for sname, surl in sessions:
        process_session(
            sname,
            surl,
            code,
            year_from,
            year_to,
            dry_run,
            out_dir,
            papers,
            only_source,
            naming,
            flat=flat,
        )
    if not dry_run and not flat:
        # Yearly merges only make sense with the folder-per-session layout
        print("\nmerging per paper...")
        for kind in WANT:
            if kind in ("qp", "ms"):
                for paper in papers:
                    collect_and_merge(
                        kind, paper, year_from, year_to, code, out_dir, naming
                    )
            elif kind == "er":
                collect_and_merge_er(year_from, year_to, code, out_dir, naming)
    if not dry_run:
        print("\n" + stats_report())
    print(f"\n[{code}] done")


def _report_missing(out_dir, code):
    log_path = out_dir / "missing.log"
    if not log_path.exists():
        print(f"\n{code}: coverage report -> no gaps recorded")
        return
    lines = [l for l in log_path.read_text().splitlines() if l.strip()]
    print(f"\n{code}: coverage report -> {len(lines)} files never obtained")
    for l in lines:
        print(f"  {l}")
