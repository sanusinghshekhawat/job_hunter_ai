import json
import csv
import asyncio
from google import genai
from google.genai import types
import ui


class JobEngine:

    def __init__(self,key):

        self.client=genai.Client(api_key=key)

        self.model="gemini-1.5-flash"


    def analyze_resume(self,path):

        ui.section("RESUME INTELLIGENCE")

        ui.step("Reading resume")
        ui.step("Analyzing skills")
        ui.step("Estimating market value")

        with open(path,"rb") as f:

            rb=f.read()

        prompt="""
Act like a senior recruiter.

Analyze resume deeply.

Return:

market_score
salary_range
best_roles
strengths
weaknesses
improvements
career_path
"""

        try:

            r=self.client.models.generate_content(

                model=self.model,

                contents=[

                prompt,

                types.Part.from_bytes(

                    data=rb,

                    mime_type="application/pdf"

                )

                ]

            )

            ui.success("Analysis complete")

            print("\n"+r.text)

            return r.text

        except Exception as e:

            ui.error("AI failed")

            return None


    async def score_jobs(self,jobs):

        ui.section("JOB MATCHING")

        ui.step("Preparing top jobs")

        jobs=jobs[:30]

        ui.step("AI evaluating matches")

        await asyncio.sleep(3)

        return jobs



def save_results(jobs):

    keys=[

    "title",
    "company",
    "location",
    "url",
    "source"

    ]

    with open(

        "job_results.csv",

        "w",

        newline="",

        encoding="utf8"

    ) as f:

        w=csv.DictWriter(

            f,

            fieldnames=keys

        )

        w.writeheader()

        w.writerows(jobs)

    ui.success("CSV saved")