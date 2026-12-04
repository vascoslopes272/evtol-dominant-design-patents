"""Writes the dataset folder 07_results/74_parameter_sweep from the outputs of scripts 36 (D9), 38 (S5_*) and the table of levels built.

    SUPP_OUT=<folder given to scripts 36 and 38> EVTOL_DATASET=<path> python3 2_analysis/scripts/45_parameter_sweep_files.py
"""
import os
from pathlib import Path
import pandas as pd

REPO = Path(__file__).resolve().parents[2]
SUPP = Path(os.environ.get("SUPP_OUT", REPO / "results/2_analysis/numbers")) / "supplementary_csv"
OUT = Path(os.environ.get("EVTOL_DATASET", REPO.parent / "eVTOL_dataset")) / "07_results/74_parameter_sweep"
OUT.mkdir(parents=True, exist_ok=True)
FAMILY = "fixed-wing family with distributed propulsors"
LEVEL = {"L1": "A", "L2": "A·W·T", "L3": "A·U", "F": FAMILY}
ORDER = list(LEVEL.values())

# balance at the three rarefaction sizes
d9 = pd.read_csv(SUPP / "D9_long_all_levels_all_bases.csv").rename(columns={"Hill 2D rarefied to 40 (raw, mean of 1000 draws)": "D2", "2D band low (2.5th pct)": "low", "2D below band": "below"})
parts = [d9.assign(size=40)]
for n in (30, 50):
    parts.append(pd.read_csv(SUPP / f"S5_rarefaction_{n}.csv").rename(columns={"D2 permutation low": "low", "below band": "below"}).assign(size=n))
b = pd.concat(parts)
b = pd.DataFrame({"level": b["L"].map(LEVEL), "base": b["base"], "period": b["window"], "rarefied to designs": b["size"],
                  "effective number of configurations (2D)": b["D2"], "lower edge of the 95 % permutation band": b["low"], "below the band": b["below"]})
b["level"] = pd.Categorical(b["level"], ORDER, ordered=True)
b.sort_values(["base", "level", "period", "rarefied to designs"], ascending=[False, True, True, True]).to_csv(OUT / "balance_by_rarefaction_size.csv", index=False)

# variety threshold: the ten dimensions answered for at least 500 designs (landing-gear type is mostly unknown)
t = pd.read_csv(SUPP / "S5_variety_top_shares.csv")
t = t[~t["name"].str.contains("landing-gear", case=False)]
d = pd.DataFrame({"dimension": t["name"], "designs answering": t["answered"], "share of the most common option": t["top_share"]})
for th in (70, 80, 90):
    d[f"varies at {th} %"] = t["top_share"] < th / 100
d.to_csv(OUT / "variety_by_threshold.csv", index=False)
s = pd.read_csv(SUPP / "S5_variety_threshold.csv")
pd.DataFrame({"variety threshold": s["threshold"], "winged architectures read": s["winged architectures read (wing configuration)"],
              "winged architectures with the wing configuration fixed": s["of which wing configuration fixed at the threshold"]}).to_csv(OUT / "wing_configuration_fixed_by_threshold.csv", index=False)

# share window
w = pd.read_csv(SUPP / "S5_share_window.csv")
w["level"] = w["level"].map(LEVEL)
w.to_csv(OUT / "share_by_window_length.csv", index=False)

# levels of description compared
lv = pd.read_csv(REPO / "results/2_analysis/pending_numbers/pending_csv/R59_D5_levels_built.csv")
NAMES = {"A0": "A", "A1t": "A·W·T", "A0c": "A·U", "A1": "A·W·B", "A1b": "A·W·Bn", "A1tc": "A·W·T·U", "A1c": "A·W·B·U", "A2": "A·W·B·E", "A2c": "A·W·B·E·U"}
lv = lv.set_index("level").loc[list(NAMES)]
pd.DataFrame({"level": list(NAMES.values()), "kept": [k in ("A0", "A1t", "A0c") for k in NAMES], "designs": lv["aircraft"].values,
              "configurations": lv["archetypes"].values, "configurations with one design": lv["singletons"].values,
              "effective number of configurations (2D, not rarefied)": lv["effective number ²D"].values, "share of the largest configuration": lv["largest share"].values,
              "share of designs in configurations of five or more": lv["share in archetypes of five or more"].values, "screens passed": lv["screens passed"].values}).to_csv(OUT / "levels_of_description_compared.csv", index=False)
print("written", OUT)
