@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo ============================================
echo   Vision Classifier 실행 중...
echo ============================================
python classifier.py
echo.
echo 작업 완료. 아무 키나 누르면 창이 닫힙니다.
pause >nul
