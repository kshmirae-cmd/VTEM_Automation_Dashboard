# Local Vision Classifier (Ollama + Llava)

Windows 로컬 PC에서 실행되는 독립 도구입니다. Google Drive 동기화 폴더(`G:\내 드라이브\...`)를
polling하여 Ollama의 Llava 비전 모델로 이미지를 부서별로 분류하고, 우체국/백업 폴더로 배출합니다.
이 저장소의 Flask 대시보드(`main.py`)와는 별도로 동작하며, `requirements.txt`도 분리되어 있습니다.

## 파일 구성
- `classifier.py` — 분류 로직 (SOURCE → Ollama Llava → MAILBOX/BACKUP)
- `run_classifier.bat` — 더블클릭 실행용 배치 파일
- `requirements.txt` — 이 도구 전용 Python 의존성 (`ollama`)
- `docs/00_설치안내.md` — Ollama 설치 및 초기 설정 가이드
- `docs/00_인수인계_문서.md` — 아키텍처, 부서 분류 규칙, 전체 설치 절차

## 설치 요약 (Windows 로컬 PC에서 직접 수행)
1. `docs/00_설치안내.md` STEP 1~4 순서대로 Ollama + llava 모델 설치
2. `G:\내 드라이브\CDB\` 하위 3개 폴더(`00_4번_Opal_비전대기방`, `00_3번_우체국 (수집·임시)`, `BDB_백업`) 존재 확인
3. 이 `vision_classifier` 폴더를 로컬(예: `D:\젬마\classifier\`)에 복사
4. `pip install -r requirements.txt`
5. `run_classifier.bat` 실행

> 이 도구는 Ollama 데몬과 Google Drive 데스크톱 앱이 로컬에서 실행 중이어야 동작합니다.
> 클라우드/원격 환경(Claude Code on the web 등)에서는 실행할 수 없습니다.
