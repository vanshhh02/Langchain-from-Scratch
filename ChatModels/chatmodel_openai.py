from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

chatmodel = OpenAI(model = 'gpt-4,temperatue=0,max_completion_tokens=10)

result = chatmodel.invoke('what is capital of india')
print(result.content)