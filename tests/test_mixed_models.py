"""Analysis script: boundary fits must not crash; bootstrap p-values are added and reproducible."""
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("prt_mixed_models", ROOT / "analysis" / "prt_mixed_models.py")
prt = importlib.util.module_from_spec(spec)
sys.modules["prt_mixed_models"] = prt
spec.loader.exec_module(prt)


def trials(seed=1, slope_sd=0.0):
    rng = np.random.default_rng(seed)
    rows = []
    for treatment, effect in [("SHAM", 0), ("LPS", 8), ("THC", 4)]:
        for litter in range(6):
            litter_effect, litter_slope = rng.normal(0, 4), rng.normal(0, slope_sd)
            for trial in range(1, 7):
                for sex in ("Female", "Male"):
                    latency = max(1, 30 + effect + litter_effect + (-2 + litter_slope) * trial + rng.normal(0, 5))
                    rows.append({"Treatment": treatment, "Litter ID": f"{treatment}_{litter}", "Sex": sex,
                                 "Trial #": trial if sex == "Female" else trial + 6,
                                 "firstEncounter sec": latency / 2, "success sec": latency,
                                 "Event tFE<90": 1, "Event tR<90": 1,
                                 "distanceToFirstEncounter cm": 50 + rng.normal(0, 10),
                                 "distanceFEtoRet cm": 40 + rng.normal(0, 8),
                                 "distance cm": 200 + 3 * effect + litter_effect + rng.normal(0, 20)})
    return pd.DataFrame(rows)


def run(tmp_path, data, reps, name):
    path = tmp_path / f"{name}.csv"
    data.to_csv(path, index=False)
    return prt.run_analysis(path, tmp_path / name, make_plots=False, effect_bootstrap_reps=reps)[1]


def test_boundary_random_slope_fit_does_not_crash(tmp_path):
    # No litter-to-litter slope variation: the random-slope variance sits on the boundary,
    # which used to abort the whole analysis with "Singular matrix".
    tables = run(tmp_path, trials(slope_sd=0.0), 0, "boundary")
    assert "learn_R_contrasts" in tables
    assert tables["learn_R_contrasts"]["p_boot"].isna().all()  # no refits requested


def test_bootstrap_p_values_added_and_reproducible(tmp_path):
    first = run(tmp_path, trials(seed=3, slope_sd=1.0), 30, "a")
    second = run(tmp_path, trials(seed=3, slope_sd=1.0), 30, "b")
    contrasts = first["dTotal_contrasts"]
    assert {"p_raw", "p_boot", "CI95_low_boot", "CI95_high_boot", "p_boot_BH"} <= set(contrasts.columns)
    assert contrasts["p_boot"].between(1 / 31, 1).all()
    pd.testing.assert_frame_equal(first["dTotal_contrasts"], second["dTotal_contrasts"])
    omnibus = first["learn_R_omnibus"]
    assert omnibus["p_boot"].notna().all()
    lps = contrasts.set_index("comparison").loc["Female: SHAM - LPS"]
    assert lps.CI95_low_boot < lps.estimate < lps.CI95_high_boot
