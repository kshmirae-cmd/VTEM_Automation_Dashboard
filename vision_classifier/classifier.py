"""
Local Vision Classification Agent (Ollama + Llava)
로컬 비전 분류 에이전트 (Ollama + Llava)

NODE 1: SOURCE_FOLDER  (00_4번_Opal_비전대기방) — polled locally
NODE 2: Ollama Llava vision model — classification
NODE 3: MAILBOX_FOLDER (00_3번_우체국 (수집·임시)) + BACKUP_FOLDER (BDB_백업)

SETUP REQUIRED:
- Fill in the 3 paths below with your actual Google Drive local sync paths.
- Run via run_classifier.bat, or schedule with Windows Task Scheduler.
"""

import os
import re
import shutil
import ollama

# ============================================================
# CONFIG — 폴더는 전부 구글 드라이브(G:) 고정
# (G/Z/D 우선순위는 Ollama 모델 설치 공간 선택용이며 여기와 무관 — 00_설치안내.md 참고)
# ============================================================
DRIVE_ROOT = r"G:\내 드라이브\CDB"

SOURCE_FOLDER  = os.path.join(DRIVE_ROOT, "00_4번_Opal_비전대기방")
MAILBOX_FOLDER = os.path.join(DRIVE_ROOT, "00_3번_우체국 (수집·임시)")
BACKUP_FOLDER  = os.path.join(DRIVE_ROOT, "BDB_백업")

VISION_MODEL = "llava"  # or "paligemma" if installed
READABLE_EXTS = ('.jpg', '.jpeg', '.png', '.webp', '.pdf')

DEPARTMENT_RULES = """
[Department Classification Rules]
R00_E   : Executive/Secretary (Meetings, Schedules, General Executive Docs)
R01_T   : Trade/Industry (Stock Charts, V-TEM, Trading, Sensors, Coding, Hardware)
R02_L   : Land/Infrastructure (n8n, Database, Server, Pipelines, Docker, GAS)
R03_W   : Weather/External (News, Buzz, Twitter, Market Trends, Risk Reports)
R03_C1  : Culture/Chonbu AI (AI Policy, Essays, Philosophy, Personal Notes)
R03_C2  : Culture/O'Neill AI (Blog, Marketing, SNS, YouTube, Travel)
R00_ETC : Unclassified / Ambiguous cases
"""

PROMPT = f"""You are a precision file classification agent.
Analyze the attached image and classify it using these rules:
{DEPARTMENT_RULES}

Return ONLY raw text in this exact format, nothing else:
DEPARTMENT|SHORT_TITLE

Example: R01_T|주식차트

If ambiguous, return: R00_ETC|미분류
"""


def sanitize(name: str) -> str:
    return re.sub(r'[\\/:*?"<>|]', '', name).strip()


def get_ext(filename: str) -> str:
    parts = filename.rsplit('.', 1)
    return parts[1].lower() if len(parts) > 1 else 'bin'


def strip_ext(filename: str) -> str:
    return filename.rsplit('.', 1)[0] if '.' in filename else filename


def classify_image(filepath: str):
    """Returns (department, short_title) or None on failure."""
    try:
        response = ollama.generate(
            model=VISION_MODEL,
            prompt=PROMPT,
            images=[filepath],
        )
        text = response['response'].strip()
        if '|' not in text:
            return None
        dept, title = text.split('|', 1)
        dept = dept.strip()
        title = sanitize(title.strip())
        if not dept.startswith('R'):
            return None
        return dept, title
    except Exception as e:
        print(f"  ⚠️ Vision call failed: {e}")
        return None


def deliver_and_backup(src_path: str, final_name: str):
    os.makedirs(MAILBOX_FOLDER, exist_ok=True)
    os.makedirs(BACKUP_FOLDER, exist_ok=True)

    mailbox_path = os.path.join(MAILBOX_FOLDER, final_name)
    shutil.copy2(src_path, mailbox_path)  # deliver renamed copy

    backup_path = os.path.join(BACKUP_FOLDER, os.path.basename(src_path))
    shutil.move(src_path, backup_path)  # move original, empties source


def process_file(filename: str):
    src_path = os.path.join(SOURCE_FOLDER, filename)
    ext = get_ext(filename)
    short10 = strip_ext(filename)[:10]
    short6 = strip_ext(filename)[:6]

    if f".{ext}" not in READABLE_EXTS:
        final_name = f"R00_ETC_미분류_{short6}_ERR_판독불가.{ext}"
        deliver_and_backup(src_path, final_name)
        print(f"  ❌ UNSUPPORTED: {filename} -> {final_name}")
        return

    result = classify_image(src_path)

    if result is None:
        final_name = f"R00_ETC_미분류_{short6}_ERR_판독불가.{ext}"
        deliver_and_backup(src_path, final_name)
        print(f"  ❌ FAIL: {filename} -> {final_name}")
        return

    dept, title = result
    final_name = f"{dept}_{title}_{short6}.png"
    deliver_and_backup(src_path, final_name)
    print(f"  ✅ SUCCESS: {filename} -> {final_name}")


def run():
    if not os.path.exists(SOURCE_FOLDER):
        print(f"오류: SOURCE_FOLDER 경로를 찾을 수 없습니다: {SOURCE_FOLDER}")
        print("Google Drive 데스크톱 앱이 G: 드라이브로 마운트되어 있는지 확인하세요.")
        return

    files = [f for f in os.listdir(SOURCE_FOLDER)
             if os.path.isfile(os.path.join(SOURCE_FOLDER, f))]

    if not files:
        print("처리할 파일 없음.")
        return

    print(f"{len(files)}개 파일 처리 시작...")
    for filename in files:
        process_file(filename)
    print("완료.")


if __name__ == "__main__":
    run()
