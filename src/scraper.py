import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

from src.filters import fresher_filter


async def scrape_indeed(roles,location):

    jobs=[]

    async with async_playwright() as pw:

        browser=await pw.chromium.launch(headless=False)

        context = await browser.new_context(

            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"

        )

        page = await context.new_page()
        page=await browser.new_page()

        for role in roles:

            search_role=role.strip().replace(" ","+")

            search_loc=location.replace(" ","+")

            url=f"https://in.indeed.com/jobs?q={search_role}&l={search_loc}&sort=date"

            try:

                await page.goto(url, wait_until="domcontentloaded", timeout=60000)

                await page.wait_for_timeout(5000)

            except:

                print("Retry loading page")

                await page.goto(url)

                await page.wait_for_timeout(7000)
            await asyncio.sleep(3)

            soup=BeautifulSoup(

                await page.content(),

                "html.parser"

            )

            cards=soup.select("div.cardOutline")

            for card in cards:

                title_elem=card.select_one("h2.jobTitle")

                if not title_elem:
                    continue

                title=title_elem.get_text(strip=True)

                if not fresher_filter(title):
                    continue

                comp_elem=card.select_one("span[data-testid='company-name']")

                company=comp_elem.get_text(strip=True) if comp_elem else "Unknown"

                link_elem=card.select_one("a")

                if link_elem:

                    link="https://in.indeed.com"+link_elem.get("href")

                else:

                    link=url

                jobs.append({

                "title":title,

                "company":company,

                "location":location,

                "url":link,

                "source":"Indeed",

                "match_score":0,

                "skills_matched":[],

                "apply_priority":"LOW"

                })

        await browser.close()

    print("DEBUG jobs scraped:", len(jobs))
    return jobs[:50]