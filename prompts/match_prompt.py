from langchain_core.prompts import PromptTemplate

match_prompt = PromptTemplate.from_template("""
Compare the resume with the job description.

Return:
- Matched Skills (only from resume)
- Missing Skills (only those not present)
- Match Percentage (0–100)

Rules:
- Do NOT assume any skills
- Only use skills explicitly mentioned in resume
- If experience requirement is satisfied, do NOT include it in missing skills
- Treat "2+ years experience" as satisfied if resume has >=2 years
- Do NOT generate code
- Return clean and structured output only
- Keep percentage realistic and consistent

Job Description:
{jd}

Resume Data:
{resume_data}
""")