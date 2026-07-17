from app.services.qa import answer_question

question = "What is self attention?"

answer = answer_question(question)

print(answer)