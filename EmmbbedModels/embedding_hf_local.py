from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

text = 'delhi is the capital of india'
result = embeddings.embed_query(text)
print(str(result))   


# for multiple documents

documents = ['delhi is the capital of india',
'mumbai is the financial capital of india']
result = embeddings.embed_documents(documents)
print(str(result)) 