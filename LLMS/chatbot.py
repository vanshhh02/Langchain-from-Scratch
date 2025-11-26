from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from langchain_core.messages import SystemMessage , HumanMessage,AIMessage

from dotenv import load_dotenv

load_dotenv()

llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation",
    max_new_tokens=150
)
model =  ChatHuggingFace(llm = llm)

chathistory = [
    SystemMessage(content='YOU are a helpful asistant!')
]


while True:
    user_input = input('you:')
    chathistory.append(HumanMessage(content=user_input))
    if user_input == 'exit':
        break
    result = model.invoke(chathistory)
    chathistory.append(AIMessage(content=result.content))
    print('AI:' , result.content)

print(chathistory)    