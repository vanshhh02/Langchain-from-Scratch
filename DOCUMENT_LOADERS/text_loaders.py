from langchain_community.document_loaders import TextLoader 
from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel,RunnableBranch,RunnablePassthrough
load_dotenv()

llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation"
)
model = ChatHuggingFace(llm=llm)

prompt = PromptTemplate(
    template='Genetare a summary on this poem /n {poem}',
    input_variables=['poem']
)
parser = StrOutputParser()

loader = TextLoader()

docs = loader.load()
print(type(docs))

print(len(docs))

print(docs[0])

chain = prompt | model | parser

result = chain.invoke({'poem':docs[0].page_content})
print(result)