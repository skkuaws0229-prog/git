import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. 로그 보여주기
print("=== git log --oneline -3 ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "log", "--oneline", "-3"], capture_output=True, text=True)
print(proc.stdout)

# 2. 되돌리기 (revert)
print("\n=== git revert --no-edit HEAD ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "revert", "--no-edit", "HEAD"],
    capture_output=True, text=True,
)
if proc2.returncode != 0:
    print("revert 실패:", proc2.stderr.strip())
    sys.exit(1)
print("되돌리기 완료")
print("메시지:", proc2.stdout.strip() if proc2.stdout.strip() else "(메시지 없음)")

# 3. 로컬 파일도 삭제
index_path = os.path.join(WORK_DIR, "index.html")
if os.path.exists(index_path):
    os.remove(index_path)
    print("로컬 index.html 삭제 완료")
else:
    print("로컬 index.html은 이미 없어요")

# 4. 푸시
print("\n=== git push origin main ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "push", "origin", "main"],
    capture_output=True, text=True,
)
if proc3.returncode != 0:
    print("푸시 실패:", proc3.stderr.strip() or proc3.stdout.strip())
    sys.exit(1)
print("푸시 완료")

print("\n=== 완료 ===")
print("가장 최근 커밋('index.html 추가: git practice')을 되돌렸어요.")
print("저장소의 index.html도 지워졌고, 로컬 파일도 삭제했어요.")
