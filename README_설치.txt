OnTime Streamlit 통합본

1. 기존 1203 폴더를 백업합니다.
2. 압축을 푼 뒤 app.py, requirements.txt를 1203 폴더에 덮어씁니다.
3. models와 services 폴더도 압축 안의 파일로 교체합니다.
4. 기존 .env 파일은 그대로 유지합니다. GEMINI_API_KEY=실제키 형식인지 확인합니다.
5. PowerShell에서 1203 폴더로 이동 후 실행:
   python -m pip install -r requirements.txt
   python -m streamlit run app.py

기능: 홈/월간 달력/날짜별 일정, 목록·아이콘형 전환, 일정 등록·수정·삭제,
전체 일정(월별·주별·전체), 지난 일정, 알림 기록 화면, Gemini 자연어 추출,
이동·준비·여유시간 기반 출발시간 계산, JSON 일정 영구 저장.

주의: Streamlit 웹 버전은 Flutter Android의 로컬 푸시 알림과 동일한 백그라운드 알림을 제공하지 않습니다.
지도 API 기반 실시간 경로시간도 아직 연결되지 않았으며 이동시간은 입력값/AI 추출값을 사용합니다.
