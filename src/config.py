from dotenv import load_dotenv
import os

load_dotenv()

class Config:
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME")
    CHROMA_DB_PATH = os.getenv("CHROMA_DB_PATH")

    @staticmethod
    def check_env():
        if not Config.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY is missing. Please check .env file!")
        
        