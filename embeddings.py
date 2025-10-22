from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

def generate_embeddings(data):
    result = []
    embedding = OpenAIEmbeddings(model="text-embedding-3-large")
    # print(data)
    for i in data:
        result.append(embedding.embed_query(i.answer))
    return result

def generate_embeddings_simple(data):
    result = []
    embedding = OpenAIEmbeddings(model="text-embedding-3-large")
    # print(data)
    for i in data:
        result.append(embedding.embed_query(i))
    return result

# result = generate_embeddings("""The Importance of Time Management
# Time is one of the most valuable resources in our lives, yet it is often the most wasted. Effective time management is not about working harder, but about working smarter. It allows individuals to prioritize tasks, reduce stress, and achieve goals more efficiently.

# In academic life, time management helps students balance study, assignments, and personal activities. Those who plan their schedules properly are less likely to experience last-minute pressure. Similarly, in professional environments, employees who manage time effectively tend to be more productive and reliable, gaining respect from peers and superiors..""")
# print(len(result))