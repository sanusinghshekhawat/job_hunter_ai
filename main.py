import asyncio
import json
import os

import scraper
import initializer
import ui

from engine import JobEngine,save_results

print("\nAI JOB HUNTER STARTING...\n")
def load():

    if not os.path.exists("config.json"):

        return None

    with open("config.json") as f:

        return json.load(f)


async def run():

    ui.section("AI JOB HUNTER")

    config=load()

    if not config:

        initializer.setup()

        config=load()

    engine=JobEngine(config['api_key'])

    engine.analyze_resume("my_resume.pdf")

    jobs=await scraper.scrape_all_boards(config)

    scored=await engine.score_jobs(jobs)

    save_results(scored)

    ui.tip()


asyncio.run(run())