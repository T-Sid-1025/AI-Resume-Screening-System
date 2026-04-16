from dotenv import load_dotenv
load_dotenv()

import os
from langsmith import traceable

from chains.extract_chain import extract_chain
from chains.match_chain import match_chain
from chains.score_chain import score_chain
from chains.explain_chain import explain_chain


def read_file(path):
    with open(path, "r") as f:
        return f.read()


# Load data
jd = read_file("data/job_description.txt")

resumes = {
    "STRONG": "data/strong_resume.txt",
    "AVERAGE": "data/average_resume.txt",
    "WEAK": "data/weak_resume.txt"
}


# ✅ FULL PIPELINE (ONE TRACE)
@traceable(name="full_pipeline")
def run_pipeline(resume_text):
    # Step 1: Extract
    extract = extract_chain.invoke({"resume": resume_text})

    # Step 2: Match
    match = match_chain.invoke({
        "jd": jd,
        "resume_data": extract.content
    })

    # Step 3: Score
    score = score_chain.invoke({
        "match_data": match.content
    })

    # Step 4: Explain
    explain = explain_chain.invoke({
        "score_data": f"""
Match Data:
{match.content}

Score:
{score.content}
"""
    })

    return extract, match, score, explain


# Run for all candidates
for label, path in resumes.items():
    print("\n" + "=" * 50)
    print(f"Processing {label} Candidate")
    print("=" * 50)

    resume = read_file(path)

    extract, match, score, explain = run_pipeline(resume)

    print("\n[EXTRACTED DATA]")
    print(extract.content)

    print("\n[MATCH RESULT]")
    print(match.content)

    print("\n[SCORE]")
    print(score.content)

    print("\n[EXPLANATION]")
    print(explain.content)