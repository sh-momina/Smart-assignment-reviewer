from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

def store_data(docs):
    vector_store = FAISS.from_documents(
    documents=docs,
    embedding=OpenAIEmbeddings()
    )
    return True