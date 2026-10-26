"""Central project paths (all relative to the project root)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw" / "simargl2022"
DATA_INTERIM = ROOT / "data" / "interim"
DATA_PROCESSED = ROOT / "data" / "processed"
CONFIGS = ROOT / "configs"
RESULTS = ROOT / "results"
EXTERNAL_REPO = ROOT / "external" / "XAI_NIDS"

KAGGLE_DATASET = "h2020simargl/simargl2022"
KAGGLE_DOWNLOAD_URL = "https://www.kaggle.com/api/v1/datasets/download/{ds}/{fname}"
KAGGLE_LIST_URL = "https://www.kaggle.com/api/v1/datasets/list/{ds}"

# The 19 files read by the authors' RoEduNet-SIMARGL2021/*_final.py scripts
# (malware-03-25-2022-17-57-07.csv is commented out in every script).
AUTHOR_FILES = [
    "dos-03-15-2022-15-44-32.csv",
    "dos-03-16-2022-13-45-18.csv",
    "dos-03-17-2022-16-22-53.csv",
    "dos-03-18-2022-19-27-05.csv",
    "dos-03-19-2022-20-01-53.csv",
    "dos-03-20-2022-14-27-54.csv",
    "normal-03-15-2022-15-43-44.csv",
    "normal-03-16-2022-13-44-27.csv",
    "normal-03-17-2022-16-21-30.csv",
    "normal-03-18-2022-19-17-31.csv",
    "normal-03-18-2022-19-25-48.csv",
    "normal-03-19-2022-20-01-16.csv",
    "normal-03-20-2022-14-27-30.csv",
    "portscanning-03-15-2022-15-44-06.csv",
    "portscanning-03-16-2022-13-44-50.csv",
    "portscanning-03-17-2022-16-22-53.csv",
    "portscanning-03-18-2022-19-27-05.csv",
    "portscanning-03-19-2022-20-01-45.csv",
    "portscanning-03-20-2022-14-27-49.csv",
]
EXCLUDED_FILES = ["malware-03-25-2022-17-57-07.csv"]
