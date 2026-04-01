import asyncio
import json

from src.engine import JobEngine
from src.csv_utils import save_results
from src.paths import CONFIG,CSV_FILE,ensure_dirs
from src.initializer import setup
from src import ui


async def main():

    ensure_dirs()

    try:

        with open(CONFIG) as f:

            config=json.load(f)

    except:

        ui.warn("No config found")

        setup()

        with open(CONFIG) as f:

            config=json.load(f)


    engine=JobEngine(

    config["api_key"]

    )

    jobs=await engine.run()

    save_results(

    jobs,

    CSV_FILE

    )

    ui.section("SUMMARY")

    ui.stat("Total jobs", len(jobs))

    high = [j for j in jobs if j["apply_priority"] == "HIGH"]

    med = [j for j in jobs if j["apply_priority"] == "MEDIUM"]

    low = [j for j in jobs if j["apply_priority"] == "LOW"]

    ui.stat("High priority", len(high))

    ui.stat("Medium priority", len(med))

    ui.stat("Low priority", len(low))

    print(

    f"HIGH PRIORITY JOBS: {len(high)}"

    )

    ui.section("TOP MATCHES")

    for j in high[:5]:
        print(j["title"], "|", j["company"])

    ui.success(

    "Results saved"

    )


if __name__=="__main__":

    asyncio.run(main())