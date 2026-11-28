# Past Paper Fetcher

Tool to download and compile Cambridge IGCSE/O-Level past papers + mark schemes into yearly combined PDFs.

## Supported subjects

| Code | Subject                                                         |
| ---- | --------------------------------------------------------------- |
| 0610 | IGCSE Biology                                                   |
| 5090 | O-Level Biology                                                 |
| 0620 | IGCSE Chemistry                                                 |
| 5070 | O-Level Chemistry                                               |
| 0625 | IGCSE Physics                                                   |
| 5054 | O-Level Physics                                                 |
| 0580 | IGCSE Mathematics                                               |
| 4024 | O-Level Mathematics                                             |
| 0606 | IGCSE Additional Mathematics                                    |
| 4037 | O-Level Additional Mathematics                                  |
| 0478 | IGCSE Computer Science                                          |
| 2210 | O-Level Computer Science                                        |
| 0452 | IGCSE Accounting                                                |
| 7707 | O-Level Accounting                                              |
| 0455 | IGCSE Economics                                                 |
| 2281 | O-Level Economics                                               |
| 0417 | IGCSE ICT                                                       |
| 0450 | IGCSE Business Studies (also pulls **0264** when year ≥ 2027)   |
| 7115 | O-Level Business Studies (also pulls **7081** when year ≥ 2027) |
| 0264 | IGCSE Business (2027+)                                          |
| 7081 | O-Level Business (2027+)                                        |

## Features

- Downloads QP + MS + ER (controlled by `WANT` in `common/constants.py`)
- Skips already-downloaded papers
- Multithreaded with delays
- Automatic fallbacks: bestexamhelp → pastpapers.co → xtremepapers → DynamicPapers → PapaCambridge
- Mode 2: single year from one chosen source only (no fallback chain)
- Year-aware paper sets
- Two naming styles:
  - 1: technical style (`0620_w24_qp_11.pdf`)
  - 2: friendly style (`Oct 2024 P11 Q.pdf`)
- **Layout choice**:
  - 1: folder-wise (one folder per session)
  - 2: single folder (`all_papers/`)

- Business code migration: selecting 0450 or 7115 with `year_to ≥ 2027` automatically also fetches the new codes 0264/7081

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Follow the interactive prompts for code, naming, layout, mode and years.
