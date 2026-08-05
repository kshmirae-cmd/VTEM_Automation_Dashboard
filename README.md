# VTEM 자동화 및 대시보드 프로젝트

## 개요
VTEM(Virtual Task Execution Manager) 프로젝트는 자동화 스크립트와 실시간 대시보드를 결합한 시스템입니다. 
주요 기능: 작업 자동화, 데이터 수집, 시각화 대시보드.

## 폴더 구조
- `scripts/` : 자동화 스크립트
- `static/` : CSS, JS 파일
- `templates/` : HTML 템플릿
- `data/` : 데이터 저장소
- `main.py` : 메인 애플리케이션
- `vision_classifier/` : 로컬 비전 분류 도구 (Ollama + Llava, Windows 로컬 PC 전용 — 자세한 내용은 `vision_classifier/README.md` 참고)

## 설치 방법
1. `pip install -r requirements.txt`
2. `python main.py`

## 기능
- 자동화 작업 실행
- 웹 기반 대시보드
- 로그 관리

## Hermes OS 연동
Google Drive/Notion 저장 연동 준비 완료.
