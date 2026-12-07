"""Load the scoring functions of MAS/functions.py without importing DLC/Detectron2."""
import ast
import logging
import math
import warnings
from pathlib import Path
from statistics import mean, StatisticsError

import numpy as np
import pandas as pd
from shapely import Point, Polygon

import importlib.util

ROOT = Path(__file__).resolve().parents[1]
NAMES = {"dist", "mean_calculator", "remove_outliers", "is_gone", "dam_is_lost", "dam_above",
         "first_encounter", "dam_distance", "is_nest_poly", "dist_to_nest_border", "_scan_stopped", "success"}


def load(source=ROOT / "MAS/functions.py"):
    spec = importlib.util.spec_from_file_location("mas_config", ROOT / "MAS/config.py")
    config = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(config)
    tree = ast.parse(Path(source).read_text())
    module = ast.Module(body=[n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in NAMES], type_ignores=[])
    ns = dict(pd=pd, np=np, m=math, mean=mean, StatisticsError=StatisticsError, Point=Point, Polygon=Polygon,
              logging=logging, warnings=warnings,
              **{k: getattr(config, k) for k in dir(config) if k.isupper()})
    exec(compile(module, str(source), "exec"), ns)
    return ns
