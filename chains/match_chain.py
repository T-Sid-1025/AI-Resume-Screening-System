from langchain_groq import ChatGroq
from prompts.match_prompt import match_prompt

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0
)

match_chain = (match_prompt | llm).with_config({"run_name": "match_chain"})