from langchain_core.prompts import PromptTemplate

extract_prompt = PromptTemplate.from_template("""
Extract the following from the resume:

- Skills
- Experience (in years)
- Tools/Technologies

Rules:
- Do NOT assume anything
- Include even basic skills
- Return ONLY JSON
- Do NOT add explanation

Resume:
{resume}
""")