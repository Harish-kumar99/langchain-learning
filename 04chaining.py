from langchain_core.runnables import RunnableLambda

def clean_question(question):
    return question.strip().lower()

def add_prefix(question):
    return "user asked: " + question

step1 = RunnableLambda(clean_question)
step2 = RunnableLambda(add_prefix)

#chain
chain = step1 | step2

result = chain.invoke("     HELLO WORLD   ")

print(result)





