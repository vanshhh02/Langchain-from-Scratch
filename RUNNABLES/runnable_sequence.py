from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
load_dotenv()

prompt = PromptTemplate(
    template='write a joke about {topic}',
    input_variables=['topic']
)

llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation"
)
model = ChatHuggingFace(llm=llm)

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='exlain the following joke {text}',
    input_variables=['text']
)

chain = RunnableSequence(prompt,model,parser,prompt2,model,parser)

result = chain.invoke({'topic':'AI'})
print(result)