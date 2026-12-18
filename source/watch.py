from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from locks import cap, export
from build import build

if __name__ == "__main__":
    export(cap(0), "04_Watch", "down")
    build("A25M8_V6.2_05_Watch", [4], [(162.5, 160)])
