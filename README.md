# MAS-PRT

Machine-Automated Scoring of Pup Retrieval Test

[Instruction manual](https://mas.readthedocs.io/)


MAS is a pipeline designed to score automatically the Pup Retrieval Test. It computes automatically multiple variables, including : 

- Time to first encounter
- Time to retrieve the pup
- Distance
- Size of the Nest

Article: Cáceres-Rodríguez A., Strauss B., Ferragu J., Pereira J., Iezzi D., Chavis P., Manzoni O.J. (2026). *Automated pup-level analysis reveals distinct effects of prenatal CBD and THC exposure on maternal retrieval*. bioRxiv, [doi:10.64898/2026.09.22.753513](https://doi.org/10.64898/2026.09.22.753513).

Software archive (Zenodo): all versions [10.5281/zenodo.23666984](https://doi.org/10.5281/zenodo.23666984); version 1.0.0, the code of the article: [10.5281/zenodo.24938718](https://doi.org/10.5281/zenodo.24938718). Trained models: [10.5281/zenodo.24935942](https://doi.org/10.5281/zenodo.24935942). See `CITATION.cff` for how to cite.


[Installation guide](https://mas.readthedocs.io/en/latest/install.html#installation)


To work, MAS uses a DeepLabCut detection of both the pup and the dam, and an automated detection of the Nest using Detectron2

## Trained models

The trained models (DeepLabCut pose model `PRT-Benj-2024-01-30` and Detectron2 nest detector `Nest10`) are archived on Zenodo: [10.5281/zenodo.24935942](https://doi.org/10.5281/zenodo.24935942). At first launch MAS downloads `Models.zip` from Zenodo, checks its SHA-256 (`3022e73f…822b`) and extracts it into the package; the former Google Drive copy is only used as a fallback. Without internet access, download `Models.zip` from the Zenodo record and unzip it into the `MAS` folder (or run `python -m MAS.models_download`).

## DeepLabCut version

The `main` branch runs the **published DeepLabCut 2 workflow** (TensorFlow-trained model `PRT-Benj-2024-01-30`); follow the [installation guide](https://mas.readthedocs.io/en/latest/install.html#installation). Use it for scientific analyses.

An adaptation to DeepLabCut 3.0.2 (Python 3.10–3.12) is kept on the [`dlc3` branch](https://github.com/OliManzoni/MAS-PRT/tree/dlc3), with its migration notes. It has passed synthetic checks only and **has not been validated on real videos**: before adopting it, score 10–20 videos already scored with DeepLabCut 2 and compare first-encounter and retrieval times and distances. The DeepLabCut team plans to phase out its TensorFlow engine, so a PyTorch model (and a new validation) will eventually be needed.

## Scoring thresholds

Pixel thresholds are set in `MAS/config.py`: `ENCOUNTER_THRESHOLD_PX` (100 px, dam head–pup distance counted as an encounter), `MIN_STEP_PX` (10 px, dam moves at or below this between frames are ignored as jitter, so total distance is a lower bound) and `NEST_BORDER_THRESHOLD` (10 px). The defaults are those of the published analyses; they depend on camera resolution and distance and should be checked for a new setup. Pixel distances are converted to cm with the dam's body length (`DAMSIZECM`).

## Tests

`python -m pytest tests -q` runs the scoring and statistical tests (no GPU or DeepLabCut needed); they also run automatically on GitHub for every change.


## Statistical analysis

The [analysis folder](analysis/README.md) contains a documented Jupyter notebook and equivalent Python script for distance and trial-order mixed-effects analyses. Input columns, group labels, reference levels, outcomes and units are configurable for compatible trial-level pup-retrieval datasets. The code includes effect-size estimates and confidence intervals; datasets are supplied by the user.
