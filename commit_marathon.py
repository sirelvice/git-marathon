import subprocess
import time
from pathlib import Path

TOTAL_COMMITS = 1000
FILE = Path("marathon.txt")

milestones = {
    1: "🏁 Marathon begins",
    100: "💯 100 commits completed",
    250: "🚀 Quarter way there",
    500: "🔥 Halfway there",
    750: "⚡ Final stretch",
    900: "🎯 900 commits completed",
    1000: "🏆 Git Marathon Complete"
}

start = time.time()

for i in range(1, TOTAL_COMMITS + 1):
    with FILE.open("a") as f:
        f.write(f"Commit #{i}\n")

    subprocess.run(["git", "add", str(FILE)], check=True)

    message = milestones.get(i, f"Git Marathon - Commit {i:04d}")

    subprocess.run(
        ["git", "commit", "-m", message],
        check=True
    )

    if i % 50 == 0 or i == TOTAL_COMMITS:
        elapsed = time.time() - start
        rate = i / elapsed
        remaining = TOTAL_COMMITS - i
        eta = remaining / rate if rate else 0

        print(
            f"{i}/{TOTAL_COMMITS} commits "
            f"({i/TOTAL_COMMITS*100:.1f}%) | "
            f"{rate:.2f} commits/sec | "
            f"ETA {eta:.1f}s"
        )

print("🏁 Git Marathon completed!")