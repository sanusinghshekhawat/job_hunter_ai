from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data"
RESUME = DATA / "resume"
CACHE = DATA / "cache"

OUTPUT = ROOT / "output"

CONFIG_DIR = ROOT / "config"

CONFIG = CONFIG_DIR / "config.json"

RESUME_FILE = RESUME / "my_resume.pdf"

CSV_FILE = OUTPUT / "job_results.csv"
ANALYSIS_FILE = OUTPUT/"resume_analysis.txt"
PROFILE_FILE = OUTPUT/"candidate_profile.json"


def ensure_dirs():

    DATA.mkdir(parents=True,exist_ok=True)

    RESUME.mkdir(parents=True,exist_ok=True)

    CACHE.mkdir(parents=True,exist_ok=True)

    OUTPUT.mkdir(parents=True,exist_ok=True)

    CONFIG_DIR.mkdir(parents=True,exist_ok=True)