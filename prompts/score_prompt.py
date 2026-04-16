from langchain_core.prompts import PromptTemplate

score_prompt = PromptTemplate.from_template("""
Assign a score between 0–100.

Rules:
- If match ≥ 80 → score 80–100
- If match 50–79 → score 50–79
- If match < 50 → score 0–49
- Return ONLY number

Data:
{match_data}
""")