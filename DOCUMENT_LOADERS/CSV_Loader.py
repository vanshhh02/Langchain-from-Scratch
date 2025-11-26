
from langchain_community.document_loaders import CSVLoader


loader = CSVLoader(file_path='path of the file')

docs = loader.load()
print(type(docs))

print(len(docs)) # for every row we get a doc object

print(docs[0])