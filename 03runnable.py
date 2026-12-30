from langchain_core.runnables import RunnableLambda

def clean_question(question):
    return question.strip().lower()

cleaner = RunnableLambda(clean_question)

result = cleaner.invoke("     HELLO WORLD   ")

print(result)





