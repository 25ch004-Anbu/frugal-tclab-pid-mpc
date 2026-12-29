from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from frugal_tclab.tclab_sim import simulate_tclab_pi


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    r = simulate_tclab_pi()
    fig, axes = plt.subplots(2, 1, figsize=(8.6, 5.2), dpi=180, sharex=True)
    axes[0].plot(r["t_s"], r["T1_C"], lw=2, label="T1 (Heater 1)")
    axes[0].plot(r["t_s"], r["T2_C"], "--", lw=1.6, label="T2 (Coupled)")
    axes[0].axhline(50.0, color="#dc2626", ls=":", label="Setpoint 50°C")
    axes[0].set(ylabel="Temperature (°C)", title="Frugal TCLab Digital Twin PI Control")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(r["t_s"], r["Q1_pct"], lw=1.8, color="#0f766e", label="Heater Q1 (%)")
    axes[1].set(xlabel="Time (s)", ylabel="Heater Duty (%)")
    axes[1].legend(fontsize=8)
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    summary = {"project_id": "I-02", "data_origin": "digital_twin_simulation_plus_firmware", "final_err_C": r["final_err_C"], "IAE": r["IAE"]}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# I-02 Verification Report\n\n- **Final tracking error:** {r['final_err_C']:.2f} °C | **IAE:** {r['IAE']:.1f} °C·s\n", encoding="utf-8")


if __name__ == "__main__":
    main()
