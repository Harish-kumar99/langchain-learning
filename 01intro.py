from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_output_tokens=200
)

messages = [
    ("system", "You are a Python teacher. Use simple English."),
    ("human", "What is a Python variable?")
]

response = model.invoke(messages)

print(response)