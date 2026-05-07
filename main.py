import streamlit as st
from config import Config
from vector_store import ERPVectorStore
from agent import SQLAgent

# 웹 페이지 기본 설정 (가장 상단에 위치해야 합니다)
st.set_page_config(page_title="ERP 데이터 전문가 AI", page_icon="💾", layout="wide")

# 세션 상태(Session State)를 이용해 챗봇 메모리 및 객체 초기화 (새로고침 방지)
if "store" not in st.session_state:
    with st.spinner("🧠 벡터 데이터베이스를 로드하는 중입니다... 잠시만 기다려주세요."):
        st.session_state.store = ERPVectorStore()
        st.session_state.retriever = st.session_state.store.get_retriever()
        st.session_state.agent = SQLAgent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# --- 화면 UI 구성 ---
st.title("💾 ERP 데이터 조회 에이전트")
st.markdown("회사 ERP의 테이블 정의서를 기반으로 필요한 테이블, 컬럼 정보 및 SQL 쿼리를 생성해 줍니다.")
st.sidebar.header("📌 사용 가이드")
st.sidebar.markdown("""
1. **질문 예시:**
   - `매출 테이블 구조 알려줘`
   - `고객별 주문 금액 합계를 구하는 쿼리 짜줘`
2. **주의 사항:**
   - 신규 명세서(`.md`) 추가 시, `db_index` 폴더를 지우고 앱을 재실행해야 반영됩니다.
""")

# 기존 대화 기록 출력
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 사용자 입력창
if query := st.chat_input("ERP 관련 질문을 입력하세요... (예: 회원 테이블 구조 알려줘)"):

# 1. 사용자 질문 화면에 표시 및 저장
    with st.chat_message("user"):
        st.markdown(query)
    st.session_state.messages.append({"role": "user", "content": query})

    # 2. AI 답변 생성 및 표시
    with st.chat_message("assistant"):
        with st.spinner("🔍 테이블 정의서 검색 및 SQL 생성 중..."):
            try:
                # 관련 문서 검색
                relevant_docs = st.session_state.retriever.invoke(query)
                # 에이전트 답변 생성
                answer = st.session_state.agent.get_response(query, relevant_docs)
                
                st.markdown(answer)
                # 답변 저장
                st.session_state.messages.append({"role": "assistant", "content": answer})
                
            except Exception as e:
                error_msg = f"❌ 오류가 발생했습니다: {e}"
                st.error(error_msg)