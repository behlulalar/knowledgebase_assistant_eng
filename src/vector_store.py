from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from src.config import Config
from src.loader import split_documents, load_all_documents
import os 

def build_vector_store(data_folder= "data/docs", persist_directory=None):
    
    persist_directory = persist_directory or Config.CHROMA_DB_PATH

    documents = load_all_documents(data_folder)
    if not documents:
        print("There is no file. Please check the Data/Docs file for documents.")
        return None
    
    chunks = split_documents(documents)
    print(f"{len(chunks)} part of file created.")

    embeddings = OpenAIEmbeddings(openai_api_key=Config.OPENAI_API_KEY)

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_directory
    )

    print(f"'{persist_directory}' is saved to Chroma DB.")
    return db

def load_vector_store(persist_directory=None):

    persist_directory = persist_directory or Config.CHROMA_DB_PATH

    if not os.path.exists(persist_directory):
        print(f"{persist_directory} couldn't find. Please start build_vector_store first.")
        return None
    
    embeddings = OpenAIEmbeddings()

    db = Chroma(
        persist_directory=persist_directory,
        embedding_function=embeddings
        )
    
    print(f"Chroma DB uploaded from '{persist_directory}'.")
    return db

