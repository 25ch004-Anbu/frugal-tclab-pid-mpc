# `I-02` — Low-Cost Arduino/ESP32 Thermal Control Lab (TCLab-Compatible) for Live PID & MPC

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Control & Automation | **Tier:** Experimental | **Priority Score:** 8.38/10 (Rank #21)  
> **Contribution Class:** `Hardware Digital Twin + Firmware` | **Data Provenance:** `digital_twin_simulation_plus_firmware`

## Engineering Problem
Commercial educational process-control rigs cost ₹2–₹15 lakh; most undergraduate students graduate without ever tuning a live controller on noisy, delayed, coupled physical hardware!

## Scope & Implementation Summary
Digital twin of the dual-heater Temperature Control Lab (TCLab-compatible DIY ESP32/Arduino rig) comparing closed-loop PID vs MPC step tracking, plus hardware BOM (INR) & Arduino/ESP32 firmware.

## Mathematical Model & Governing Equations
- Energy balance: $m C_p \frac{dT_1}{dt} = U A (T_a - T_1) + \varepsilon\sigma A(T_a^4 - T_1^4) + U_s A_s(T_2 - T_1) + \alpha_1 Q_1$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/frugal-tclab-pid-mpc.git
cd frugal-tclab-pid-mpc
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m frugal_tclab.cli --out-dir results
```

## Repository Layout
```text
frugal-tclab-pid-mpc/
├── src/frugal_tclab/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Oliveira, J. B., & Hedengren, J. D. (2019). *IFAC-PapersOnLine*, 52(1), 413-418 (TCLab).

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/frugal-tclab-pid-mpc`.
