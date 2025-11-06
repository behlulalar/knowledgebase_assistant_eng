from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from src.config import Config
import os 

def get_retriever(persist_directory = None, search_k=4):
    
    persist_directory = persist_directory or Config.CHROMA_DB_PATH

    embeddings = OpenAIEmbeddings()

    if not os.path.exists(persist_directory):
        print(f"Warning: '{persist_directory}' couldn't find. Retriever couldn't created.")
        return None
    
    db = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    retriever = db.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 5, "fetch_k": 10,  "lambda_mult": 0.7} 
    )

    print(f"Retriever is created succesfuly from '{persist_directory}'")
    return retriever

