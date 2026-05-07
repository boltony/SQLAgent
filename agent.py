from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from config import Config

class SQLAgent:
    def __init__(self):
        # 최신 버전에서는 verbose 대신 환경 설정이나 개별 로그 활용
        self.llm = ChatGoogleGenerativeAI(model=Config.LLM_MODEL, temperature=0, google_api_key=Config.GOOGLE_API_KEY)

    def get_response(self, query, context_docs):
        context_text = "\n\n".join([doc.page_content for doc in context_docs])
        
        prompt = f"""
        너는 우리 회사 ERP 데이터 전문가야. 아래의 [테이블 정의서] 내용을 참고해서 사용자의 질문에 답해줘.

        [테이블 정의서]
        {context_text}

        사용자 질문: {query}

        작성 규칙:
        1. 질문에 적합한 테이블명과 컬럼명을 명시할 것.
        2. 질문에 맞는 SQL 쿼리를 표준 문법으로 작성할 것.
        3. 결과에 대해 한국어로 짧고 명확하게 설명할 것.
        """
        
        return self.llm.invoke(prompt).content