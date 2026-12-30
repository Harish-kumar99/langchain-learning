from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    max_output_tokens=200
)

response = model.invoke(
    "Explain python variables in one sentence"
)

parser = StrOutputParser()
answer = parser.invoke(response)
print(answer)
print(type (answer))