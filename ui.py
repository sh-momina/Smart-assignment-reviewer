import streamlit as st
import os
from load_data import load_data
from split_data import split_data
from vector_store import store_data
from dotenv import load_dotenv
from langchain.schema import Document
from structure_output import get_output, get_model_output
from embeddings import generate_embeddings
from similarity import check_similarity
from database import get_data
import firebase_admin
from firebase_admin import db, credentials
from prompt import actual_data

credentials = credentials.Certificate("key.json")
database_url = os.environ["database_url"]
# firebase_admin.initialize_app(credentials, {"databaseURL" : database_url})
ref = db.reference("Assignment_qA")
all_data = ref.get()

load_dotenv()

# 🎨 Title Section
st.title("📘 Assignment Assessment System")
st.markdown("---")

file = st.file_uploader("📂 Upload your file in PDF format")

if file is not None:
    path_in = file.name
    complete_path = os.path.join("D:\study\projects\FYP\skill_assessment\data", path_in)
    st.info(f"✅ File uploaded: **{complete_path}**")
    
    data = load_data(complete_path)
    
    st.subheader("📝 User Response")
    user_data = get_output(data)
    st.success("User responses extracted successfully!")
    st.write(user_data)

    questions = []
    q_data = user_data.pair
    
    for i in q_data:
        questions.append(i.question)
        
    db_data = get_data(questions, ref, all_data)
    
    st.subheader("📊 Database Response")
    st.write(db_data)

    # user_data_embedding = generate_embeddings(user_data.pair)
    # st.write(user_data_embedding)

    st.subheader("🤖 Model Response")
    model_data = get_model_output(user_data, db_data)
    st.write(model_data)
    
    
    
    
    
    
    
    
    # model_data_embedding = generate_embeddings(model_data.answer)
    # st.write(model_data_embedding)
    
    # similarity = check_similarity(user_data_embedding, model_data_embedding)
    # st.write(similarity)
    
    # splited_data = split_data(data)
    # st.write(splited_data)
    
    # docs = []
    # for i in splited_data:
    #     docs.append(Document(page_content=i))
    
    # flag = store_data(docs)
    # if flag:
    #     st.success("✅ Data stored in vector store")
