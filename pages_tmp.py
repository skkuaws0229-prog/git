import subprocess
import os
import sys
import json
import urllib.request

GIT = "C:\\Program Files\\Git\\cmd\\git.exe"
WORK_DIR = "C:\\Users\\hjy10\\OneDrive\\문서\\git"
SKILL_DIR = os.path.join(WORK_DIR, "github-publish")
CRED = os.path.join(SKILL_DIR, ".cred")

# 1. 로컬 미커밋 변경 확인
print("=== git status --short ===")
proc = subprocess.run([GIT, "-C", WORK_DIR, "status", "--short"], capture_output=True, text=True)
status = proc.stdout.strip()
if status:
    print(status)
    print("\n커밋되지 않은 변경이 있어요. 먼저 커밋하거나 정리해 주세요.")
    # 자동으로 add -A and commit
    print("\n자동으로 커밋할게요.")
    subprocess.run([GIT, "-C", WORK_DIR, "add", "-A"], capture_output=True)
    proc2 = subprocess.run(
        [GIT, "-C", WORK_DIR, "commit", "-m", "Pages 공개 전 정리"],
        capture_output=True, text=True,
    )
    if proc2.returncode != 0:
        print("커밋 실패:", proc2.stderr.strip())
        sys.exit(1)
    print("커밋 완료: Pages 공개 전 정리")
else:
    print("(변경 없음)")

# 2. 저장된 토큰 읽기
token = ""
proc3 = subprocess.run(
    [GIT, "credential-store", "--file", CRED, "get"],
    input=b"protocol=https\nhost=github.com\n\n",
    capture_output=True,
)
if proc3.returncode == 0:
    for line in proc3.stdout.decode().splitlines():
        if line.startswith("password="):
            token = line.split("=", 1)[1]
            break

if not token:
    print("저장된 토큰이 없습니다.")
    sys.exit(1)

# 3. origin URL에서 소유자와 저장소 이름 읽기
proc4 = subprocess.run(
    [GIT, "-C", WORK_DIR, "remote", "get-url", "origin"],
    capture_output=True, text=True,
)
if proc4.returncode != 0:
    print("origin이 설정되지 않았어요.")
    sys.exit(1)
origin_url = proc4.stdout.strip()
# https://github.com/소유자/저장소.git → 소유자와 저장소 추출
url_no_git = origin_url.rstrip(".git")
parts = url_no_git.split("/")
OWNER = parts[-2]
REPO = parts[-1]

print(f"\n저장소: {OWNER}/{REPO}")

# 4. GitHub Pages API 호출
API = "https://api.github.com"
pages_url = f"{API}/repos/{OWNER}/{REPO}/pages"

req = urllib.request.Request(
    pages_url,
    headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    },
)

try:
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode())
        code = resp.status
except urllib.error.HTTPError as e:
    if e.code == 404:
        print("\nPages 설정이 아직 안 되어 있어요. 새로 켤게요.")
        # Pages 켜기
        req2 = urllib.request.Request(
            f"{API}/repos/{OWNER}/{REPO}/pages",
            headers={
                "Authorization": f"Bearer {token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
            },
            data=json.dumps({"source": {"branch": "main", "path": "/"}}).encode(),
            method="POST",
        )
        try:
            with urllib.request.urlopen(req2, timeout=15) as resp2:
                data = json.loads(resp2.read().decode())
                print(f"Pages를 켰어요 (응답 {resp2.status}).")
                first_setup = True
        except urllib.error.HTTPError as e2:
            print(f"Pages 켜기 실패 (응답 {e2.code}): {e2.read().decode()}")
            sys.exit(1)
    else:
        print(f"Pages 조회 실패 (응답 {e.code}): {e.read().decode()}")
        sys.exit(1)
except Exception as e:
    print(f"Pages 조회 실패: {e}")
    sys.exit(1)

# 5. 결과 출력
html_url = data.get("html_url", "")
status = data.get("status", "")

print(f"\n=== 공개 주소 ===")
print(f"주소: {html_url}")
print(f"게시 상태: {status}")

if status == "built":
    print("게시 상태: 열립니다 (바로 접근 가능)")
elif status:
    print(f"게시 상태: 준비 중입니다. 1~2분 뒤에 주소를 열어요.")

print(f"\n저장소: https://github.com/{OWNER}/{REPO}")
