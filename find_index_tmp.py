import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. git status --short
print("=== git status --short ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
print(proc.stdout if proc.stdout.strip() else "(변경 없음)")

# 2. 저장소에 이미 올라간 파일 목록
print("\n=== 저장소에 올라간 파일 (git ls-tree) ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "ls-tree", "--name-only", "HEAD"],
    capture_output=True, text=True,
)
if proc2.returncode == 0 and proc2.stdout.strip():
    for line in proc2.stdout.strip().splitlines():
        print(line)
else:
    print("(아직 커밋된 기록이 없거나 HEAD가 없어요)")

# 3. index.html이 작업 폴더에 있는지 확인
print("\n=== index.html 존재 확인 ===")
for root, dirs, files in os.walk(WORK_DIR):
    for f in files:
        if f == "index.html":
            p = os.path.join(root, f)
            print(f"찾음: {p}")
            # 내용 읽기
            try:
                with open(p, "r", encoding="utf-8") as fh:
                    content = fh.read()
                print(f"\n--- index.html 내용 ---")
                print(content)
                print(f"--- 끝 ({len(content)} 글자) ---")
            except Exception as e:
                print(f"내용 읽기 실패: {e}")
