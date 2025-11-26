from langchain_openai import ANTHROPIC
from dotenv import load_dotenv

load_dotenv()

chatmodel = ChatAnthropic(model = 'Claude-3.5')

result = chatmodel.invoke('what is capital of india')
print(result.content)