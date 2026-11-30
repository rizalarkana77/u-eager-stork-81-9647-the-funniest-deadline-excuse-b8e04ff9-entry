import os
from pathlib import Path

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

EXCUSE = "The work was done in 40 seconds. The other three days were me approving my AI agent's pull request."

Path(OUTPUT_DIR).mkdir(parents=True, exist_ok=True)
Path(OUTPUT_DIR, "entry.txt").write_text(EXCUSE, encoding="utf-8")
