from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence ,RunnableLambda,RunnablePassthrough,RunnableParallel
load_dotenv()

def word_count(text):
    return len(text.split())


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

joke_gen_chain = RunnableSequence(prompt,model,parser)

paralel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'word_count' : RunnableLambda(lambda x: len(x.split()))
})

final_chain = RunnableSequence(joke_gen_chain,paralel_chain)

result = final_chain.invoke({'topic':'AI' })
print(result)


