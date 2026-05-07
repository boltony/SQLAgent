from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from langchain_community.document_loaders import DirectoryLoader, UnstructuredMarkdownLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from config import Config

class ERPVectorStore:
    def __init__(self):
        # 404 에러 방지를 위해 명시적 api_version 지정
        self.embeddings = GoogleGenerativeAIEmbeddings(
            model=Config.EMBEDDING_MODEL,
            client_options={"api_version": "v1"} 
        )
        self.vector_db = None

    def create_or_load_db(self):
        print("🧠 벡터 DB 구성 중...")
        
        # 1. 문서 로드
        loader = DirectoryLoader(Config.DOCS_PATH, glob="**/*.md", loader_cls=UnstructuredMarkdownLoader)
        documents = loader.load()
        
        # 2. 문서 분할
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=100)
        texts = text_splitter.split_documents(documents)
        
        # 3. Chroma DB 생성 및 저장
        self.vector_db = Chroma.from_documents(
            documents=texts,
            embedding=self.embeddings,
            persist_directory=Config.DB_PATH
        )
        return self.vector_db

    def get_retriever(self):
        if not self.vector_db:
            self.create_or_load_db()
        return self.vector_db.as_retriever(search_kwargs={"k": 3})