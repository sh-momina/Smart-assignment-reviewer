from langchain_text_splitters import RecursiveCharacterTextSplitter
from dotenv import load_dotenv

load_dotenv()

def split_data(data):
    splitter = RecursiveCharacterTextSplitter(
    chunk_size = 300,
    chunk_overlap = 150
)

    docs = splitter.split_text(data)
    return docs