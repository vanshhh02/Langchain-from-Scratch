from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate

load_dotenv()
llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation"
)
model = ChatHuggingFace(llm=llm)

#first prompt -> detailed summary
template1 = PromptTemplate(
    template="write a detailed report on {topic}",
    input_variables=["topic"]
)


#second prompt -> summary
template2 = PromptTemplate(
    template="write a five line summary on the following text./n {text}",
    input_variables=["text"])

prompt1 = template1.invoke({'topic':'black hole'})
result = model.invoke(prompt1)

prompt2 = template2.invoke({'text':result.content})
result2 = model.invoke(prompt2)
print(result2.content)

#WORKS