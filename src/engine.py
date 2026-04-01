import json
import asyncio

from google import genai
from google.genai import types

from src.scraper import scrape_indeed
from src.scorer import extract_skills,score_job
from src.paths import CONFIG,RESUME_FILE,ANALYSIS_FILE
from src import ui
from src.paths import PROFILE_FILE

TEST_MODE = True


class JobEngine:


    def __init__(self,key):

        self.client=genai.Client(api_key=key)

        self.model="gemini-2.0-flash"



    def analyze_resume(self):

        ui.section("RESUME ANALYSIS")

        if TEST_MODE:

            ui.warn("TEST MODE: Using mock recruiter analysis")

            analysis="""

RESUME INTELLIGENCE REPORT

Overall Rating: 7.6/10

Technical Depth: 8.5/10
Strong Python, SQL and ML exposure.

Impact Strength: 7/10
Good metrics but more business impact numbers needed.

Role Alignment: 8/10
Projects align well with Data Analyst roles.

Experience Quality: 7/10
Strong infra experience, moderate data exposure.

Resume Structure: 6.5/10
Formatting inconsistencies present.

Market Competitiveness: 7.2/10
Above average fresher profile.

Interview Potential: 7.0/10
Good shortlist potential for analyst roles.

Profile Completeness: 7.5/10
LinkedIn present but portfolio missing.

STRENGTHS:

• Strong SQL foundation
• Practical ML projects
• IIT background
• Analytics exposure

WEAKNESSES:

• No deployment work
• No cloud exposure
• Limited BI dashboards

HIGH IMPACT IMPROVEMENTS:

• Add deployed ML project
• Add Tableau dashboard
• Add Docker basics

RECRUITER VERDICT:

Strong Data Analyst candidate with ML potential.
Needs one strong production project to become highly competitive.

"""

            with open(ANALYSIS_FILE,"w") as f:

                f.write(analysis)

            ui.success("Resume evaluated across hiring dimensions")

            ui.success("Detailed analysis saved in output folder")

            return analysis


        try:

            with open(RESUME_FILE,"rb") as f:

                rb=f.read()

            prompt = """

            You are a senior technical recruiter evaluating a candidate.

            Produce output in EXACTLY THREE SECTIONS.

            DO NOT MERGE SECTIONS.

            --------------------------------------------------

            SECTION A: QUICK SUMMARY

            Provide concise recruiter dashboard view:

            Overall Rating: X/10

            Technical Depth: X/10 (one line)
            Impact Strength: X/10 (one line)
            Role Alignment: X/10 (one line)
            Experience Quality: X/10 (one line)
            Market Competitiveness: X/10 (one line)
            Interview Potential: X/10 (one line)
            Profile Completeness: X/10 (one line)

            Top Strengths:
            • bullets

            Top Weaknesses:
            • bullets

            Top 3 Improvements:
            • bullets

            --------------------------------------------------

            SECTION B: DETAILED RECRUITER ANALYSIS

            Write a detailed professional evaluation covering:

            Technical capability
            Project quality
            Experience quality
            Market positioning
            Resume structure
            Hiring risks
            Differentiation factors
            Recruiter perception
            Improvement roadmap

            Write like an internal recruiter evaluation report.

            --------------------------------------------------

            SECTION C: CANDIDATE_PROFILE_JSON

            Return VALID JSON ONLY.

            No explanations.

            Fields:

            experience_level
            target_roles
            technical_depth_score
            impact_score
            market_competitiveness
            interview_readiness
            core_strengths
            weaknesses
            missing_skills
            github_present
            linkedin_present
            portfolio_present
            project_links_present
            contact_complete
            availability
            notice_period
            deployment_experience
            cloud_experience
            ml_depth
            analytics_strength
            differentiation_score
            shortlist_probability_estimate

            Return ONLY JSON.

            --------------------------------------------------

            Follow section structure strictly.
            Ensure JSON is valid and parsable.

            """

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

            analysis=r.text

            parts = analysis.split("SECTION")

            quick = ""
            detailed = ""
            profile_json = ""

            for p in parts:

                if "A: QUICK" in p:
                    quick = p

                if "B: DETAILED" in p:
                    detailed = p

                if "C: CANDIDATE_PROFILE_JSON" in p:
                    profile_json = p

            with open(ANALYSIS_FILE, "w") as f:

                f.write(detailed)



            json_text = profile_json.split("JSON")[1]

            with open(PROFILE_FILE, "w") as f:

                f.write(json_text)

            ui.section("CANDIDATE QUICK SUMMARY")

            print(quick)

            ui.success("Resume evaluated across hiring dimensions")

            ui.success("Detailed analysis saved in output folder")

            return analysis


        except Exception as e:

            ui.warn("Resume AI failed")

            return "python sql excel data analysis"



    async def run(self):

        with open(CONFIG) as f:

            config=json.load(f)


        ui.step("Analyzing resume")

        analysis=self.analyze_resume()


        ui.section("CANDIDATE QUICK SCORE")

        lines=analysis.split("\n")

        for line in lines:

            if "Overall Rating" in line:

                print(line)

            if "Technical Depth" in line:

                print(line)

            if "Interview Potential" in line:

                print(line)

            if "Market Competitiveness" in line:

                print(line)


        ui.section("KEY STRENGTHS")

        show=False

        for line in lines:

            if "STRENGTHS" in line:

                show=True

                continue

            if "WEAKNESSES" in line:

                break

            if show and line.strip():

                print(line)


        ui.section("TOP IMPROVEMENTS")

        show=False

        for line in lines:

            if "HIGH IMPACT IMPROVEMENTS" in line:

                show=True

                continue

            if "RECRUITER VERDICT" in line:

                break

            if show and line.strip():

                print(line)


        ui.info("Full resume analysis saved in output/resume_analysis.txt")


        resume_skills=extract_skills(analysis)


        roles=config["roles"].split(",")


        ui.section("JOB DISCOVERY")

        ui.step("Searching Indeed")

        jobs=await scrape_indeed(

            roles,

            config["location"]

        )

        ui.success(f"Jobs found: {len(jobs)}")


        ui.section("MATCHING ENGINE")

        ui.step("Scoring jobs")

        scored=[]

        for j in jobs:

            scored.append(

                score_job(j,resume_skills)

            )

        ui.success("Scoring complete")


        return scored