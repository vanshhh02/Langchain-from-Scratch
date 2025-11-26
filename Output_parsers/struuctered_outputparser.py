from langchain_huggingface import ChatHuggingFace ,HuggingFaceEndpoint
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StructuredOutputParser, ResponseSchema


load_dotenv()
llm =  HuggingFaceEndpoint(
    repo_id = "mistralai/Mixtral-8x7B-Instruct-v0.1",
    task = "text-generation"
)
model = ChatHuggingFace(llm=llm)

schema = [
    ResponseSchema(name='fact1',description = 'fact1 zbout the topic'),
    ResponseSchema(name='fact2',description = 'fact2 zbout the topic'),
    ResponseSchema(name='fact3',description = 'fact3 zbout the topic')
]

parser = StructuredOutputParser.from_response_schemas(schema)

template = PromptTemplate(
    template='give 3 facts about the {topic}/n {format_instruction}',
    input_types=['topic'],
    partial_variables={'format_instruction' :parser.get_format_instructions()}

)

prompt = template.invoke({'topic':'bLACK HOLE'})

result  = model.invoke(prompt)
finalresult = parser.parse(result.content)
print(finalresult)