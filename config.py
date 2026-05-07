import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
    DOCS_PATH = "./docs"
    DB_PATH = "./db_index"
    EMBEDDING_MODEL = "models/gemini-embedding-001"
    LLM_MODEL = "models/gemini-2.5-flash"

    @staticmethod
    def validate():
        if not Config.GOOGLE_API_KEY:
            raise ValueError("❌ .env 파일에서 GOOGLE_API_KEY를 설정하세요.")