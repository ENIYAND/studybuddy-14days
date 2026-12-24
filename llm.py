from google.colab import userdata
from langchain_groq import ChatGroq

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=userdata.get("AI_AGENT_practice"),
    temperature=0.3,
    max_tokens=1024,
)

reply = llm.invoke([
    ("system", "You are a patient teacher. Answer in under 100 words."),
    ("human", "What is the difference between a measure and a calculated column in Power BI?"),
])
print(reply.content)
