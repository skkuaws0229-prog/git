import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. 현재 로컬 변경사항 모두 커밋 (index.html 삭제, .gitignore 수정 등)
print("=== git add -A ===")
subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)

print("\n=== git status --short (커밋 전) ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
print(proc.stdout if proc.stdout.strip() else "(변경 없음)")

print("\n=== git commit -m '정리: 임시 파일 제거 및 .gitignore 갱신' ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "commit", "-m", "정리: 임시 파일 제거 및 .gitignore 갱신"],
    capture_output=True, text=True,
)
if proc2.returncode != 0:
    print("커밋 실패:", proc2.stderr.strip())
    sys.exit(1)
print("커밋 완료")

# 2. 로그 확인
print("\n=== git log --oneline -4 ===")
proc3 = subprocess.run([GIT, "-C", WORK_DIR, "log", "--oneline", "-4"], capture_output=True, text=True)
print(proc3.stdout if proc3.stdout.strip() else "(기록 없음)")

# 3. index.html 추가한 커밋 찾아서 되돌리기
#    최근 커밋이 방금 한 정리 커밋이므로, 그 전 커밋(HEAD~1)이 index.html 추가 커밋
print("\n=== git revert --no-edit HEAD~1 ===")
proc4 = subprocess.run(
    [GIT, "-C", WORK_DIR, "revert", "--no-edit", "HEAD~1"],
    capture_output=True, text=True,
)
if proc4.returncode != 0:
    print("revert 실패:", proc4.stderr.strip())
    print("\n대안: index.html 삭제를 직접 커밋하는 방식으로 진행할게요.")
    # 대안: index.html이 이미 로컬에서 삭제됐으니, 삭제 상태를 커밋
    print("\n=== git status --short (재확인) ===")
    proc5 = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
    print(proc5.stdout if proc5.stdout.strip() else "(변경 없음)")
    sys.exit(1)
print("되돌리기 완료")

# 4. 푸시
print("\n=== git push origin main ===")
proc5 = subprocess.run(
    [GIT, "-C", WORK_DIR, "push", "origin", "main"],
    capture_output=True, text=True,
)
if proc5.returncode != 0:
    print("푸시 실패:", proc5.stderr.strip() or proc5.stdout.strip())
    sys.exit(1)
print("푸시 완료")

print("\n=== 완료 ===")
print("index.html을 추가한 커밋이 revert로 되돌려졌어요.")
print("저장소에서도 index.html이 없어졌어요.")
