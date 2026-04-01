import json
import shutil
import tkinter as tk
from tkinter import filedialog
import ui

CONFIG="config.json"


def setup():

    ui.section("PROFILE SETUP")

    root=tk.Tk()

    root.withdraw()

    path=filedialog.askopenfilename()

    shutil.copy(path,"my_resume.pdf")

    key=input("Gemini API key:")

    roles=input("Roles (Data Analyst etc):")

    loc=input("Locations:")

    config={

    "api_key":key,

    "roles":roles,

    "locations":loc.split(",")

    }

    with open(CONFIG,"w") as f:

        json.dump(config,f)

    ui.success("Profile saved")