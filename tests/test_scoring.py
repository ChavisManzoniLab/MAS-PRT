import warnings
import numpy as np
import pandas as pd
import pytest
from shapely import Polygon
from scoring_namespace import load

ns = load()


def tracks(n=40, rate=20.0):
    """Synthetic DLC table: the pup sits still, the dam walks towards it then carries it into the nest."""
    a = np.zeros((n, 40))
    for frame in range(n):
        a[frame, 0] = frame
        dam = (500 - rate * frame, 300) if frame < 20 else (100 - 3 * (frame - 20), 300)
        pup = (120, 300) if frame < 20 else dam
        for col in range(1, 22, 3):
            a[frame, col:col + 3] = [dam[0] + col, dam[1], 1]
        for col in range(22, 40, 3):
            a[frame, col:col + 3] = [pup[0], pup[1] + col - 22, 1]
    return pd.DataFrame(a)


def test_numeric_compatibility_original_check():
    a = np.zeros((6, 40))
    for frame in range(6):
        a[frame, 0] = frame
        for col in range(1, 40, 3):
            a[frame, col:col + 3] = [100 + 20 * frame + col, 100 + col, 1]
    df, size = ns["mean_calculator"](pd.DataFrame(a))
    assert size > 0
    assert ns["first_encounter"](df) == 1
    df.loc[2, ["pupx", "pupy"]] = -1
    ns["remove_outliers"](df)
    assert df.loc[2, "pupx"] == (df.loc[1, "pupx"] + df.loc[3, "pupx"]) / 2
    nest = Polygon([(0, 0), (1, 0), (1, 1), (0, 1)])
    assert ns["dam_distance"](df, nest, stop=6) == 100


def test_thresholds_come_from_config():
    assert ns["ENCOUNTER_THRESHOLD_PX"] == 100 and ns["MIN_STEP_PX"] == 10
    df, _ = ns["mean_calculator"](tracks())
    encounter = ns["first_encounter"](df)
    assert encounter is not None and 15 <= encounter <= 20


def test_no_body_length_points_gives_zero_size():
    a = np.zeros((3, 40)); a[:, 0] = range(3)
    _, size = ns["mean_calculator"](pd.DataFrame(a))
    assert size == 0


def test_retrieval_detected_after_encounter():
    df, _ = ns["mean_calculator"](tracks())
    ns["remove_outliers"](df)
    nest = Polygon([(0, 250), (90, 250), (90, 350), (0, 350)])
    encounter, retrieval = ns["first_encounter"](df), ns["success"](df, nest)
    assert encounter is not None and retrieval is not None and retrieval > encounter


def test_stopped_scans_are_reported():
    with pytest.warns(RuntimeWarning, match="final nest scan stopped at frame 12"):
        ns["_scan_stopped"]("final nest scan", 12, KeyError(12))
