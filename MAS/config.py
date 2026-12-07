import os


#Setup
FIRST_START = 1
ROOT = os.path.dirname(__file__)

#Model path
DLCDETECTOR = os.environ.get('MAS_DLC_CONFIG', os.path.join(ROOT, 'Models', 'PRT-Benj-2024-01-30', 'config.yaml'))
NESTDETECTOR = os.environ.get('MAS_NEST_MODEL', os.path.join(ROOT, 'Models', 'Nest10'))

#Misc
DAMSIZECM = 8.5
MIN_AREA_THRESHOLD = 250
NEST_BORDER_THRESHOLD = 10
DLC_THRESHOLD = 0.7

# Scoring thresholds in pixels (values used for the published analyses).
# They depend on camera resolution and distance: adapt them to new setups.
ENCOUNTER_THRESHOLD_PX = 100   # dam head - pup distance counted as an encounter
MIN_STEP_PX = 10               # frame-to-frame dam moves at or below this are ignored as jitter
