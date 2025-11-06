from src.config import Config
from src.vector_store import load_vector_store, build_vector_store
from src.retriever import get_retriever
from src.chatbot import build_qa_chain, ask
import os 

def main():
    Config.check_env()
    print("Environment Values are uploaded succesfuly.")

    chroma_path = Config.CHROMA_DB_PATH

    db = None

    if not os.path.exists(chroma_path) or not os.listdir(chroma_path):
        print("Couldn't find Chroma Databes, creating new databes.")
        db = build_vector_store()
    else:
        print("Chroma DB is loading..")
        db = load_vector_store()

        if db is None:
            print("Chroma db couldn't uploded.")
            return
        
        retriever = get_retriever(chroma_path)
        print("Retriever is created succesfuly.")

        chain = build_qa_chain(retriever)
        print("ChatBot Chain is started.")

        while True:
            question = input("Question (Write 'q' for quit): ")
            if question.lower() == "q":
                print("Good Bye!")
                break

            response = ask(chain, question)
            print("\n Answer: ")
            print(response["answer"])
            print("-" * 60)


if __name__ == "__main__":
    main()
    