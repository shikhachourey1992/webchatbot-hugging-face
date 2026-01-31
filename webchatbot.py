import re
from transformers import pipeline
ai_bot=pipeline("text2text-generation",
                model="google/flan-t5-base")
rules={
    r"\bhtml\b":"HTML is hypertext markup language. it is use to structure web pages. ",
    r"\bcss\b":"CSS is cascading style sheet .it is used for styling the web pages.",
    r"\bjavascript\b":"javascript is a scripting language.it is used to make the web page interactive.",
    r"\bfrontend\b":"frontend refers to visual part of a website that user interact with.",
    r"\bbackend\b": "Backend handles server-side logic, databases, and APIs.",
    r"\bapi\b": "API allows different software applications to communicate with each other."
}
def rule_based_answer(question):
    question=question.lower()
    for pattern, answer in rules.items():
        if re.search(pattern, question):
            return answer
    return None
def ai_answer(question):
    prompt = f"""
    You are a web development expert.
    Answer clearly and correctly in simple language.
  

    Question:
    {question}

    Answer:
    """
    result = ai_bot(prompt, max_new_tokens=120, do_sample=False)
    return result[0]["generated_text"]
print("web development chatbot(type 'exit'to quit) ")
while True:
    user_input = input("You:")  
    if user_input.lower()=="exit":
        print("Bot:Goodbye")
        break
    response=rule_based_answer(user_input)
    if response:
        print("Bot(rule)",response)
    else:
        print("Bot(ai)",ai_answer(user_input))
