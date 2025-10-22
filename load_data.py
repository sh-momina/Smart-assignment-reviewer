from langchain_community.document_loaders import PyPDFLoader, UnstructuredWordDocumentLoader

def load_data(url:str):
    loader = PyPDFLoader(file_path=url)
    
    docs = loader.load()

    # print(docs[0].page_content)
    return docs[0].page_content
    
# load_data(r"D:\study\projects\FYP\skill_assessment\data\A2.pdf")