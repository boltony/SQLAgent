<<<<<<< HEAD
# SQLAgent
AI 활용 SQL Agent
=======
# 💾 SQLAgent: ERP 데이터 전문가 AI

SQLAgent는 회사 ERP의 **테이블 정의서(Markdown)**를 기반으로 사용자가 필요한 테이블, 컬럼 정보를 찾고 적절한 SQL 쿼리를 생성해 주는 RAG(Retrieval-Augmented Generation) 기반 AI 에이전트입니다.

---

## 🚀 주요 기능
- **테이블 검색**: 질문과 관련된 테이블 정의서를 벡터 데이터베이스에서 검색합니다.
- **SQL 생성**: 검색된 정보를 바탕으로 Gemini AI가 최적의 SQL 쿼리를 작성합니다.
- **한글 설명**: 생성된 쿼리와 테이블 구조에 대해 친절한 한글 설명을 제공합니다.

---

## 🛠️ 로컬 환경 설정

### 1. 사전 준비
- **Python 3.9 이상** 버전이 설치되어 있어야 합니다.
- [Google AI Studio](https://aistudio.google.com/)에서 **Google API Key**를 발급받아야 합니다.

### 2. 가상 환경 구성 및 패키지 설치
터미널(또는 CMD)에서 프로젝트 폴더로 이동한 후 아래 명령어를 입력하세요.

```bash
# 가상 환경 생성 (선택 사항이지만 권장)
python -m venv venv

# 가상 환경 활성화 (Windows)
.\venv\Scripts\activate

# 필수 패키지 설치
pip install -r requirements.txt
```

### 3. 환경 변수 설정
프로젝트 루트 디렉토리에 `.env` 파일을 생성하고 발급받은 API 키를 입력합니다.

```env
GOOGLE_API_KEY=your_api_key_here
```

---

## 📥 데이터 적재 가이드 (테이블 정의서 추가)

에이전트가 참고할 테이블 정보는 `docs/` 폴더 내에 Markdown(`.md`) 파일 형식으로 저장합니다.

### 1. 파일 작성 방법
`docs/` 폴더 안에 신규 파일을 생성하거나 기존 `tables.md`에 내용을 추가하세요. 

**작성 예시 (`docs/sales_tables.md`):**
```markdown
# 매출 기본 테이블 (SALES_BASE)
이 테이블은 회사의 일별 매출 데이터를 저장합니다.

| 컬럼명 | 타입 | 설명 | 비고 |
| :--- | :--- | :--- | :--- |
| SALE_DATE | DATE | 매출 일자 | PK |
| PROD_ID | VARCHAR | 상품 코드 | FK |
| AMOUNT | NUMBER | 판매 금액 | |
| QTY | NUMBER | 판매 수량 | |
```

### 2. 인덱싱 반영 (데이터 적재)
새로운 문서가 추가되거나 기존 문서가 수정된 경우, 벡터 DB를 갱신해야 합니다.
- **방법**: 프로젝트 폴더 내의 `db_index` 폴더를 삭제한 후 앱을 다시 실행하세요.
- 앱 실행 시 `vector_store.py`가 `docs/` 폴더의 모든 파일을 다시 읽어 인덱스를 생성합니다.

---

## 💻 실행 방법

모든 설정이 완료되었다면 아래 명령어로 Streamlit 웹 인터페이스를 실행합니다.

```bash
streamlit run main.py
```

브라우저가 자동으로 열리며, 열리지 않을 경우 출력되는 Local URL(예: `http://localhost:8501`)로 접속하세요.

---

## 📌 주의 사항
- **API 사용량**: Google Gemini API의 무료 티어 사용 시 분당 호출 제한이 있을 수 있습니다.
- **데이터 보안**: 실제 운영 DB의 민감한 정보가 포함되지 않도록 테이블 정의서 작성 시 주의하세요.
>>>>>>> af7a766 (260507_2)
