import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"
SKILL_DIR = os.path.join(WORK_DIR, "github-publish")
CRED = os.path.join(SKILL_DIR, ".cred")

# 1. 현재 README.md 확인
readme_path = os.path.join(WORK_DIR, "README.md")
print("=== 현재 README.md ===")
if os.path.exists(readme_path):
    with open(readme_path, "r", encoding="utf-8") as f:
        content = f.read()
    print(content)
else:
    print("README.md가 없어요")
    sys.exit(1)

# 2. 첫 줄을 '# 내가 고친 제목'으로 변경
with open(readme_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

lines[0] = "# 내가 고친 제목\n"

with open(readme_path, "w", encoding="utf-8") as f:
    f.writelines(lines)

print("\n=== 변경 후 README.md ===")
with open(readme_path, "r", encoding="utf-8") as f:
    print(f.read())

print(f"\n첫 줄 변경: '# git' → '# 내가 고친 제목'")

# 3. git add -A
print("\n=== git add -A ===")
subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)

# 4. check (토큰/키 검사)
print("\n=== 검사 (check) ===")
proc = subprocess.run(
    [GIT, "-C", WORK_DIR, "ls-files", "-co", "--exclude-standard"],
    capture_output=True, text=True,
)
files = [f for f in proc.stdout.strip().splitlines() if not f.startswith("github-publish/")]
import re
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

# 5. 커밋
print("\n=== git commit -m 'README.md 첫 줄을 내가 고친 제목으로 변경' ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "commit", "-m", "README.md 첫 줄을 내가 고친 제목으로 변경"],
    capture_output=True, text=True,
)
if proc2.returncode != 0:
    print("커밋 실패:", proc2.stderr.strip())
    sys.exit(1)
print("커밋 완료")

# 6. 푸시 시도
print("\n=== git push origin main ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "push", "origin", "main"],
    capture_output=True, text=True,
)
output = proc3.stdout.strip() or proc3.stderr.strip()
print(output)

if proc3.returncode != 0:
    if "rejected" in output.lower():
        print("\n푸시 거절: GitHub 저장소에 내가 받지 않은 기록이 있어요.")
        print("먼저 pull이 필요해요. pull하면 충돌이 생길 수 있어요.")
        sys.exit(1)
    else:
        print("\n푸시 실패:", output)
        sys.exit(1)

print("\n=== 완료 ===")
print("README.md 첫 줄이 '# 내가 고친 제목'으로 변경되어 올라갔어요.")
