import os 
import logging 
from langchain_community.document_loaders import PyPDFLoader, TextLoader, Docx2txtLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_all_documents(folder_path):
    docs = []

    if not os.path.exists(folder_path):
        logging.error(f"Couldn't find the file : {folder_path} ")
        return []
    
    print(f"'{folder_path}' looking for folder.")

    for file in os.listdir(folder_path):
        path = os.path.join(folder_path, file)
        try: 
            if file.endswith(".pdf"):
                loader = PyPDFLoader(path)
                docs += loader.load()
                print(f"{file} (PDF) uploaded succesfuly.")
            elif file.endswith(".txt"):
                loader = TextLoader(path)
                docs += loader.load()
                print(f"{file} (TXT) uploded succesfuly.")
            elif file.endswith(".docs"):
                loader = Docx2txtLoader(path)
                docs += loader.load()
                print(f"{file} (DOCS) uploaded succesfuly.")
            else : 
                logging.warning(f"File format is wrong: {file}")
        except UnicodeDecodeError:
            logging.error(f"File is not UTF-8: {file}")
        except Exception as e: 
            logging.error(f"There is a problem while file uploading")

    print(f"{len(file)} files uploaded.")
    return docs

def split_documents(documents, chunk_size=1000, overlap=100):
    if not documents:
        print("There is no file for chunking.")
        return[]
    
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=overlap
    )
    chunks = splitter.split_documents(documents)
    print(f"Files are {len(chunks)} part chunked.")
    return chunks
