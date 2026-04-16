from langchain_core.prompts import PromptTemplate

explain_prompt = PromptTemplate.from_template("""
You are an AI recruiter.

Explain the score STRICTLY based on given data.

Rules:
- Use ONLY provided match data
- Do NOT assume anything
- Do NOT add extra skills
- Do NOT ask questions
- Do NOT say "no context"

Include:
- Strengths (matched skills)
- Weaknesses (missing skills)
- Final justification

Return clear explanation only.

Data:
{score_data}
""")