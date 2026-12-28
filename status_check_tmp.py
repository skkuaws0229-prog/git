import subprocess

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"

print("=== git status --short ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
print(proc.stdout if proc.stdout.strip() else "(변경 없음)")

print("\n=== git log --oneline -5 ===")
proc2 = subprocess.run([GIT, "-C", WORK_DIR, "log", "--oneline", "-5"], capture_output=True, text=True)
print(proc2.stdout if proc2.stdout.strip() else "(기록 없음)")

print("\n=== git diff --cached --name-only ===")
proc3 = subprocess.run([GIT, "-C", WORK_DIR, "diff", "--cached", "--name-only"], capture_output=True, text=True)
print(proc3.stdout if proc3.stdout.strip() else "(스테이징 area 변경 없음)")

print("\n=== git diff --name-only ===")
proc4 = subprocess.run([GIT, "-C", WORK_DIR, "diff", "--name-only"], capture_output=True, text=True)
print(proc4.stdout if proc4.stdout.strip() else "(워킹 트리 변경 없음)")
