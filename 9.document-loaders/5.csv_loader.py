from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='C:\\Users\\anshuman.raj\\langchain-practice\\9.document-loaders\\Social_Network_Ads.csv')

docs = loader.load()

print(len(docs))

print(docs[1])

