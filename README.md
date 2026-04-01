\# AI Job Hunter CLI



An AI-assisted job search tool that analyzes your resume, determines your market positioning, and discovers relevant job opportunities from multiple platforms — all from a simple command-line interface.



This project is designed to help job seekers \*\*apply smarter instead of applying blindly\*\* by focusing on realistic opportunities with higher conversion chances.



\---



\# Why this project exists



Most job seekers fail not because they lack skills, but because they:



• Apply to unrealistic roles  

• Target wrong positions  

• Don't know their market value  

• Waste time on poor fit jobs  

• Apply randomly instead of strategically  



AI Job Hunter acts like a \*\*personal AI career assistant\*\* that helps you:



✔ Understand your resume strength  

✔ Identify realistic job targets  

✔ Filter irrelevant roles  

✔ Focus on high-probability applications  

✔ Organize job applications efficiently  



\---



\# Core Features



\# Resume Intelligence (AI Analysis)



The tool performs a recruiter-style evaluation of your resume and provides:



• Market competitiveness score  

• Realistic salary range  

• Best role positioning  

• Strength analysis  

• Weakness identification  

• Career growth potential  

• Resume improvement suggestions  

• Career direction advice  



This runs once and is cached to reduce API usage.



\---



\# Smart Job Discovery



The tool searches jobs from multiple sources such as:



• Indeed  

• Startup job platforms  

• Company career pages  



It automatically filters:



• Senior roles  

• Lead positions  

• Principal roles  

• Unrealistic experience requirements  



Focus remains on:



Entry level roles  

Junior roles  

Fresher roles  

Early career roles  



\---



\# Clean CLI Experience



The tool shows what it is doing instead of silently running:



Example:



AI JOB HUNTER



Loading profile...

Resume analysis available



Searching jobs...

Filtering senior roles...

Preparing best matches...

Saving results...



This makes the tool feel responsive and understandable.



\---



\# Actionable Output



The tool generates:



job\_results.csv



Containing:



• Job Title  

• Company  

• Location  

• Source platform  

• Apply link  



You can directly start applying from this file.



\---



\# Project Structure



job\_hunter\_ai/



main.py  

engine.py  

scraper.py  

filters.py  

ui.py  

initializer.py  



requirements.txt  

README.md  

.gitignore  



install\_requirements.bat  

start\_app.bat  



\---



\# Installation Guide (For Non Technical Users)



\# Step 1 — Download Project



Click:



Code → Download ZIP



Extract the folder.



\---



\# Step 2 — Install Requirements



Double click:



install\_requirements.bat



This will automatically:



• Install Python if missing  

• Install required libraries  

• Install browser automation  

• Setup dependencies  



Wait until installation completes.



\---



\# Step 3 — Start Application



Double click:



start\_app.bat



Follow the prompts.



\---



\# First Time Setup



The application will ask:



• Select your resume PDF

• Enter Gemini API key

• Enter target roles

• Enter preferred locations



This setup runs only once.



\---



\# Getting Gemini API Key



Go to:



https://aistudio.google.com/app/apikey



Steps:



1 Login

2 Click Create API key

3 Copy key

4 Paste into app



Free tier is sufficient.



\---



\# Daily Usage



Run:



start\_app.bat



The tool will:



• Load profile

• Analyze resume (first time only)

• Search jobs

• Filter unrealistic roles

• Generate CSV



Recommended workflow:



Run once daily  

Apply top 10 jobs  

Repeat consistently  



Consistency matters more than volume.



\---



\# Recommended Job Strategy



Focus on roles like:



Data Analyst  

Business Analyst  

Analytics roles  

Junior ML roles  

Associate roles  



Avoid:



Senior roles  

Lead roles  

Principal roles  

Architect roles  



Unless explicitly fresher friendly.



\---



\# Tips For Better Results



Apply within 48 hours of posting.



Companies prioritize early applicants.



Apply daily instead of bulk applying once.



Improve resume based on AI suggestions.



Focus on realistic roles first.



\---



\# Troubleshooting



\# Python not found



Run:



install\_requirements.bat



again.



\---



\# No jobs found



Try:



Add more locations  

Add more roles  

Reduce salary expectations  



\---



\# Gemini API quota exceeded



Free tier has limits.



Options:



Wait 24 hours  

Create new API key  

Use scraper without AI  



\---



\# Playwright errors



Run:



playwright install



\---



\# CSV not opening



Install Excel or open using:



Google Sheets  

LibreOffice  

Notepad  



\---



\# Security Notice



Never upload:



config.json  

my\_resume.pdf  

job\_results.csv  

API keys  



These are excluded via .gitignore.



\---



\# Limitations



This tool:



Does NOT auto apply  

Does NOT guarantee interviews  

Does NOT replace networking  

Does NOT bypass ATS systems  



It improves targeting efficiency.



\---



\# Roadmap



Planned improvements:



Application tracker  

Duplicate job detection  

Daily job alerts  

Resume ATS scoring  

GUI version  

Offline mode  

Job ranking AI  

Skill gap analyzer  



\---



\# Future Vision



Convert this into:



Personal career operating system



Where user can:



Track applications  

Track interviews  

Track rejections  

Track improvements  

Track growth  



\---



\# Disclaimer



This project is intended for:



Personal productivity  

Learning automation  

Improving job search efficiency  



Users must respect job platform terms of service.



\---



\# Author



Built by:



Sahil Singh Shekhawat



As a personal AI job search productivity tool.



\---



\# Contributions



Feel free to fork and improve.



Possible contributions:



Better job sources  

Better filtering  

Better scoring  

Better CLI  

GUI version  

Application tracking  



\---



\# Practical Advice



The best job search strategy is:



Consistency > Volume



Applying smart beats applying everywhere.



\---



\# Final Note



This tool will not get you a job.



But it can significantly improve:



Targeting  

Efficiency  

Strategy  

Consistency  



Which increases your probability of success.



Use it daily.

