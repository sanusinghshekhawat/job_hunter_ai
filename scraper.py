import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright
from filters import fresher_filter
import ui


UA="Mozilla/5.0"


async def scrape_indeed(page,config):

    jobs=[]

    roles=config['roles'].split(",")

    locs=config['locations']

    for role in roles:

        for loc in locs:

            ui.step(f"Searching Indeed: {role} {loc}")

            url=f"https://in.indeed.com/jobs?q={role}&l={loc}&sort=date"

            await page.goto(url)

            await asyncio.sleep(2)

            soup=BeautifulSoup(

                await page.content(),

                "html.parser"

            )

            cards=soup.find_all("div")

            for c in cards:

                text=c.get_text()

                if role.lower() in text.lower():

                    title=role

                    if not fresher_filter(title):

                        continue

                    jobs.append({

                        "title":title,
                        "company":"Unknown",
                        "location":loc,
                        "url":url,
                        "source":"Indeed"

                    })

    return jobs


async def scrape_all_boards(config):

    ui.section("JOB DISCOVERY")

    async with async_playwright() as pw:

        browser=await pw.chromium.launch()

        context=await browser.new_context(user_agent=UA)

        page=await context.new_page()

        indeed=await scrape_indeed(page,config)

        await browser.close()

    unique=list({

        j['title']+j['location']:j

        for j in indeed

    }.values())

    ui.success(f"Found {len(unique)} jobs")

    return unique[:60]