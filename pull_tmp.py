import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. 로컬 미커밋 변경 확인
print("=== git status --short (풀 전 확인) ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
status = proc.stdout.strip()
if status:
    print(status)
    print("\n커밋되지 않은 변경이 있어요. 먼저 커밋할게요.")
    # 변경 내용 추가 및 커밋
    subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)
    proc2 = subprocess.run(
        [GIT, "-C", WORK_DIR, "commit", "-m", "풀 전 정리"],
        capture_output=True, text=True,
    )
    if proc2.returncode != 0:
        print("커밋 실패:", proc2.stderr.strip())
        sys.exit(1)
    print("커밋 완료: 풀 전 정리")
else:
    print("(변경 없음)")

# 2. pull 실행
print("\n=== git pull origin main --no-edit ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "pull", "origin", "main", "--no-edit"],
    capture_output=True, text=True,
)
output = proc3.stdout.strip() or proc3.stderr.strip()
print(output)

if proc3.returncode != 0:
    if "CONFLICT" in output.upper():
        print("\nCONFLICT가 발생했어요. 충돌 정리가 필요해요.")
        sys.exit(1)
    else:
        print("\npull 실패:", output)
        sys.exit(1)

# 3. 충돌 없이 끝났으면 로그 확인
print("\n=== 받은 기록 (git log -3) ===")
proc4 = subprocess.run(
    [GIT, "-C", WORK_DIR, "log", "-3", "--pretty=format:'%h | %an | %s'"],
    capture_output=True, text=True,
)
log_output = proc4.stdout.strip()
if log_output:
    for line in log_output.splitlines():
        print(line)
else:
    print("(로그를 읽지 못했어요)")

print("\n=== 완료 ===")
print("GitHub 저장소의 바뀐 내용을 로컬로 받아왔어요.")
