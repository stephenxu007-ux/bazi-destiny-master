# Changelog

All notable changes to this project are documented in this file.

## [Unreleased]

### Added
- English README (`README.en.md`) with usage, layout, and core principles.
- This changelog.
- `requirements.txt` pinning the `lunar-python` dependency of the chart calculator.
- Regression tests (`tests/`) covering China DST handling, true-solar-time correction, late-Zi-hour rollover, xiaoyun direction, and CLI JSON output, plus a GitHub Actions workflow running them on Python 3.11/3.12.
- `.gitignore` for Python caches; removed the tracked `.pyc` file.

## [1.0.0] - 2026-06-07

### Added
- `SKILL.md`: skill entry point and core rules for BaZi analysis based on the Liang Xiangrun Ziping system.
- `references/`: rule library and SOP covering chart verification (daylight saving time, true solar time, late-Zi-hour rollover), pattern and useful-god analysis, family readings, household/assets, luck cycles and annual outlook, and cross-validation.
- `scripts/bazi_calculator.py`: helper chart calculator.
- `AUDIT-REPORT.md`: audit notes for the rule set.
- MIT license.
