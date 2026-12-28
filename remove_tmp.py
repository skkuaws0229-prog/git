import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. 현재 상태 확인
print("=== git status --short ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
print(proc.stdout if proc.stdout.strip() else "(변경 없음)")

# 2. 모든 변경 추가
print("\n=== git add -A ===")
subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)

# 3. 커밋
print("\n=== git commit -m 'index.html 삭제' ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "commit", "-m", "index.html 삭제"],
    capture_output=True, text=True,
)
if proc2.returncode != 0:
    err = proc2.stderr.strip()
    if "nothing to commit" in err.lower():
        print("커밋할 변경이 더 없어요. 이미 반영됐을 수 있어요.")
    else:
        print("커밋 실패:", err)
    sys.exit(1)
print("커밋 완료")

# 4. 푸시
print("\n=== git push origin main ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "push", "origin", "main"],
    capture_output=True, text=True,
)
if proc3.returncode != 0:
    err = proc3.stderr.strip() or proc3.stdout.strip()
    if "rejected" in err.lower():
        print("푸시 거절: 저장소에 이미 다른 기록이 있어요. pull이 필요해요.")
        print("에러:", err)
        sys.exit(1)
    else:
        print("푸시 실패:", err)
        sys.exit(1)
print("푸시 완료")

# 5. 결과 확인
print("\n=== git log --oneline -3 ===")
proc4 = subprocess.run([GIT, "-C", WORK_DIR, "log", "--oneline", "-3"], capture_output=True, text=True)
print(proc4.stdout if proc4.stdout.strip() else "(기록 없음)")

print("\n=== 완료 ===")
print("index.html이 저장소에서 삭제됐어요.")
print("저장소: https://github.com/skkuaws0229-prog/git")
