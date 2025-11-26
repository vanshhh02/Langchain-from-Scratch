from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence , RunnableParallel
load_dotenv()

llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation"
)
model = ChatHuggingFace(llm=llm)

prompt1 = PromptTemplate(
    template='Genetare a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Genetare a linkdin post about {topic}',
    input_variables=['topic']
)

parser = StrOutputParser()

paralel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1,model,parser),
    'linkdin':RunnableSequence(prompt2,model,parser)
}
)

result = paralel_chain.invoke({'topic':'AI'})
print(result['tweet'])
print(result['linkdin'])