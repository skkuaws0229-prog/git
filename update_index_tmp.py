import subprocess
import os
import re
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"
SKILL_DIR = os.path.join(WORK_DIR, "github-publish")
CRED = os.path.join(SKILL_DIR, ".cred")

# 1. index.html을 "공사 중"으로 변경
index_path = os.path.join(WORK_DIR, "index.html")
new_content = "공사 중\n"

with open(index_path, "w", encoding="utf-8") as f:
    f.write(new_content)

print("=== 변경된 index.html ===")
print(new_content)

# 2. git add -A
print("\n=== git add -A ===")
subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)

# 3. check (토큰/키 검사)
print("\n=== 검사 (check) ===")
proc = subprocess.run(
    [GIT, "-C", WORK_DIR, "ls-files", "-co", "--exclude-standard"],
    capture_output=True, text=True,
)
files = [f for f in proc.stdout.strip().splitlines() if not f.startswith("github-publish/")]

token_patterns = [
    r'up_[A-Za-z0-9]{20,}',
    r'ghp_[A-Za-z0-9]{30,}',
    r'github_pat_[A-Za-z0-9_]{30,}',
    r'sk-[A-Za-z0-9]{20,}',
]
bad_files = []
for f in files:
    fpath = os.path.join(WORK_DIR, f)
    if os.path.isfile(fpath):
        try:
            with open(fpath, "r", errors="ignore") as fh:
                content = fh.read()
            for pat in token_patterns:
                if re.search(pat, content):
                    bad_files.append(f)
                    break
        except Exception:
            pass

if bad_files:
    print("걸림: 키나 토큰으로 보이는 글자가 든 파일입니다.")
    for f in bad_files:
        print(f)
    sys.exit(1)
else:
    print("검사 통과: 올라갈 파일에 토큰과 키가 없습니다.")

# 상태 확인
print("\n=== git status --short ===")
proc2 = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
print(proc2.stdout.strip() if proc2.stdout.strip() else "(변경 없음)")

# 4. 커밋
print("\n=== git commit -m 'index.html: 공사 중' ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "commit", "-m", "index.html: 공사 중"],
    capture_output=True, text=True,
)
if proc3.returncode != 0:
    err = proc3.stderr.strip()
    if "nothing to commit" in err.lower():
        print("커밋할 변경이 없어요.")
    else:
        print("커밋 실패:", err)
    sys.exit(1)
print("커밋 완료: index.html: 공사 중")

# 5. 푸시
print("\n=== git push origin main ===")
proc4 = subprocess.run(
    [GIT, "-C", WORK_DIR, "push", "origin", "main"],
    capture_output=True, text=True,
)
output = proc4.stdout.strip() or proc4.stderr.strip()
print(output)

if proc4.returncode != 0:
    if "rejected" in output.lower():
        print("\n푸시 거절: 저장소에 먼저 받아야 할 변경이 있어요.")
        sys.exit(1)
    else:
        print("\n푸시 실패:", output)
        sys.exit(1)

print("\n=== 완료 ===")
print("index.html이 '공사 중'으로 변경되어 올라갔어요.")
print("저장소: https://github.com/skkuaws0229-prog/git")
