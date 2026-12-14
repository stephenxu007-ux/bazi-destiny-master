# Bazi Destiny Master

An auditable, reusable AI-agent skill for traditional Chinese BaZi (Four Pillars of Destiny) analysis, built around the Liang Xiangrun Ziping system and classical texts including *Ziping Zhenquan*, *Ditian Sui*, *Sanming Tonghui*, *Qiongtong Baojian*, and *Shenfeng Tongkao*.

This project is not tied to a single AI tool. Any agent that can read a skill/prompt/local knowledge base (for example Codex, OpenClaw, or Hermes Agent) can use `SKILL.md` together with the `references/` directory.

```bash
git clone https://github.com/stephenxu007-ux/bazi-destiny-master.git
```

## What it covers

- **Chart verification**: daylight saving time (mainland China, 1986-1991), true solar time, late-Zi-hour day rollover, and luck-cycle direction.
- **Structure analysis**: month-command pattern selection, pattern formation/breakage, useful-god rescue, and illness-medicine correction.
- **Family readings**: parents, spouse, children, and related indicators.
- **Household and assets**: wealth star, wealth vault, year/month palaces, twelve growth stages, and layered luck-cycle assessment.
- **Luck cycles and years**: year-by-year outlook for ages 20-60, clashes/combinations, and timing of events.
- **Cross-validation**: Mangpai formulas are used only as supporting evidence and never override the main Ziping reading.

## Repository layout

```
bazi-destiny-master/
├── SKILL.md            # Skill entry point and core rules
├── AUDIT-REPORT.md     # Audit notes
├── references/         # Rules, SOP, and topic knowledge base
└── scripts/
    └── bazi_calculator.py  # Helper chart calculator
```

## Usage

1. Place this directory in your agent's skills folder, for example `~/.codex/skills/bazi-destiny-master` or `~/.openclaw/skills/bazi-destiny-master`. If your tool does not auto-discover skills, ask the AI to read `SKILL.md` first, then follow `references/bazi-sop.md`.
2. Provide a Gregorian birth date and time, gender, and birth city, for example: "Born 1988-05-12 08:30, male, Hangzhou. Please produce a full BaZi report using this skill."
3. Time notes: charts use the Gregorian calendar by default. Births during mainland China's 1986-1991 daylight saving period need a one-hour correction. Births between 23:00 and 23:59 follow the late-Zi-hour day-rollover rule. True solar time differences are small for Hangzhou; other regions should verify longitude and boundary hours.

## Core principles

- Verify the birth time before interpreting anything.
- Read the natal chart structure first, then luck cycles, then annual triggers.
- Every judgment must cite its basis, source, limits, and counter-evidence.
- No single-factor conclusions: strong wealth does not guarantee riches, and a strong officer star does not guarantee rank.
- Cross-validation adjusts confidence only; it never takes over the main reading.

## Disclaimer

This project is an engineering-style organization of traditional metaphysical knowledge and an AI-workflow experiment. It is not medical, legal, financial, or other real-world decision advice. Anyone may use it freely; please link back to this repository when citing or reusing it.

For the full Chinese documentation, see [README.md](README.md).

## Development

The chart calculator depends on `lunar-python`:

```bash
pip install -r requirements.txt
python3 -m unittest discover -s tests -v
python3 scripts/bazi_calculator.py --year 1990 --month 5 --day 20 --hour 14 --minute 30 --gender 男 --city 北京
```
