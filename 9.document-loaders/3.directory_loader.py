from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader = DirectoryLoader(
    path='C:\\Users\\anshuman.raj\\langchain-practice\\9.document-loaders\\books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load() #Returns a generator, not a list.
                          #Streams files one by one (memory efficient).
                          #You must iterate over it directly:

for document in docs:
    print(document.metadata)