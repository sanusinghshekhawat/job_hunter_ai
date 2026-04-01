COMMON_SKILLS=[

"python",
"sql",
"excel",
"power bi",
"tableau",
"pandas",
"numpy",
"machine learning",
"statistics",
"data analysis"

]


def extract_skills(text):

    text=text.lower()

    found=[]

    for skill in COMMON_SKILLS:

        if skill in text:

            found.append(skill)

    return found


def priority(score):

    if score>=70:
        return "HIGH"

    if score>=40:
        return "MEDIUM"

    return "LOW"


def score_job(job,resume_skills):

    title=job["title"].lower()

    job_skills=extract_skills(title)

    overlap=set(job_skills)&set(resume_skills)

    score=len(overlap)*20

    if "analyst" in title:
        score+=10

    if "intern" in title:
        score+=5

    job["match_score"]=min(score,100)

    job["skills_matched"]=list(overlap)

    job["apply_priority"]=priority(score)

    return job