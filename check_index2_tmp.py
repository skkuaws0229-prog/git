import subprocess
import os
import sys

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

# 1. git log에서 index.html 관련 기록 찾기
print("=== git log -- index.html (모든 기록) ===")
proc = subprocess.run(
    [GIT, "-C", WORK_DIR, "log", "--all", "--oneline", "--", "index.html"],
    capture_output=True, text=True,
)
if proc.stdout.strip():
    for line in proc.stdout.strip().splitlines():
        print(line)
else:
    print("index.html 관련 기록이 없습니다.")

# 2. git log에서 삭제 기록 찾기 (D index.html)
print("\n=== git log --diff-filter=D -- index.html ===")
proc2 = subprocess.run(
    [GIT, "-C", WORK_DIR, "log", "--all", "--oneline", "--diff-filter=D", "--", "index.html"],
    capture_output=True, text=True,
)
if proc2.stdout.strip():
    for line in proc2.stdout.strip().splitlines():
        print(line)
else:
    print("삭제 기록이 없습니다.")

# 3. git reflog에서 index.html 흔적
print("\n=== git reflog -- index.html ===")
proc3 = subprocess.run(
    [GIT, "-C", WORK_DIR, "reflog", "--", "index.html"],
    capture_output=True, text=True,
)
if proc3.stdout.strip():
    for line in proc3.stdout.strip().splitlines():
        print(line)
else:
    print("reflog에도 없습니다.")

# 4. 워킹 트리 전체에서 index.html 찾기 (하위 폴더 포함)
print("\n=== 워킹 트리 전체 search ===")
found = []
for root, dirs, files in os.walk(WORK_DIR):
    # .git 폴더는 제외
    if ".git" in root:
        continue
    for f in files:
        if f == "index.html":
            p = os.path.join(root, f)
            rel = os.path.relpath(p, WORK_DIR)
            found.append(rel)
            print(f"찾음: {rel}")
            # 내용 일부
            try:
                with open(p, "r", encoding="utf-8") as fh:
                    c = fh.read()
                print(f"  내용({len(c)} 글자): {c[:200]}")
            except Exception as e:
                print(f"  읽기 오류: {e}")
if not found:
    print("워킹 트리 어디에도 index.html이 없습니다.")

# 5. git stash 목록
print("\n=== git stash list ===")
proc4 = subprocess.run([GIT, "-C", WORK_DIR, "stash", "list"], capture_output=True, text=True)
if proc4.stdout.strip():
    print(proc4.stdout)
else:
    print("(stash 없음)")

# 6. 현재 브랜치와 orphan 등
print("\n=== 브랜치 목록 ===")
proc5 = subprocess.run([GIT, "-C", WORK_DIR, "branch", "-a"], capture_output=True, text=True)
print(proc5.stdout if proc5.stdout.strip() else "(브랜치 없음)")
