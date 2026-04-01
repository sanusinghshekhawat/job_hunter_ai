import json
import shutil

from src.paths import RESUME_FILE,CONFIG,ensure_dirs
from src import ui


def setup():

    ui.section("PROFILE SETUP")

    roles=input(
    "Target roles: "
    ).strip()

    if not roles:

        roles="Data Analyst"

    loc=input(
    "Location: "
    ).strip()

    if not loc:

        loc="India"

    key=input(
    "Gemini API key: "
    ).strip()

    if not key:

        ui.error("API key required")

        exit()

    resume=input(

    "Resume path: "

    )

    ensure_dirs()

    shutil.copy(resume,RESUME_FILE)

    config={

    "api_key":key,

    "roles":roles,

    "location":loc

    }

    with open(CONFIG,"w") as f:

        json.dump(config,f)

    ui.success("Profile saved")